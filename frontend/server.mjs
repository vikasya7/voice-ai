import { readFile } from "node:fs/promises";
import { createServer } from "node:http";

const port = Number(process.env.PORT || 3000);
const demoOrigin = process.env.DEMO_API_ORIGIN || "http://127.0.0.1:8001";
const liveOrigin = process.env.LIVE_API_ORIGIN || "http://127.0.0.1:8000";
const page = await readFile(new URL("./index.html", import.meta.url));

const routes = new Map([
  ["/api/demo/state", { method: "GET", origin: demoOrigin, path: "/showcase/state" }],
  ["/api/demo/call", { method: "POST", origin: demoOrigin, path: "/call" }],
  ["/api/live/call", { method: "POST", origin: liveOrigin, path: "/call", live: true }],
]);

function json(response, status, detail) {
  response.writeHead(status, {
    "Content-Type": "application/json",
    "Cache-Control": "no-store",
  });
  response.end(JSON.stringify({ detail }));
}

async function readRequestBody(request) {
  const chunks = [];
  let size = 0;
  for await (const chunk of request.iterator({ destroyOnReturn: false })) {
    size += chunk.length;
    if (size > 4096) return null;
    chunks.push(chunk);
  }
  return Buffer.concat(chunks);
}

const server = createServer(async (request, response) => {
  const url = new URL(request.url, "http://localhost");
  if (request.method === "GET" && ["/", "/live"].includes(url.pathname)) {
    response.writeHead(200, {
      "Content-Type": "text/html; charset=utf-8",
      "Cache-Control": "no-store",
    });
    response.end(page);
    return;
  }

  const route = routes.get(url.pathname);
  if (!route || request.method !== route.method) {
    json(response, 404, "Page or endpoint not found.");
    return;
  }

  try {
    const upstreamUrl = new URL(route.path, route.origin);
    const headers = {};
    let body;
    if (route.method === "POST") {
      body = await readRequestBody(request);
      if (body === null) {
        json(response, 413, "The message is too long.");
        return;
      }
      headers["Content-Type"] = "application/json";
      if (route.live && typeof request.headers["x-live-api-key"] === "string") {
        headers["X-Live-API-Key"] = request.headers["x-live-api-key"];
      }
    } else {
      upstreamUrl.search = url.search;
    }

    const upstream = await fetch(upstreamUrl, {
      method: route.method,
      headers,
      body,
      redirect: "error",
      signal: AbortSignal.timeout(45_000),
    });
    const content = await upstream.text();
    response.writeHead(upstream.status, {
      "Content-Type": "application/json",
      "Cache-Control": "no-store",
    });
    response.end(content);
  } catch {
    json(response, 502, route.live
      ? "The live backend is unavailable or did not reply in time."
      : "The sample backend is unavailable.");
  }
});

server.listen(port, "127.0.0.1", () => {
  console.log(`Receptionist frontend: http://127.0.0.1:${port}`);
});

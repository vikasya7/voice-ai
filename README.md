# AI Voice Receptionist

An open-source, general-purpose AI phone receptionist for small businesses. It answers calls, handles common questions, manages appointments, and captures requests for a staff callback.

Built using **Python, FastAPI, LangGraph, PostgreSQL, Twilio and OpenAI**, the system can understand customer requests, manage appointment workflows, integrate with Google Calendar and send email confirmations.

## Overview

Small businesses often spend significant time answering repetitive customer calls, managing appointments and responding to enquiries.

AI Voice Receptionist aims to automate these operations through an intelligent conversational agent that can communicate with customers over phone calls.

The agent uses speech processing and LLM-powered intent classification to understand customer requests and route them through appropriate workflows.

## Key Features

### 1. AI-Powered Voice Conversations
- Handles customer conversations through phone calls.
- Converts incoming audio into text using speech-to-text.
- Uses an LLM to understand customer intent.
- Generates natural responses using text-to-speech.
- Maintains conversation context across multiple interactions.

### 2. Appointment Booking
- Collects customer information, service details, date and time.
- Checks appointment availability.
- Prevents conflicting bookings.
- Stores appointments in PostgreSQL.
- Creates corresponding Google Calendar events.
- Sends booking confirmation emails through Gmail.

### 3. Appointment Cancellation
- Identifies customers using their registered phone number.
- Retrieves existing confirmed appointments.
- Handles multiple appointments by asking customers to select the correct one.
- Requests customer confirmation before cancellation.
- Deletes the corresponding Google Calendar event.
- Updates appointment status in PostgreSQL.

### 4. Google Calendar Integration
- Checks calendar availability.
- Creates appointment events.
- Deletes calendar events when appointments are cancelled.
- Synchronizes booking operations with Google Calendar.

### 5. Email Notifications
- Sends appointment confirmation emails.
- Uses Gmail API for email delivery.
- Keeps email failures isolated from successful appointment creation.

### 6. Conversation State Management
- Uses LangGraph to orchestrate conversational workflows.
- Maintains session-specific conversation state.
- Routes conversations based on customer intent.
- Supports multi-step interactions such as collecting missing booking details and confirming cancellations.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI |
| AI Orchestration | LangGraph, LangChain |
| LLM | OpenAI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Telephony | Twilio |
| Speech Processing | Speech-to-Text, Text-to-Speech |
| Calendar | Google Calendar API |
| Email | Gmail API |
| State Persistence | LangGraph Checkpointer, SQLite |

## System Architecture

```text
                 Customer
                    |
                    v
               Phone Call
                    |
                    v
                  Twilio
                    |
                    v
             FastAPI Backend
                    |
                    v
          Speech-to-Text (STT)
                    |
                    v
             LangGraph Agent
                    |
                    v
             Intent Detection
                    |
          +---------+----------+
          |         |          |
          v         v          v
       Booking   Cancellation  FAQ
          |         |          |
          v         v          v
      Availability Appointment Business
         Check    Lookup       Knowledge
          |         |          |
          +---------+----------+
                    |
                    v
             External Services
              /            \
             v              v
       Google Calendar    Gmail API
             |
             v
          PostgreSQL
                    |
                    v
             Response Generation
                    |
                    v
               Text-to-Speech
                    |
                    v
                Twilio
                    |
                    v
                 Customer
```

## Project Structure

```text
voice-agent/
│
├── alembic/
│   └── migrations/
│
├── app/
│   ├── agent/
│   │   ├── assistant.py
│   │   ├── assistant_tools.py
│   │   ├── graph.py
│   │   ├── nodes.py
│   │   ├── state.py
│   │   └── tools.py
│   │
│   ├── database/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── services/
│   │   ├── calendar_service.py
│   │   └── email_service.py
│   │
│   ├── voice/
│   │   ├── audio.py
│   │   ├── normalization.py
│   │   ├── stt.py
│   │   └── tts.py
│   │
│   ├── rag/
│   │   └── knowledge.py
│   │
│   └── main.py
│
├── tests/
│
├── google_auth.py
├── alembic.ini
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Run the browser frontend

The frontend runs separately from FastAPI. Start it with Node.js 20 or newer:

```bash
npm --prefix frontend start
```

Open [the frontend](http://127.0.0.1:3000). In a second terminal, start the credential-free sample backend with Python 3.11:

```bash
python -m pip install fastapi==0.141.1 uvicorn==0.53.0
python -m uvicorn app.demo:app --port 8001
```

Select **Sample** to try booking, rescheduling, cancellation, and staff callbacks. Rose Salon is the example business. The earlier [FastAPI showcase route](http://127.0.0.1:8001/showcase) is also available.

For direct API testing, open the [interactive API docs](http://127.0.0.1:8001/docs) and send commands to `POST /call`. Use the same `session_id` for each message.

```json
{"session_id": "demo-1", "message": "appointments"}
```

| Try this message | Then reply |
| --- | --- |
| `appointments` | See two sample appointments. |
| `book 2030-06-10 14:00 demo@example.test` | `yes` to book appointment 3. |
| `reschedule 3 2030-06-10 15:00` | `yes` to move it. |
| `cancel 3` | `yes` to cancel it, or `no` to keep it. |
| `callback` | `yes` to queue a simulated staff callback. |

The demo uses scripted commands and in-memory data. Restarting it resets the sample appointments. It requires no credentials, makes no calls to external services, and sends no email. The live backend setup is below.

## Live browser chat

Start the configured live backend on port 8000, then select **Live** in the [frontend](http://127.0.0.1:3000/live). Enter your local `LIVE_API_KEY`. The tab holds the key in memory and the frontend server forwards it to the live backend. Use trusted testers and a separate test deployment and key if you offer live access to others.

The frontend defaults to port 3000. Set `DEMO_API_ORIGIN` or `LIVE_API_ORIGIN` when starting the frontend if your FastAPI servers use different ports. The earlier [FastAPI live route](http://127.0.0.1:8000/receptionist) is also available.

You can type naturally. Some browsers also offer dictation and spoken replies through the browser’s speech services. Review dictated text before sending. The Rose Salon sample workspace runs separately without a key.

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.11 (the voice pipeline uses the standard-library `audioop` module)
- FFmpeg for MP3 conversion
- PostgreSQL
- Git
- A Twilio account
- An OpenAI API key
- A Google Cloud project with Calendar API and Gmail API enabled

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd voice-agent
```

### 2. Create a Virtual Environment

```bash
python3.11 -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the environment template and fill in the values for the integrations you want to use.

```bash
cp .env.example .env
```

The backend needs PostgreSQL, OpenAI, and Sarvam settings at startup. For Twilio calls, set the Twilio credentials and set `NGROK_DOMAIN` to your public hostname without a scheme or path. Outbound calls also require `OUTBOUND_CALL_API_KEY`. Set `HANDOFF_NOTIFICATION_EMAIL` to enable staff callback emails and `PARALLEL_API_KEY` to enable web search.

Keep your filled-in `.env` and Google OAuth files private.

#### Staff callback queue

Set `STAFF_HANDOFF_API_KEY` to a separate random secret and restart the backend.
Staff can send that secret in the `X-Staff-Handoff-Key` header using the live app's
`/docs` page or a private API client.

- `GET /staff/handoffs` lists open requests. Use `next_after_id` as the next
  request's `after_id` when there are more results.
- `POST /staff/handoffs/{handoff_id}/complete` marks a request complete after
  staff call back. Completed requests are excluded from the open list.

`pending` means there is no recorded email outcome. `notification_sent` means
Gmail accepted the notification. `notification_unconfirmed` means the send
could not be verified. All three statuses appear in the open queue. Staff can
use the queue with or without `HANDOFF_NOTIFICATION_EMAIL`.

### 5. Configure Google OAuth

1. Create a project in Google Cloud Console.
2. Enable Google Calendar API.
3. Enable Gmail API.
4. Configure OAuth consent and create OAuth credentials.
5. Download the OAuth client credentials.
6. Place the credentials file in the location expected by `google_auth.py`.
7. Run the authentication flow to generate your token.

Keep `credentials.json` and `token.json` private. Never upload them to a public repository.

### 6. Configure the Database

Make sure PostgreSQL is running and your database exists.

Apply database migrations:

```bash
alembic upgrade head
```

### 7. Run the Application

Start the FastAPI server using your configured application entry point:

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to test the available API endpoints.

### 8. Configure Twilio

To connect phone calls to your FastAPI application:

1. Configure your Twilio phone number.
2. Expose your local server through a public HTTPS tunnel during development.
3. Configure the relevant Twilio webhook or Media Streams endpoint.
4. Start your application and test a phone call.

Make sure the webhook paths and connection settings match your actual FastAPI implementation.

## Appointment Workflow

### Booking Flow

```text
Customer Request
      |
      v
Intent Classification
      |
      v
Extract Appointment Details
      |
      v
Check Availability
      |
      v
Collect Missing Information
      |
      v
Customer Confirmation
      |
      v
Create Database Appointment
      |
      v
Create Google Calendar Event
      |
      v
Send Confirmation Email
      |
      v
Booking Completed
```

### Cancellation Flow

```text
Customer Requests Cancellation
             |
             v
     Identify Customer
             |
             v
     Retrieve Appointments
             |
             v
    Multiple Appointments?
          /       \
        Yes        No
         |          |
         v          v
   Ask Customer   Select
    to Select     Appointment
         |          |
         +-----+----+
               |
               v
      Ask for Confirmation
               |
               v
      Customer Confirms?
          /         \
        Yes          No
         |            |
         v            v
   Delete Calendar   Keep Booking
       Event
         |
         v
   Update PostgreSQL
         |
         v
  Cancellation Complete
```

## Testing

Run the test suite using:

```bash
python -m pytest -v
```

Run an individual test file:

```bash
python -m pytest tests/test_agent_flows.py -v -s
```

Run a specific test:

```bash
python -m pytest tests/test_normalization.py -v
```

## Security Considerations

- Store API keys and credentials in environment variables.
- Keep Google OAuth credentials out of version control.
- Validate and normalize customer phone numbers.
- Validate appointment details before database operations.
- Use customer confirmation before destructive operations such as cancellation.
- Protect customer information and database access.
- Implement appropriate authentication and authorization before exposing business operations publicly.

## Future Enhancements

The following capabilities are potential extensions of the project:

- Appointment rescheduling with Google Calendar synchronization.
- Automated appointment reminders.
- Multilingual voice conversations.
- Human-agent call transfer.
- Customer history and CRM integration.
- Lead qualification and management.
- Business-specific RAG knowledge bases.
- Call analytics and reporting dashboard.
- Multi-tenant SaaS architecture.
- Automated follow-up calls.

## Project Goal

The long-term goal is to build an intelligent AI receptionist platform that helps small businesses automate customer communication, appointment management and repetitive administrative tasks through natural voice interactions.

## License

Licensed under the [MIT License](LICENSE).

---

**Built with Python, FastAPI, LangGraph and AI.**
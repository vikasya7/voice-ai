from typing import Annotated, TypedDict
from typing_extensions import NotRequired
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from pydantic import BaseModel


class RescheduleChoice(TypedDict):
    id: int
    appointment_date: str
    appointment_time: str


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

    session_id: str

    intent: str
    customer_name: str
    customer_phone:str
    customer_email: str | None
    awaiting_booking_email: NotRequired[bool]
    service:str
    appointment_date: str
    appointment_time: str
    booking_in_progress: bool
    awaiting_confirmation: bool
    booking_confirmed: bool
    booking_reconciliation_pending: NotRequired[bool]
    cancellation_in_progress: bool
    awaiting_cancellation_confirmation: bool
    cancellation_confirmed: bool
    reschedule_in_progress: bool
    awaiting_reschedule_confirmation: bool
    reschedule_confirmed: bool
    reschedule_choices: NotRequired[list[RescheduleChoice]]
    reschedule_selected_appointment_id: NotRequired[int | None]
    preferred_time: str
    requirement: str
    lead_in_progress: bool
    lead_saved: bool
    awaiting_handoff_phone: NotRequired[bool]
    assistant_response: str
    spoken_response: str
    sources: list[str]
    awaiting_new_time: bool
    cancellation_date: str
    cancellation_time: str
    # Stores the ID of the appointment selected for cancellation
    selected_appointment_id: NotRequired[int | None]


class AppointmentDetails(BaseModel):
    customer_name: str | None = None
    customer_phone: str | None = None 
    customer_email: str | None
    service: str | None = None
    appointment_date: str | None = None
    appointment_time: str | None = None
    


class RescheduleDetails(BaseModel):
    customer_phone: str | None = None
    appointment_date: str | None = None
    appointment_time: str | None = None


class LeadDetails(BaseModel):
    customer_name: str | None = None
    customer_phone: str | None = None
    service: str | None = None
    preferred_time: str | None = None
    requirement: str | None = None
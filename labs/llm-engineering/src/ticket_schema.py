from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class TicketCategory(str, Enum):
    BILLING = "Billing"
    TECHNICAL = "Technical"
    ACCOUNT = "Account"


class TicketPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TicketSentiment(str, Enum):
    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"


class TicketFields(BaseModel):
    customer_name: str = Field(min_length=1)
    category: TicketCategory
    priority: TicketPriority
    sentiment: TicketSentiment
    requires_human_review: bool
    summary: str = Field(min_length=1)


class GeminiSupportTicket(TicketFields):
    pass


class SupportTicket(TicketFields):
    model_config = ConfigDict(extra="forbid")
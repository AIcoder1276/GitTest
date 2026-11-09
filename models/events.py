from typing import Optional
from sqlmodel import SQLModel, Field, Column, JSON


class Event(SQLModel, table=True):
    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )
    title: str
    image: str
    description: str
    location: str
    tags: list[str] = Field(
        default_factory=list,
        sa_column=Column(JSON)
    )


class EventCreate(SQLModel):
    title: str
    image: str
    description: str
    location: str
    tags: list[str] = Field(default_factory=list)


class EventUpdate(SQLModel):
    title: Optional[str] = None
    image: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    tags: Optional[list[str]] = None

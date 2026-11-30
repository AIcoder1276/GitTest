from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from database.connection import get_session
from models.events import Event, EventCreate, EventUpdate


event_router = APIRouter(tags=["Events"])


# CREATE - создание события
@event_router.post("/new", response_model=Event, status_code=201)
def create_event(
    new_event: EventCreate,
    session: Session = Depends(get_session)
):
    event = Event.model_validate(new_event)

    session.add(event)
    session.commit()
    session.refresh(event)

    return event


# READ - список всех событий
@event_router.get("/", response_model=List[Event])
def retrieve_all_events(
    session: Session = Depends(get_session)
):
    statement = select(Event)
    events = session.exec(statement).all()

    return events


# DELETE - удаление всех событий
@event_router.delete("/")
def delete_all_events(
    session: Session = Depends(get_session)
):
    events = session.exec(select(Event)).all()

    for event in events:
        session.delete(event)

    session.commit()

    return {
        "message": "All events deleted successfully"
    }


# UPDATE - изменение события
@event_router.put("/edit/{id}", response_model=Event)
def update_event(
    id: int,
    new_data: EventUpdate,
    session: Session = Depends(get_session)
):
    event = session.get(Event, id)

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )

    update_data = new_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(event, key, value)

    session.add(event)
    session.commit()
    session.refresh(event)

    return event


# READ - получение события по ID
@event_router.get("/{id}", response_model=Event)
def retrieve_event(
    id: int,
    session: Session = Depends(get_session)
):
    event = session.get(Event, id)

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )

    return event


# DELETE - удаление события по ID
@event_router.delete("/{id}")
@event_router.delete("/delete/{id}", include_in_schema=False)
def delete_event(
    id: int,
    session: Session = Depends(get_session)
):
    event = session.get(Event, id)

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )

    session.delete(event)
    session.commit()

    return {
        "message": "Event deleted successfully"
    }

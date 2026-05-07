from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import Session, select
from database import engine, Character, Actor, create_db_and_tables

app = FastAPI(title="My Fanbase API")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Character)).first():
            a1 = Actor(name="Kim Ji-won", birth_year=1992)
            a2 = Actor(name="Kim Soo-hyun", birth_year=1988)
            session.add(a1)
            session.add(a2)
            session.commit()

            c1 = Character(name="Hong Hae-in", role="Lead", series="Queen of Tears", actor_id=1)
            c2 = Character(name="Baek Hyun-woo", role="Lead", series="Queen of Tears", actor_id=2)
            session.add(c1)
            session.add(c2)
            session.commit()

def get_session():
    with Session(engine) as session:
        yield session


@app.get("/characters")
def get_all_characters(session: Session = Depends(get_session)):
    return session.exec(select(Character)).all()

@app.get("/characters/{character_id}")
def get_character(character_id: int, session: Session = Depends(get_session)):
    character = session.get(Character, character_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    return character

@app.get("/actors")
def get_all_actors(session: Session = Depends(get_session)):
    return session.exec(select(Actor)).all()
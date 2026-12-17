# fill.py — ახალი სვეტების შევსება
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Player, Team

FOUNDED = {
    "დინამო თბილისი": 1925,
    "ტორპედო ქუთაისი": 1946,
    "დინამო ბათუმი": 1923,
}

# სახელი: (ნომერი, პოზიცია)
PLAYERS = {
    "გიორგი ბერიძე": (1, "მეკარე"),
    "ლუკა მაისურაძე": (9, "თავდამსხმელი"),
    "ნიკა კაპანაძე": (4, "მცველი"),
    "საბა ლომიძე": (8, "ნახევარმცველი"),
    "დავით ხუციშვილი": (10, "თავდამსხმელი"),
}

with Session(engine) as session:
    # არსებულ გუნდებს ვპოულობთ და ვცვლით
    for name, year in FOUNDED.items():
        team = session.scalars(select(Team).where(Team.name == name)).one()
        team.founded = year

    # არსებულ მოთამაშეებს ვპოულობთ და ვცვლით
    for full_name, (number, position) in PLAYERS.items():
        player = session.scalars(select(Player).where(Player.full_name == full_name)).one()
        player.number = number
        player.position = position

    session.commit()
    print("მონაცემები განახლდა")

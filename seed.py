# seed.py — საწყისი მონაცემები (ეშვება ერთხელ)
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Player, Team

with Session(engine) as session:
    # მოთამაშეები გუნდს relationship-ით ემატება, team_id ავტომატურად ივსება
    teams = [
        Team(name="დინამო თბილისი", city="თბილისი", players=[
            Player(full_name="გიორგი ბერიძე"),
            Player(full_name="ლუკა მაისურაძე"),
        ]),
        Team(name="ტორპედო ქუთაისი", city="ქუთაისი", players=[
            Player(full_name="ნიკა კაპანაძე"),
            Player(full_name="საბა ლომიძე"),
        ]),
        Team(name="დინამო ბათუმი", city="ბათუმი", players=[
            Player(full_name="დავით ხუციშვილი"),
        ]),
    ]
    session.add_all(teams)  # მოთამაშეებიც გუნდებთან ერთად დაემატება
    session.commit()

    # გუნდები სახელის მიხედვით, მოთამაშეები ანბანურად
    for team in session.scalars(select(Team).order_by(Team.name)):
        names = sorted(player.full_name for player in team.players)
        print(f"{team.name} ({team.city}): {names}")

# report.py — ლიგის ანგარიში
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Player, Team


def show(value):
    # ცარიელი მნიშვნელობის ნაცვლად ვბეჭდავთ ?-ს
    return "?" if value is None else value


def print_report(session):
    for team in session.scalars(select(Team).order_by(Team.name)):
        print(f"{team.name} ({team.city}, {show(team.founded)})")
        players = session.scalars(
            select(Player).where(Player.team_id == team.id).order_by(Player.full_name)
        )
        for player in players:
            print(f"  #{show(player.number)} {player.full_name} — {show(player.position)}")


with Session(engine) as session:
    print_report(session)

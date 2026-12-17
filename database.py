# database.py — ბაზასთან კავშირი ყველა სკრიპტისთვის
from sqlalchemy import create_engine

DB_URL = "postgresql+psycopg2://postgres:password@localhost:5432/lesson37_hw"   # ← თქვენი პაროლი
engine = create_engine(DB_URL)

"""API pencatat pengeluaran."""
import os
import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="cockpit-demo")


def connect() -> sqlite3.Connection:
    path = os.environ.get("EXPENSES_DB", str(Path(__file__).with_name("expenses.db")))
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute(
        "CREATE TABLE IF NOT EXISTS expenses ("
        "id INTEGER PRIMARY KEY, spent_on TEXT NOT NULL, "
        "note TEXT NOT NULL, amount INTEGER NOT NULL)"
    )
    return db


class ExpenseIn(BaseModel):
    spent_on: date
    note: str = Field(min_length=1, max_length=200)
    amount: int = Field(gt=0)


@app.get("/api/expenses")
def list_expenses():
    with closing(connect()) as db:
        rows = db.execute("SELECT * FROM expenses ORDER BY spent_on DESC, id DESC").fetchall()
    return [dict(row) for row in rows]


@app.post("/api/expenses", status_code=201)
def add_expense(item: ExpenseIn):
    with closing(connect()) as db, db:
        cur = db.execute(
            "INSERT INTO expenses (spent_on, note, amount) VALUES (?, ?, ?)",
            (item.spent_on.isoformat(), item.note, item.amount),
        )
    return {"id": cur.lastrowid, **item.model_dump(mode="json")}


@app.delete("/api/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    with closing(connect()) as db, db:
        cur = db.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    if cur.rowcount == 0:
        raise HTTPException(404, "Pengeluaran tidak ditemukan")

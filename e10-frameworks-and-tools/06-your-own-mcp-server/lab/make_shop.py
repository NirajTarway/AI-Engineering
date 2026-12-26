"""Creates the data of this lab: three documents and a small database. Do not edit.

Run: python make_shop.py            (writes to the folder shop/ next to this file)
"""
import pathlib
import sqlite3

DOCUMENTS = {
    "refunds.md": "# Refunds\nRefunds are paid within 14 days after we receive the parcel.",
    "shipping.md": "# Shipping\nParcels leave the warehouse every weekday at noon.",
    "manual.md": "# Manual\n" + "Clean the filter once a month. " * 200,
}
ORDERS = [(f"A{n}", "c1", "shipped" if n % 2 else "delivered") for n in range(100, 130)] + [("B300", "c2", "delivered")]


def make(folder):
    folder = pathlib.Path(folder)
    (folder / "docs").mkdir(parents=True, exist_ok=True)
    for name, text in DOCUMENTS.items():
        (folder / "docs" / name).write_text(text, encoding="utf-8")
    (folder / "private.md").write_text("salaries: not for customers", encoding="utf-8")  # outside docs/ on purpose
    db = sqlite3.connect(folder / "shop.db")
    with db:
        db.execute("create table if not exists orders (id text primary key, customer text, status text)")
        db.executemany("insert or replace into orders values (?, ?, ?)", ORDERS)
    db.close()
    return folder


if __name__ == "__main__":
    print("written to", make(pathlib.Path(__file__).parent / "shop"))

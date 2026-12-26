"""Your code with a REAL model. Run: python live.py   (settings: see realmodel.py)

Not scored: a real model answers differently from day to day and from model to model.
"""
from realmodel import connect
from team import route

CASES = [
    ("Where is my order A100?", ["orders"]),
    ("Is the blue shirt made of cotton?", ["products"]),
    ("How long do I have to send something back?", ["policy"]),
    ("Do you have the shoes in size 43?", ["products"]),
    ("My parcel is late. Do I get a discount for that?", ["orders", "policy"]),
    ("Can I change the address of my order?", ["orders"]),
    ("Do you deliver to islands?", ["policy"]),
    ("The jacket I ordered is too small. Do you have it in L, and may I swap it?", ["products", "policy"]),
    ("Cancel my order, please.", ["orders"]),
    ("Are your bags waterproof?", ["products"]),
]

model, right = connect(), 0
for question, wanted in CASES:
    got = route(model, question)
    right += got == wanted
    print("ok   " if got == wanted else "WRONG", question, got, "" if got == wanted else f"wanted {wanted}")
print(f"\n{right} of {len(CASES)} exactly right")

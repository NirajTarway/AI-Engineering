"""Your code with a REAL model. Run: python live.py   (settings: see realmodel.py)

Not scored: a real model answers differently from day to day and from model to model.
"""
import time

from embedder import ToyEmbeddings
from rag import ask, build_chain, build_store, split
from realmodel import connect

DOCS = {
    "refunds": "Refunds are paid within 14 days after we receive the parcel. The money goes back to the card you paid with.\n\nSale items can be exchanged, but not refunded. Gift cards cannot be refunded either, because they work like cash.",
    "shipping": "Parcels leave the warehouse every weekday at noon. Delivery to an island takes two more days.",
}
QUESTIONS = [
    "When are refunds paid?",
    "Can gift cards be refunded?",
    "Can I exchange sale items?",
    "How long does delivery to an island take?",  # the passage says "two more days", not how long in total
    "Do refunds include the delivery costs?",  # not in the documents
    "Who is the president of France?",
]

store, chain = build_store(split(DOCS), ToyEmbeddings()), build_chain(connect())
for question in QUESTIONS:
    start = time.perf_counter()
    result = ask(question, store, chain)
    print(f"{question}\n  {result['status']}: {result['answer']} {result['sources']} ({time.perf_counter() - start:.1f} s)")

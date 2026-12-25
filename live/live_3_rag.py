"""Live lab 3 (E04-03, capstone): Docsy with a real model. About 9 calls."""
import livellm

CUSTOMER_WORDS = [  # the same facts, asked by someone who has not read the notes
    {"q": "Can I send this back for my money?", "expect": "30 days", "answerable": True},
    {"q": "I forgot my login, what now?", "expect": "reset", "answerable": True},
    {"q": "My laptop broke after a year, is it covered?", "expect": "two", "answerable": True},
    {"q": "Is anyone there on Sunday?", "expect": "weekdays", "answerable": True},
]


def run(model):
    d = livellm.load("capstone", "docsy")
    c = livellm.load("e04-rag-and-agents/03", "rag")
    for name, cases in (("golden set", d.CASES), ("customer words", CUSTOMER_WORDS)):
        passed = cited = answered = 0
        print(name)
        for case in cases:
            r = d.answer(case["q"], d.NOTES, model)
            if case["answerable"]:
                ok = not r["abstained"] and case["expect"].lower() in r["answer"].lower()
            else:
                ok = r["abstained"]
            passed += ok
            if not r["abstained"]:
                answered += 1
                ids = c.cited_ids(r["answer"])
                cited += bool(ids) and all(i in r["ids"] for i in ids)
            print(f"  {'pass' if ok else 'FAIL'}  {case['q'][:44]:<44} {' '.join(r['answer'].split())[:70]}")
        print(f"  passed {passed}/{len(cases)}; answers with only valid citations {cited}/{answered}\n")
    print("Sort each failure with the diagram in E04-02: is it retrieval or the model?")


if __name__ == "__main__":
    raise SystemExit(livellm.main(run))

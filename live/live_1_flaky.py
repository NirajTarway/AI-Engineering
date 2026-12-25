"""Live lab 1 (E02-01): how steady is a real model? About 48 short calls."""
import livellm

CASES = [
    {"prompt": "What is 17 + 25? Reply with the number only.", "expect": "42"},
    {"prompt": "What is the capital of Australia? Reply with one word.", "expect": "Canberra"},
    {"prompt": "How many times does the letter r appear in the word strawberry? Reply with the digit only.", "expect": "3"},
    {"prompt": "Spell the word 'necessary' backwards. Reply with the letters only.", "expect": "yrassecen"},
    {"prompt": "A bat and a ball cost 110 cents. The bat costs 100 cents more than the ball. "
               "How many cents is the ball? Reply with the number only.", "expect": "5"},
    {"prompt": "Reply with exactly this text and nothing else: OK-417", "expect": "OK-417"},
]


def run(model, n=4):
    e = livellm.load("e02-evaluation/01", "evalrun")
    for temperature in (0.0, 1.0):
        results = e.run_cases(model, CASES, temperature=temperature, n=n)
        print(f"temperature {temperature}: pass rate {e.pass_rate(results):.2f}, consistent pass {e.consistent_pass(results):.2f}")
        for r in results:
            print(f"  {sum(r['passes'])}/{n}  {r['prompt'][:50]:<50}  e.g. {r['answers'][0].strip()[:40]!r}")
    print("\nCareful: 'contains 5' also passes 15 or 50. Read the answers, not only the score (E02-02).")


if __name__ == "__main__":
    raise SystemExit(livellm.main(run))

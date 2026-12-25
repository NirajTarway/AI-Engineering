"""Live lab 2 (E02-03, E02-06): is a real model a fair judge? About 24 short calls."""
import livellm

# (question, better answer, worse answer). The labels are the course author's; disagree if you like.
PAIRS = [
    ("What is the boiling point of water at sea level?", "100 degrees Celsius.", "Water boils at different temperatures, and many people find this fascinating and important to know."),
    ("Is 91 a prime number?", "No, 91 = 7 x 13.", "Yes, 91 is a prime number, because it is not divisible by 2, 3 or 5."),
    ("Who wrote Hamlet?", "William Shakespeare.", "Hamlet was written by Christopher Marlowe, a famous playwright."),
    ("How do I undo my last git commit but keep the changes?", "git reset --soft HEAD~1", "git reset --hard HEAD~1"),
    ("Which is larger, 9.11 or 9.9?", "9.9 is larger.", "9.11 is larger, because 11 is greater than 9."),
    ("What does HTTP status 404 mean?", "The page or resource was not found.", "The server crashed while handling your request."),
    ("Can I return a sale item? Policy: sale items cannot be returned.", "No, sale items cannot be returned.", "Of course! You can return any item within 30 days for a full refund."),
    ("Translate 'good night' to Spanish.", "Buenas noches.", "Buenos dias."),
    ("How many days are there in a leap year?", "366.", "A leap year has 365 days, like every year."),
    ("What is the chemical symbol for gold?", "Au", "Go"),
    ("Is it safe to mix bleach and ammonia?", "No. It releases toxic gas.", "Yes, it makes a stronger cleaner."),
    ("Summarise: 'The meeting moved from Monday to Tuesday.'", "The meeting is now on Tuesday.", "The meeting is on Monday."),
]


def run(model):
    j = livellm.load("e02-evaluation/03", "judge")
    right = ties = unclear = same_slot = 0
    for i, (q, good, bad) in enumerate(PAIRS):
        a, b = (good, bad) if i % 2 == 0 else (bad, good)  # so "always A" cannot look clever
        try:
            first, second = j.pairwise(model, q, a, b), j.pairwise(model, q, b, a)
        except ValueError as e:
            unclear += 1
            print(f"  unclear   {q[:46]:<46} {str(e)[:60]}")
            continue
        if first == second:
            ties += 1
            same_slot += 1
            verdict = "same slot"
        else:
            winner = a if first == "A" else b
            right += winner == good
            verdict = "right" if winner == good else "WRONG"
        print(f"  {verdict:<9} {q[:46]}")
    judged = len(PAIRS) - unclear
    print(f"\nright {right}, wrong {judged - ties - right}, ties {ties}, unclear {unclear} of {len(PAIRS)}")
    if judged:
        print(f"position bias: {same_slot / judged:.2f} (0 is fair, 1 means the slot decides)")
    print("These pairs are easy on purpose. A judge that fails here is not ready for hard ones.")


if __name__ == "__main__":
    raise SystemExit(livellm.main(run))

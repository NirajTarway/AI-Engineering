# Data

`mt_bench_votes.csv`: 5,755 votes on which of two chatbot answers is better, used by the real-data notebooks of E02-03 and E06-04.

- **Source:** [MT-Bench human judgments](https://huggingface.co/datasets/lmsys/mt_bench_human_judgments) by lmsys; Zheng and others, [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), 2023. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Changes made:** both parts (`human` and `gpt4_pair`) are in one table; questions, answers and comments were removed; `model_a`, `model_b` and `tie` became `a`, `b` and `tie`. In the GPT-4 part, *tie (inconsistent)* became `tie` with the note `inconsistent`: the judge gave different answers when the order was swapped.
- **Columns:** `question`, `turn` (1 or 2), `model_a`, `model_b`, `judge` (an anonymous id from the source, or `gpt4`), `vote`, `note`.

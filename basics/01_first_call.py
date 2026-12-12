"""Lesson 1: your first LLM API call, and what comes back.

Run:  python 01_first_call.py
Then do the experiments at the bottom of this file, one at a time.
"""

import anthropic

client = anthropic.Anthropic()  # reads credentials from `ant auth login` or ANTHROPIC_API_KEY

MODEL = "claude-opus-5-5"  # most capable; for cheap experiments you can switch to "claude-haiku-5-5"

response = client.messages.create(
    model=MODEL,
    max_tokens=1000,  # hard cap on OUTPUT tokens (thinking + answer); the model is cut off if it hits this
    system="You are a senior network engineer. Answer concisely.",  # the role and rules for the whole conversation
    messages=[
        {"role": "user", "content": "Explain StackWise Virtual in 3 sentences."},
    ],
)

# 1. The answer. `content` is a LIST of blocks. Newer models may put a `thinking`
#    block first, so collect the text blocks rather than assuming content[0] is text.
answer = "".join(block.text for block in response.content if block.type == "text")
print("ANSWER:\n", answer)

# 2. Why it stopped: end_turn (finished), max_tokens (cut off), tool_use (wants a tool), refusal.
print("\nSTOP REASON:", response.stop_reason)

# 3. What it cost, in tokens. You pay for input + output (thinking tokens count as output).
print("INPUT TOKENS: ", response.usage.input_tokens)
print("OUTPUT TOKENS:", response.usage.output_tokens)

# 4. Block types in the response, to see whether the model "thought" first.
print("BLOCK TYPES:  ", [block.type for block in response.content])

# ---------------------------------------------------------------------------
# EXPERIMENTS (change one thing, re-run, write down what you observed)
#
# E1  Non-determinism: run the script 3 times. Is the answer identical? Why does
#     that matter for testing? (Hint: this is why we need evals, not exact-match asserts.)
#
# E2  Statelessness: replace the question with "What did I just ask you?" and run it.
#     The model has no memory. Then build a messages list with the earlier
#     user turn, its assistant answer, and the new question, and run again.
#     "Memory" = YOU resend the history every call (and pay for it every time).
#
# E3  System prompt: change it to "You explain things to a 10-year-old." Same question.
#     Same model, very different output -> the prompt is your main control lever.
#
# E4  Truncation: set max_tokens=40. What is stop_reason now? How would your
#     production code detect and handle this?
#
# E5  Cost math: look up the current per-million-token prices for MODEL, then compute
#     this call's cost: input_tokens * in_price/1e6 + output_tokens * out_price/1e6.
#     Then estimate the cost of 10,000 such calls a day for a month.
#
# E6  Switch MODEL to "claude-haiku-5-5" and repeat E1 and E5. Compare quality, speed and cost.
# ---------------------------------------------------------------------------

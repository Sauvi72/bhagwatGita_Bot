from gita_bot import ask_gita

questions = [
    "I am feeling very anxious about my future and keep overthinking everything. How do I find peace?",
    "I worked really hard for something and still failed. How do I deal with disappointment?",
    "Someone I trusted betrayed me and I feel angry and hurt. What should I do?",
    "I feel lost in life and don't know my purpose.",
    "I am grieving the loss of someone I love. How do I handle this sorrow?",
]

for number, question in enumerate(questions, start=1):
    print(f"=== Test {number}: {question} ===")
    answer, pages = ask_gita(question)
    print(answer)
    print(f"\n[Pages used: {pages}]")
    print("=" * 50 + "\n")

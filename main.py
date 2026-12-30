from ai import ask_ai

text = input("Paste your text (one paragraph): ")
print("\nSummary:")
print(ask_ai(f"Summarise this in 2 simple sentences:\n\n{text}"))
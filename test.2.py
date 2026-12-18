import random
import time

# AI sentiment analyzer

positive_words  = ["good", "great", "happy", "love", "excellent", "amazing", "wonderful"]
negative_words = ["bad", "sad", "hate", "terrible", "awful", "angry", "horrible"]
print("=" * 45)
print("           AI sentiment analyzer")
print("=" * 45)

while True:

    text = input("\nenter your text (or exit): ").lower()
    if text == "exit": 
        print("AI system shutting down...")
        break
    positive_score = 0
    negative_score = 0
    words = text.split()

    for word in words:
        if word in positive_words:
            positive_score += 1
        elif word in negative_words:
            negative_score += 1 
    print("\nAnalyzing yourtext...")
    time.sleep(1)
    if positive_score > negative_score:
       results = "positive"
       confidence = random.randint(80, 99)
    elif negative_score > positive_score:
        results = "negative"
        confidence = random.randint(80, 99)
    else:
        results = "neutral"
        confidence = random.randint(50, 75)

    print("\n" + "-" * 35)
    print("AI result:", results)
    print("confidence:", confidence, "%")
    print("-" *35)
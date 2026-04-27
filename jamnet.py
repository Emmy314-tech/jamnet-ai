import random
import json
import os

print("JamNet AI 🤖 starting...")

# load memory
if os.path.exists("jamnet_brain.json"):
    with open("jamnet_brain.json", "r") as f:
        brain = json.load(f)
else:
    brain = {}

memory = {}

# personality greeting
print("JamNet AI is online 🔥")

while True:
    user = input("You: ").lower()

    if user == "exit":
        break

    # ===== MEMORY SYSTEM =====
    if "my name is" in user:
        name = user.split("my name is")[-1].strip()
        memory["name"] = name
        print(f"JamNet: Nice to meet you {name} 😎")
        continue

    if "what is my name" in user:
        print("JamNet:", memory.get("name", "I don't know yet 😅"))
        continue

    # ===== LEARNING SYSTEM =====
    words = user.split()

    for i in range(len(words)-1):
        if words[i] not in brain:
            brain[words[i]] = []
        brain[words[i]].append(words[i+1])

    # ===== RESPONSE SYSTEM =====
    if words and words[-1] in brain:
        current = words[-1]
        sentence = [current]

        for _ in range(6):
            if current in brain:
                current = random.choice(brain[current])
                sentence.append(current)
            else:
                break

        print("JamNet:", " ".join(sentence))
    else:
        print("JamNet: teach me more 😅")

# save brain
with open("jamnet_brain.json", "w") as f:
    json.dump(brain, f)

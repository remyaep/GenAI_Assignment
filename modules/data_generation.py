"""
Module: data_generation.py
Generates a dataset with a mix of short/long texts, including Hindi/Hinglish.
"""
import random

SAMPLE_HINDI = [
    "यह एक उदाहरण वाक्य है।",
    "मुझे चाय पसंद है।",
    "आज मौसम अच्छा है।",
    "क्या हाल है?",
    "यहाँ आओ, बैठो।"
]

SAMPLE_HINGLISH = [
    "Yeh bahut accha hai!",
    "Mujhe pizza khana hai.",
    "Kal school jaana hai.",
    "Tu kaisa hai?",
    "Aaj ka plan kya hai?"
]

SAMPLE_ENGLISH = [
    "This is a sample sentence.",
    "I love programming in Python.",
    "The weather is nice today.",
    "Let's go for a walk.",
    "How are you doing?"
]

def generate_record(idx):
    lang = random.choices(['en', 'hi', 'hi-en'], weights=[0.5, 0.25, 0.25])[0]
    if lang == 'en':
        text = random.choice(SAMPLE_ENGLISH)
    elif lang == 'hi':
        text = random.choice(SAMPLE_HINDI)
    else:
        text = random.choice(SAMPLE_HINGLISH)
    # Add some variety in length
    if random.random() > 0.5:
        text = " ".join([text] * random.randint(2, 8))
    return {"id": idx, "text": text, "lang": lang}

def generate_dataset(n=300):
    return [generate_record(i) for i in range(1, n+1)]

if __name__ == "__main__":
    import json
    import os
    data = generate_dataset()
    out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'generated.json')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Generated {len(data)} records at {out_path}.")

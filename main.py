import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.8-flash"
WEAK_FILE = "weak_topics.json"


def load_notes(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def make_quiz(notes, count=5):
    prompt = (
        f"Read these study notes and write {count} short quiz questions. "
        "Return ONLY a JSON list. Each item must have: "
        "\"topic\", \"question\", and \"answer\".\n\nNOTES:\n" + notes
    )
    response = client.models.generate_content(model=MODEL, contents=prompt)
    text = response.text.strip()
    text = text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(text)


def check_answer(question, correct, given):
    prompt = (
        f"Question: {question}\nCorrect answer: {correct}\n"
        f"Student answer: {given}\n"
        "Reply with only the word CORRECT or WRONG, then a dash and a one-line explanation."
    )
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text.strip()


def load_weak():
    if os.path.exists(WEAK_FILE):
        with open(WEAK_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_weak(weak):
    with open(WEAK_FILE, "w", encoding="utf-8") as f:
        json.dump(weak, f, indent=2)


def main():
    path = input("Path to your notes file (for example notes.txt): ").strip()
    notes = load_notes(path)
    print("\nMaking your quiz...\n")
    quiz = make_quiz(notes)
    weak = load_weak()
    score = 0

    for i, item in enumerate(quiz, start=1):
        print(f"Q{i} [{item['topic']}]: {item['question']}")
        given = input("Your answer: ")
        verdict = check_answer(item["question"], item["answer"], given)
        print(verdict + "\n")
        if verdict.upper().startswith("CORRECT"):
            score += 1
        else:
            weak[item["topic"]] = weak.get(item["topic"], 0) + 1

    save_weak(weak)
    print(f"Score: {score} out of {len(quiz)}")
    if weak:
        print("\nTopics to review (most missed first):")
        for topic, misses in sorted(weak.items(), key=lambda x: -x[1]):
            print(f"- {topic}: missed {misses} time(s)")


if __name__ == "__main__":
    main()
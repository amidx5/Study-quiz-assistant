# Study Quiz Assistant

A small Python tool that turns my study notes into a quiz. It reads a text file of notes, asks the Gemini API to write quiz questions, checks my answers, and keeps track of the topics I miss most.

Built as a learning project while I study AI, APIs and data science.

## What it does

- Reads notes from a plain text file
- Generates short quiz questions with the Gemini API
- Checks each answer and explains what was wrong
- Saves missed topics so I know what to review

## How to run it

1. Clone the repo and open the folder.
2. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate
3. Install the packages:
   pip install google-genai python-dotenv
4. Get a free API key from Google AI Studio.
5. Create a file called .env and add this line:
   GEMINI_API_KEY=your-key-here
6. Put your notes in notes.txt.
7. Run it:
   python3 main.py

## What I learned

- Calling an AI model through an API from Python
- Keeping secrets out of GitHub with .env and .gitignore
- Using Git and GitHub for the first time

## Next steps

- Retry automatically when the API is busy
- Support longer notes and PDF files
- Rebuild it in Rust
# # from utils.audio_processor import process_input
# # from core.transcriber import transcribe_all

# # source = "https://www.youtube.com/watch?v=tplWXd_T7YQ"

# # chunks = process_input(source)

# # print(transcribe_all(chunks))



# # from dotenv import load_dotenv
# # load_dotenv()
# # from utils.audio_processor import process_input
# # from core.transcriber import transcribe_all
# # import os

# # print("KEY LOADED:", os.getenv("SARVAM_API_KEY"))
# # print("CWD:", os.getcwd())

# # source = "https://www.youtube.com/watch?v=tplWXd_T7YQ"
# # language = "hinglish"   # for sarvam use = "hinglish"

# # chunks = process_input(source)
# # transcript = transcribe_all(chunks, language=language)

# # print("\n=== TRANSCRIPT ===\n")
# # print(transcript)






# from dotenv import load_dotenv
# load_dotenv()   # MUST be before any core/ imports

# from utils.audio_processor import process_input
# from core.transcriber import transcribe_all
# from core.summarize import summarize, generate_title
# from core.extractor import extract_action_items, extract_key_decisions, extract_questions
# import os
# from pathlib import Path

# load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env", override=True)

# key = os.getenv("MISTRAL_API_KEY")

# print("Key exists:", bool(key))
# print("Key length:", len(key) if key else 0)
# print("Key prefix:", key[:5] if key else None)

# source = "https://www.youtube.com/watch?v=_Q-e_nczWqM&t=223s"
# language = "english"   # "english" → Whisper, "hinglish" → Sarvam



# chunks = process_input(source)


# transcript = transcribe_all(chunks, language=language)
# print("\n" + "=" * 60)
# print("📝 TRANSCRIPT")
# print("=" * 60)
# print(transcript[:500] + "..." if len(transcript) > 500 else transcript)


# title = generate_title(transcript)
# summary = summarize(transcript)

# print("\n" + "=" * 60)
# print(f"📌 TITLE: {title}")
# print("=" * 60)
# print("\n📋 SUMMARY")
# print("-" * 60)
# print(summary)



# action_items = extract_action_items(transcript)
# decisions = extract_key_decisions(transcript)
# questions = extract_questions(transcript)

# print("\n" + "=" * 60)
# print("✅ ACTION ITEMS")
# print("=" * 60)
# print(action_items)

# print("\n" + "=" * 60)
# print("🔑 KEY DECISIONS")
# print("=" * 60)
# print(decisions)

# print("\n" + "=" * 60)
# print("❓ OPEN QUESTIONS")
# print("=" * 60)
# print(questions)




from dotenv import load_dotenv
import os
from pathlib import Path

# Load .env before importing core modules
load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env", override=True)

from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarize import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions

# Check Groq API key
key = os.getenv("GROQ_API_KEY")

print("Key exists:", bool(key))
print("Key length:", len(key) if key else 0)

source = "https://www.youtube.com/watch?v=_Q-e_nczWqM&t=223s"
language = "english"   # "english" → Whisper, "hinglish" → Sarvam

chunks = process_input(source)

transcript = transcribe_all(chunks, language=language)

print("\n" + "=" * 60)
print("📝 TRANSCRIPT")
print("=" * 60)
print(transcript[:500] + "..." if len(transcript) > 500 else transcript)

title = generate_title(transcript)
summary = summarize(transcript)

print("\n" + "=" * 60)
print(f"📌 TITLE: {title}")
print("=" * 60)
print("\n📋 SUMMARY")
print("-" * 60)
print(summary)

action_items = extract_action_items(transcript)
decisions = extract_key_decisions(transcript)
questions = extract_questions(transcript)

print("\n" + "=" * 60)
print("✅ ACTION ITEMS")
print("=" * 60)
print(action_items)

print("\n" + "=" * 60)
print("🔑 KEY DECISIONS")
print("=" * 60)
print(decisions)

print("\n" + "=" * 60)
print("❓ OPEN QUESTIONS")
print("=" * 60)
print(questions)

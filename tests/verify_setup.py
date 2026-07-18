from src.config import BASE_DIR, RAW_DIR, PROCESSED_DIR, GROQ_API_KEY

print(f"Project root : {BASE_DIR}")
print(f"Raw data dir : {RAW_DIR}")
print(f"Processed dir: {PROCESSED_DIR}")
print(f"Groq key set : {'yes' if GROQ_API_KEY else 'NO - check .env'}")
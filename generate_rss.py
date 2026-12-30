import os

api_key = os.environ.get("OTX_API_KEY")

if not api_key:
    raise Exception("OTX_API_KEY not found")

print("OTX API key loaded successfully")
print(f"Key length: {len(api_key)}")

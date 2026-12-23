from google import genai
client = genai.Client( )    # reads GEMINI_API_KEY automatically
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an API is in two sentences.",
)
print(response.text)
print(response.usage_metadata.total_token_count)
#print(response.usage_metadata)
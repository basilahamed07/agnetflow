import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE_URL"),
    model=os.getenv("GROQ_MODEL"),
)

def get_weather(city):
    # simple mock weather
    return f"The weather in {city} is 30°C and sunny."

city = "Chennai"

weather = get_weather(city)

response = llm.invoke(f"User asked weather. Data: {weather}. Give a friendly response.")

print(response.content)
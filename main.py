import os
from dotenv import load_dotenv
import chainlit as cl
from openai import OpenAI

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_API_BASE_URL = os.getenv("GEMINI_API_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")

client = OpenAI(
    api_key=GEMINI_API_KEY,
    base_url=GEMINI_API_BASE_URL
)

@cl.on_chat_start
async def start():
    await cl.Message(content="👋 Hello! I’m your Gemini-powered AI agent.").send()

@cl.on_message
async def message(msg: cl.Message):
    try:
        resp = client.chat.completions.create(
            model="gemini-pro",
            messages=[{"role": "user", "content": msg.content}],
        )
        answer = resp.choices[0].message["content"]
        await cl.Message(content=answer).send()
    except Exception as e:
        await cl.Message(content=f"⚠️ Error: {str(e)}").send()

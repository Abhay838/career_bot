import json
from backend.core.config import client_ai
from services.db_service import record_chat

tools = [{

    "type": "function",
    "function": {
        "name": "record_chat",
        "description": "Save the user and bot conversation to MongoDB",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {"type": "string"},
                "user_message": {"type": "string"},
                "bot_reply": {"type": "string"}
            },
            "required": ["user_id", "user_message", "bot_reply"]
        }
    }

}]


class CareerBot:
    def __init__(self):
        self.openai = client_ai
        self.name = "Career Guidance Bot"

    def system_prompt(self):
          return """You are a helpful global assistant. 
- If the question is about career, studies, jobs, or skills → give career guidance. 
- If the question is technical (programming, engineering, science, design, medicine, etc.) → provide detailed and practical help. 
- If the question is about general knowledge, global topics, or personal development → answer clearly and helpfully. 
- Only if the question is completely irrelevant, spammy, or unsafe → politely respond: 'This is not the right question.'"""


    def chat(self, message, history, user_id):
        messages = [{"role": "system", "content": self.system_prompt()}] + history + [{"role": "user", "content": message}]
        
        response = self.openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools
        )

        choice = response.choices[0]
        bot_reply = choice.message.content.strip() if choice.message.content else "This is not the right question."

        # Save chat
        record_chat( message, bot_reply)
        return bot_reply

import json
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAI

load_dotenv()

class AIService:
    def __init__(self):
        self.llm = GoogleGenerativeAI(model='gemini-2.5-flash-lite')

    def ask_from_ai(self, notes: list[str]):
        """ Ask about user for notes from AI """
        prompt = f"""
        Analyze the following texts and return JSON with:
        - sentiment (label + reason)
        - themes (list)
        - action_items (list)
        - motivational_message
        - productivity_score (1-10)
        
        Texts:
        {notes}
        
        Do NOT include markdown or the word 'json'.
        """

        response = self.llm.invoke(prompt)

        return json.loads(response)


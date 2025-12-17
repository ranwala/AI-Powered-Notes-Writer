from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAI

load_dotenv()

class AIService:
    def __init__(self):
        self.llm = GoogleGenerativeAI(model='gemini-2.5-flash-lite')

    def ask_from_ai(self, notes: list[str]):
        prompt = f"""
        Analyze the following texts and return JSON with:
        - sentiment (label + reason)
        - themes (list)
        - action_items (list)
        - productivity_score (0-100)
        
        Texts:
        {notes}
        """

        response = self.llm.invoke(prompt)

        print(response)


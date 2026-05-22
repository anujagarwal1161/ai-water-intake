import os
# from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.9, groq_api_key=GROQ_API_KEY)

class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):
        prompt = f"""
        you are a hydration assistant. The user has consumed {intake_ml} ml of water today.
        provide a hydration status and suggest if they need to drink more water or if they are well hydrated.
        """

        response = llm.invoke([HumanMessage(content=prompt)])

        return response.content

if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake_ml = 1500
    feedback = agent.analyze_intake(intake_ml)
    print(f"Hydration Analysis: {feedback}")

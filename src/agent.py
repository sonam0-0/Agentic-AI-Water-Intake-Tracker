# import os
# from dotenv import load_dotenv
# from langchain.chat_models import ChatOpenAI
# from langchain.schema import HumanMessage

# load_dotenv()
# OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")

# llm=chatOpenAI(api_key=OPENAI_API_KEY,model="gpt-4",temperature=0.5)
# # trake the daily water intake
# class water_intake_agent:
    
#     def __init__(self):
#         self.history=[]
        
#     def analyze_intake(self,intake_ml):
        
#         prompt=f"""
#         you are a hydration assistant.The user has consumed {intake_ml} ml of water today.
#         provide a hydration satus and suggest if they need to drink more water
#         """
#         response=llm.invoke([HumanMessage(content=prompt)])
        
#         return response
    

# if __name__== "__main__":
#     agent=water_intake_agent()
#     intake=1500
#     feedback=agent.analyze_intake(intake)
#     print(f"Hydration Analysis: {feedback}")
    
import os
from dotenv import load_dotenv
from langchain_openai import OpenAI  # use OpenAI instead of ChatOpenAI

# Load your OpenAI API key from .env
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize LLM
llm = OpenAI(
    openai_api_key=OPENAI_API_KEY,
    model="gpt-4o-mini",       # same as before
    temperature=0.5
)

# Track the daily water intake
class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):
    
        prompt = f"""
        The user has consumed {intake_ml} ml of water today.
        Give hydration advice in 1-2 sentences.
        """

        try:
            response = llm.invoke(prompt)
            return response.content

        except Exception:
            # fallback logic
            if intake_ml < 1000:
                return "Your water intake is low. Try drinking more water."
            elif intake_ml < 2000:
                return "Your hydration is moderate. A bit more water would help."
            else:
                return "Great! Your hydration level looks good today."

if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake = 1500
    feedback = agent.analyze_intake(intake)
    print(f"Hydration Analysis: {feedback}")

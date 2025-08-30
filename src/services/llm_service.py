from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os

class LLMService:
    def __init__(self, api_key: str = os.getenv("OPENAI_API_KEY")):
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        self.llm = OpenAI(api_key=api_key, temperature=0.2)

    def extract_customer_info(self, conversation: str) -> dict:
        prompt = PromptTemplate(
            input_variables=["conversation"],
            template="""
            Extract the customer's name, mobile number, and address from the following conversation.
            Return the information as a JSON object with the keys "name", "mobile", and "address".
            If any information is missing, the value should be null.

            Conversation:
            {conversation}

            JSON Output:
            """
        )
        chain = LLMChain(llm=self.llm, prompt=prompt)
        result = chain.run(conversation)
        return result

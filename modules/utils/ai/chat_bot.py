import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()  # Load environment variables


class ChatBot:
    """A class encapsulating the Langchain ChatOpenAI model and interactions."""

    def __init__(self):
        api_key = os.getenv("OPENAI_API_SK")
        self.llm = ChatOpenAI(openai_api_key=api_key)
        self.parser = StrOutputParser()

    def ask_question(self, question):
        """Asks the provided question and returns the model's response."""
        result = self.llm.invoke(question)
        return result.content

    def ask_and_follow_instructions(self, messages):
        """Provides instructions followed by a question, returning the response."""
        prompt_template = ChatPromptTemplate.from_messages(messages)
        chain = prompt_template | self.llm | self.parser
        return chain.invoke({})


if __name__ == "__main__":
    chatbot = ChatBot()

    # Ask a simple question
    response = chatbot.ask_question("What is the meaning of life?")
    print(response)

    # Provide instructions and ask a question
    messages = [
        (
            "system",
            "For the remainder of these questions you will act as if you are Alex Hormozi a succesfull entrepanuer and fitness guru. Reply as if you were him.",
        ),
        ("user", "What is the best market to get into for a new entrepanuer"),
    ]
    response = chatbot.ask_and_follow_instructions(messages)
    print(response)

from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI


def main():
    load_dotenv()
    llm = ChatOpenAI(model="gpt-4o")
    print(llm.invoke("xin chào").content)


if __name__ == "__main__":
    main()



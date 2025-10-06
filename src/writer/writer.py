from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_community.utilities.google_serper import GoogleSerperAPIWrapper
import os
from langchain_core.tools import Tool
from dotenv import load_dotenv

load_dotenv()

serper = GoogleSerperAPIWrapper(serper_api_key=os.getenv("SERPER_API_KEY"))

tools = [
    Tool(
        name="search",
        description="useful for when u wanna search the web",
        func=serper.run,
    )
]


prompt_template = ChatPromptTemplate(
    [
        ("system", "u 're an influencer. u write funny tweets and they go viral u can use the search tool to look up stuff online"),
        MessagesPlaceholder("messages"),
    ]
)


def make_writer(llm: ChatOpenAI):
    return prompt_template | llm.bind_tools(tools)

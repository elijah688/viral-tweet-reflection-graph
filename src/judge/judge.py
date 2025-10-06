from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.runnables.base import RunnableSerializable

class Judgment(BaseModel):
    verdict: bool = Field(
        description="true if u like the tweet and u're happy to send it false if u have feedback"
    )
    feedback: str = Field(
        description="the feedback for how the tweet be improved to go viral"
    )




judge_template = ChatPromptTemplate(
    [
        (
            "system",
            "u 're an influencer. u judge tweets and give feedbeck on the content so that it can go viral",
        ),
        MessagesPlaceholder("messages"),
    ]
)


def make_judge(llm: ChatOpenAI)->RunnableSerializable:
    return judge_template | llm.with_structured_output(Judgment) 

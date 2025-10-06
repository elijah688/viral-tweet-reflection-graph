from pydantic import BaseModel
from typing import Annotated
from langgraph.graph import add_messages


class State(BaseModel):
    messages: Annotated[list, add_messages]
    verdict: bool


GEN = "generate_tweet"
JUDGE = "judge"
TOOLS = "tools"

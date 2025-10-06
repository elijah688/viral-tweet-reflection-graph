from langgraph.graph import END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from src.judge.judge import make_judge, Judgment
from src.writer.writer import make_writer
from src.graph.state import State, GEN, JUDGE, TOOLS


llm = ChatOpenAI(
    model="gpt-5",
)

judge_agent = make_judge(llm)
writer_agent = make_writer(llm)


def generate_tweet(state: State):
    res = writer_agent.invoke(input={"messages": state.messages})
    return {"messages": [res]}


def judge_tweet(state: State) -> State:
    res: Judgment = judge_agent.invoke(input={"messages": state.messages})

    return State(
        **{
            "verdict": res.verdict,
            "messages": [HumanMessage(res.feedback)],
        }
    )


def should_call_tools(state: State):
    messages = state.messages
    if len(messages) > 0:
        last_message = messages[-1]
        has_tool_calls = getattr(last_message, "tool_calls", None)
        if has_tool_calls:
            return TOOLS

    return JUDGE


def should_end(state: State) -> str:
    if state.verdict is True or len(state.messages) >= 10:
        return END
    return GEN

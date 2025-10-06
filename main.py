from langchain_core.messages import HumanMessage, AIMessage
from src.save.save import save_graph
from datetime import datetime
from typing import Any
from src.graph.graph import graph
from src.graph.state import State


def main():
    compiled = graph.compile()
    save_graph(compiled.get_graph().draw_mermaid_png())

    now = datetime.now().date()
    events = compiled.stream(
        State(
            **{
                "verdict": False,
                "messages": [
                    HumanMessage(
                        f"write a funny tweet in 50 tokens that will go viral about something that's in the news for {now}"
                    )
                ],
            }
        )
    )

    approved_tweet = ""
    for m in events:
        for k, v in dict[str, dict[str, Any]](m).items():
            messages: list[AIMessage | HumanMessage] = v.get("messages", [])
            if len(messages) > 0 and "generate_tweet" == k:
                last_message = messages[-1]
                approved_tweet = last_message.content
    print(approved_tweet)


if __name__ == "__main__":
    main()

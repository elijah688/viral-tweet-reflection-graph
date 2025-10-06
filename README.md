# 🪞 ReflectTweet

A self-reflecting tweet generator that won’t stop until it goes viral.  
Built with **LangGraph**, it follows the **Reflector Pattern** — a loop where an LLM generates, critiques, and improves its own output until it’s “good enough.”

---

## 🧩 How It Works

```python
from langgraph.graph import StateGraph, END
from src.writer.writer import tools
from langgraph.prebuilt import ToolNode
from src.graph.state import JUDGE, GEN, TOOLS, State
from src.graph.nodes import generate_tweet, judge_tweet, should_call_tools, should_end
````

### Graph Structure

| Phase          | Node    | Function                                                       |
| -------------- | ------- | -------------------------------------------------------------- |
| **Generation** | `GEN`   | Creates a candidate tweet (`generate_tweet`).                  |
| **Tool Use**   | `TOOLS` | Uses helper functions for facts or trends (`ToolNode(tools)`). |
| **Reflection** | `JUDGE` | Critiques and decides if it’s viral-worthy (`judge_tweet`).    |
| **End**        | `END`   | Stops when `verdict=True or rounds >= 5`.                                     |

**Control Flow**

```
GEN → should_call_tools → TOOLS or JUDGE
TOOLS → GEN
JUDGE → should_end → END or GEN
```

This forms a closed reflective loop — the **reflector pattern** — where each iteration uses feedback to improve the next generation.

---

## 🧠 State

The `State` object tracks:

* `verdict`: whether the current tweet passed judgment.
* `messages`: chat-like history of AI and human exchanges.

---

## ▶️ Run

```bash
make run
```

This will:

* Compile the LangGraph state machine.
* Render its structure as a Mermaid PNG in `./output/graph.png`.
* Stream execution until a final approved tweet is produced.
* Print the viral tweet to the console.

---

## 🪶 Example Output

```
"BREAKING: My fridge just unsubscribed from meal prep. #adulting #fail"
```

---

## 🔧 Extend

* Add more creative tools in `src/writer/writer.py` (e.g., news fetchers, trend analyzers).
* Adjust `should_end` to change how strict the critic is.
* Swap `judge_tweet` for another reflection logic (e.g., brand-safe filtering, sentiment tuning).

---

## 🧩 The Reflector Pattern

> A loop where an agent **creates**, **evaluates**, and **refines** its own output using structured feedback.

In this graph:

1. **Generation** produces an idea.
2. **Judgment** evaluates it.
3. **Conditionals** decide whether to improve or stop.

That’s reflection — an iterative self-improvement cycle.

---

## 🧰 Requirements

* `langgraph`
* `langchain_openai`
* `pydantic`
* `uv`
* `datetime`

---

## ⚖️ License

MIT. May cause excessive tweet quality and occasional self-awareness.
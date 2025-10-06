from langgraph.graph import StateGraph, END
from src.writer.writer import tools
from langgraph.prebuilt import ToolNode
from src.graph.state import JUDGE, GEN, TOOLS, State
from src.graph.nodes import generate_tweet, judge_tweet, should_call_tools, should_end

graph = StateGraph(State)

graph.set_entry_point(GEN)

graph.add_node(GEN, generate_tweet)
graph.add_node(TOOLS, ToolNode(tools))
graph.add_node(JUDGE, judge_tweet)

graph.add_conditional_edges(GEN, should_call_tools, {JUDGE: JUDGE, TOOLS: TOOLS})
graph.add_edge(TOOLS, GEN)

graph.add_conditional_edges(JUDGE, should_end, {END: END, GEN: GEN})


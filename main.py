import streamlit as st
from typing import Annotated, TypedDict
from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
from langgraph.graph import StateGraph, END
from langgraph.graph.message import AnyMessage, add_messages
from langgraph.prebuilt import ToolNode

# 1. PAGE CONFIG
st.set_page_config(page_title="Total Local Agent", layout="wide")
st.title("🌐 100% Local Agentic Search")
st.info("No API keys required. This app uses Ollama for brainpower and DuckDuckGo for live web data.")

# Sidebar for Model Selection
with st.sidebar:
    st.header("Settings")
    model_name = st.selectbox(
        "Ollama Model", 
        ["llama3.1", "mistral", "qwen2.5-coder"], 
        help="Ensure you have run 'ollama pull <model>' first."
    )

# 2. DEFINE THE GRAPH STATE
class AgentState(TypedDict):
    # This keeps track of the conversation history
    messages: Annotated[list[AnyMessage], add_messages]

# 3. INITIALIZE TOOLS & LLM (No Keys Needed!)
# DuckDuckGoSearchRun works out of the box without a key
search_tool = DuckDuckGoSearchRun()
tools = [search_tool]
tool_node = ToolNode(tools)

# Initialize local LLM and bind the tools
llm = ChatOllama(model=model_name, temperature=0)
llm_with_tools = llm.bind_tools(tools)

# 4. DEFINE NODES & ROUTING LOGIC
def agent_node(state: AgentState):
    """The brain: calls the LLM to decide what to do."""
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

def router_function(state: AgentState) -> str:
    """The traffic cop: directs flow to a tool or the user."""
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "call_tool"
    return END

# 5. ASSEMBLE THE LANGGRAPH WORKFLOW
workflow = StateGraph(AgentState)
workflow.add_node("agent", agent_node)
workflow.add_node("call_tool", tool_node)

workflow.set_entry_point("agent")
workflow.add_conditional_edges("agent", router_function)
workflow.add_edge("call_tool", "agent")

app = workflow.compile()

# 6. STREAMLIT INTERFACE
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input Loop
if prompt := st.chat_input("What's happening in the news today?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        status_box = st.status("Thinking...", expanded=True)
        full_response = ""
        
        # Run the agentic loop
        inputs = {"messages": [("user", prompt)]}
        
        # Stream events from LangGraph
        for event in app.stream(inputs, stream_mode="values"):
            last_msg = event["messages"][-1]
            
            # Logic to update UI based on message type
            if last_msg.type == "ai" and last_msg.tool_calls:
                status_box.update(label="🔍 Searching DuckDuckGo...", state="running")
            
            elif last_msg.type == "tool":
                status_box.update(label="✅ Found information. Summarizing...", state="running")
            
            elif last_msg.type == "ai" and not last_msg.tool_calls:
                status_box.update(label="Process Complete", state="complete", expanded=False)
                full_response = last_msg.content
                st.markdown(full_response)
        
        st.session_state.messages.append({"role": "assistant", "content": full_response})
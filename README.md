# 100% Local Agentic Search
A Streamlit-based application that provides an agentic search experience using local Ollama models and DuckDuckGo for web data retrieval. No API keys required—everything runs locally on your machine.

## 🚀 Features
Local LLM Integration: Uses Ollama to run large language models locally (e.g., llama3.1, mistral, qwen2.5-coder).
Web Search Tool: Integrates DuckDuckGo search for real-time information gathering.
Agentic Workflow: Built with LangGraph for intelligent decision-making and tool usage.
Interactive Chat Interface: Streamlit-powered UI for seamless user interaction.
No API Keys Needed: Fully self-contained and privacy-focused.
## Prerequisites
Python 3.12 or higher
Ollama installed and running
Pull the required Ollama models:

## 📦 Installation

Clone or download this repository.
## Install dependencies:

## Usage
Run the application with Streamlit:

Open the app in your browser.
Select an Ollama model from the sidebar.
Enter a query in the chat input (e.g., "What's happening in the news today?").
The agent will search DuckDuckGo if needed and provide a response.
How It Works
The app uses a LangGraph workflow to manage an agent that can call tools:

Agent Node: Decides whether to use tools or respond directly.
Tool Node: Executes DuckDuckGo searches.
Routing Logic: Directs the flow based on tool calls.
All processing happens locally, ensuring privacy and no external API dependencies.

## License
MIT

 
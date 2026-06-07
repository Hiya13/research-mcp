# 🔬 Research Assistant MCP Server

A personal AI research assistant built with **Model Context Protocol (MCP)** 
that searches the web, filters out AI-generated content, and produces 
structured research reports — all running **100% locally** with Ollama.

## ✨ What makes this unique
Most RAG/research tools save everything they find. This one doesn't.  
Every page fetched from the web is scored by a **human content filter** 
before being saved. AI-generated content is discarded automatically.

## 🏗️ Architecture
User Query
↓
MCP Client (LangChain ReAct Agent)
↓
MCP Server (FastMCP) — 5 tools:

search_web()           → fetches results via DuckDuckGo
filter_human_content() → scores text, discards AI-generated pages ← unique
save_note()            → saves verified human content as Markdown
read_notes()           → reads all saved notes
generate_report()      → compiles final Markdown report
↓
Ollama (llama3.2) — runs locally, no API key needed

## 🛠️ Tech Stack
- **FastMCP** — MCP server framework
- **LangChain + LangGraph** — ReAct agent orchestration
- **Ollama (llama3.2)** — local LLM, free, no API key
- **DuckDuckGo Search** — web search
- **Python 3.12**

## 🚀 Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/hiya13/research-mcp.git
cd research-mcp
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install dependencies
```bash
pip install fastmcp langchain langchain-core langchain-ollama langchain-mcp-adapters langgraph ddgs python-dotenv httpx ollama
```

### 4. Install Ollama + pull model
Download from [ollama.com](https://ollama.com), then:
```bash
ollama pull llama3.2
```

### 5. Run the MCP server (Terminal 1)
```bash
python -m mcp_server.server
```

### 6. Run the agent (Terminal 2)
```bash
python -m agent.main_agent "your research topic here"
```

## 📁 Project Structure
research-mcp/
├── mcp_server/
│   ├── server.py          # FastMCP server entry point
│   └── tools/
│       ├── search.py      # Web search tool
│       ├── filter.py      # AI content filter (unique contribution)
│       ├── notes.py       # Save/read notes tools
│       └── report.py      # Report generation tool
├── agent/
│   ├── llm.py             # Ollama LLM setup
│   ├── mcp_client.py      # MCP client config
│   └── main_agent.py      # ReAct agent entry point
└── data/
└── notes/             # Saved research notes

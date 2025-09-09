# Agents Playground

## Getting Started

This project is designed to work with [LangGraph Server](https://langchain-ai.github.io/langgraph/concepts/langgraph_server/#langgraph-server) and [LangGraph Studio](https://langchain-ai.github.io/langgraph/concepts/langgraph_studio/), a visual debugging IDE for LangGraph applications.

### Prerequisites

1. **Install dependencies**:

```sh
# Create python 3.12 virtual environment
python3.12 -m venv venv
source venv/bin/activate

# Install dependencies
poetry install
```

2. **Configure environment variables**:

Configure your environment variables accordingly, provide LANGSMITH_API_KEY (you can sign up for one) and NEXUS_MCP_GATEWAY_URL to Nexus AI Router:

```sh
cp example.env .env
```

### LLM Provider Configuration

The backend supports multiple LLM providers. Configure your preferred provider in the `.env` file:

#### For OpenAI (default):
```sh
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o
OPENAI_BASE_URL=https://api.openai.com/v1
MODEL_TEMPERATURE=0
```

#### For Azure OpenAI:
```sh
LLM_PROVIDER=azureopenai
AZURE_OPENAI_API_KEY=your_azure_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
MODEL_TEMPERATURE=0
```

#### For Ollama:
```sh
LLM_PROVIDER=ollama
OLLAMA_MODEL=qwen3
OLLAMA_BASE_URL=http://localhost:11434
MODEL_TEMPERATURE=0
```

### Running with LangGraph Server

3. **Start the LangGraph Server**:

```sh
langgraph dev --port 8123
```

This will start the server at `http://localhost:8123` and automatically open LangGraph Studio in your browser.

### Using LangGraph Studio

LangGraph Studio provides a visual interface for:
- **Interactive debugging**: Step through your agent workflows
- **State inspection**: View and edit agent state at any point
- **Real-time development**: Hot reload changes as you edit your code
- **Multi-agent visualization**: See how agents interact and route requests

### Agent Reasoning Configuration

Control agent verbosity and reasoning display:

```sh
# Debug output for all agent
GLOBAL_DEBUG=true

# Debug output control (per agent)
MCP_AGENT_DEBUG=true
# ... other agent debug flags
```

## License
Distributed under the MIT License. See LICENSE for more info.

"""
MCP Agent using LangGraph's create_react_agent.
This agent manages MCP operations.

Debug Configuration:
- Set environment variable MCP_AGENT_DEBUG=false to disable debug output
- Default: debug output is enabled
"""

from langgraph.prebuilt import create_react_agent
from langchain_core.runnables import RunnableConfig
from langgraph.graph import MessagesState, StateGraph, END
from mcp_use.client import MCPClient
from mcp_use.adapters.langchain_adapter import LangChainAdapter
import os
import asyncio

# Import utility functions
from app.utils import create_llm_model, debug_print, handle_graph_compilation_error, get_debug_enabled
from app.utils.prompt_loader import load_prompt

# Define agent name for debugging
AGENT_NAME = "MCP_AGENT"

class MCPAgentState(MessagesState):
    """State for the MCP Agent"""
    pass

def get_mcp_config() -> dict:
    """Get MCP configuration"""        
    return {
        "mcpServers": {
            "nexus": {
                "url": os.environ.get("NEXUS_MCP_GATEWAY_URL", "http://localhost:3002/mcp"),
            },
        },
    }

async def mcp_node(state: MCPAgentState, config: RunnableConfig):
    """
    Agent node that uses MCP tools dynamically.
    """
    await debug_print("DEBUG: ===== EXECUTING AGENT NODE =====", agent_name=AGENT_NAME)
    
    try:
        mcp_config = get_mcp_config()

        # Create adapter instance
        adapter = LangChainAdapter()
        # Create MCPClient from config file
        client = MCPClient.from_dict(mcp_config)
        # Get LangChain tools with a single line
        mcp_tools = await adapter.create_tools(client)
        await debug_print(f"DEBUG: Loaded {len(mcp_tools)} MCP tools", agent_name=AGENT_NAME)
        
        # Create the React agent with MCP tools
        react_agent = create_react_agent(
            model=create_llm_model(AGENT_NAME),
            tools=mcp_tools,
            prompt=await load_prompt(AGENT_NAME.lower()),
            name=AGENT_NAME.lower()
        )
        
        # Prepare input for the react agent
        agent_input = {
            "messages": state["messages"]
        }
        
        # Execute the react agent using ainvoke with metadata
        agent_config: RunnableConfig = {
            "metadata": {"agent_name": AGENT_NAME.lower()},
            "tags": [AGENT_NAME.lower()]
        }
        
        if get_debug_enabled(AGENT_NAME):
            agent_response = await react_agent.ainvoke(agent_input, config=agent_config, print_mode="values")
        else:
            agent_response = await react_agent.ainvoke(agent_input, config=agent_config)
        
        await debug_print("DEBUG: Agent completed successfully", agent_name=AGENT_NAME)
        
        # Return the updated messages
        return {"messages": agent_response.get("messages", [])}
            
    except Exception as e:
        await debug_print(f"ERROR: Failed to execute agent: {str(e)}", agent_name=AGENT_NAME)
        await handle_graph_compilation_error(e, AGENT_NAME)
        raise

async def create_graph():
    """
    Create the graph following LangGraph patterns.
    Workflow with dynamic MCP tool loading.
    """
    await debug_print("DEBUG: ===== BUILDING AGENT WORKFLOW =====", agent_name=AGENT_NAME)
    
    try:
        # Define the workflow graph
        workflow = StateGraph(MCPAgentState)
        workflow.add_node("mcp_node", mcp_node)
        workflow.set_entry_point("mcp_node")
        workflow.add_edge("mcp_node", END)

        # Compile the workflow graph
        graph = workflow.compile(name=f"{AGENT_NAME.lower()}")
        
        await debug_print("DEBUG: Agent workflow created successfully", agent_name=AGENT_NAME)
        return graph
        
    except Exception as e:
        await debug_print(f"ERROR: Failed to build agent workflow: {str(e)}", agent_name=AGENT_NAME)
        await handle_graph_compilation_error(e, AGENT_NAME)
        raise

# Create and export the graph
graph = asyncio.run(create_graph())
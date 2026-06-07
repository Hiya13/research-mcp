import asyncio
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent

from agent.llm import get_llm
from agent.mcp_client import get_mcp_client

load_dotenv()


async def run_research_agent(topic: str) -> None:
    """
    Run the full research workflow for a given topic.

    Args:
        topic: The research topic (e.g. "Agentic AI").
    """
    print(f"\n🤖 Research Assistant starting up...")
    print(f"📌 Topic: {topic}\n")
    print("─" * 60)

    client = get_mcp_client()

    async with client.session("research_assistant") as session:

        print("🔧 Loading MCP tools...")
        tools = await load_mcp_tools(session)
        print(f"   Loaded {len(tools)} tool(s): {[t.name for t in tools]}\n")

        system_prompt = (
            "You are ResearchBot, a personal AI research assistant. "
            "When given a topic, you must: "
            "1. Search the web multiple times to gather information. "
            "2. Save important findings using save_note(). "
            "3. At the end, generate a final report using generate_report(). "
            "Always include source URLs in your notes. Be thorough."
        )

        human_message = (
            f"Research the topic: **{topic}**\n\n"
            "Follow this process strictly:\n"
            "1. Search for core definitions using search_web().\n"
            "2. For EACH search result, run filter_human_content() on the text.\n"
            "3. Only save notes using save_note() if filter result label is 'human' or 'uncertain'.\n"
            "4. Discard any content where label is 'ai_generated'.\n"
            "5. Search for recent developments and repeat steps 2-4.\n"
            "6. Search for real-world applications and repeat steps 2-4.\n"
            "7. Generate a final report using generate_report().\n"
            "Always include source URLs in your notes."
        )

        llm = get_llm()
        agent = create_react_agent(llm, tools)

        print(f"🔬 Starting research on: '{topic}'")
        print("=" * 60)

        result = await agent.ainvoke(
            {
                "messages": [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=human_message),
                ]
            },
            config={"recursion_limit": 50},
        )

        print("\n✅ Research complete!")
        print("=" * 60)
        final_message = result["messages"][-1].content
        print(final_message)


if __name__ == "__main__":
    import sys
    topic = sys.argv[1] if len(sys.argv) > 1 else "Agentic AI"
    asyncio.run(run_research_agent(topic))
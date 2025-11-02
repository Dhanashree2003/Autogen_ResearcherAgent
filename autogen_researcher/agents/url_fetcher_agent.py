from autogen_agentchat.agents import AssistantAgent
from autogen_core.tools import FunctionTool
from tools.search_tool import search_urls_tool

class URLFetcherAgent(AssistantAgent):
    def __init__(self, name, model_client):
        # Define search tool
        search_tool = FunctionTool(
            func=search_urls_tool,
            name="search_urls",
            description="Search for URLs relevant to company/product/intent"
        )

        # Initialize the assistant agent
        super().__init__(
            name=name,
            model_client=model_client,
            description="Searches for relevant URLs based on company, product, and intent",
            tools=[search_tool]
        )

    async def run(self, company: str, product: str, intent: str, subsections: dict):
        query = f"{company} {product} {intent} {' '.join(subsections.keys())}"

        tools_list = getattr(self, "_tools", None) or getattr(self, "tools", None)
        if not tools_list:
            raise ValueError("No tools found in URLFetcherAgent")

        search_tool = None
        for t in tools_list:
            if getattr(t, "name", None) == "search_urls":
                search_tool = t
                break

        if not search_tool:
            raise ValueError("Tool 'search_urls' not found in URLFetcherAgent")

        # ✅ Use .run instead of ainvoke or call
        result = await search_urls_tool(inputs={"query": "OpenAI"})




        return {
            "query": query,
            "urls": result.get("urls", [])
        }

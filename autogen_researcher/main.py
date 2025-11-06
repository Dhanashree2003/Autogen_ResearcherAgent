# import asyncio
# import json
# from config import GEMINI_MODEL, GEMINI_API_KEY
# from autogen_ext.models.openai import OpenAIChatCompletionClient
# from agents.url_fetcher_agent import URLFetcherAgent
# from agents.scraper_agent import ScraperAgent
# from agents.extractor_agent import ExtractorAgent
# from agents.report_generator_agent import ReportGeneratorAgent
# import os

# async def main():
#     # Configure Gemini LLM client
    
#     gemini_llm = OpenAIChatCompletionClient(
#         model=GEMINI_MODEL,
#         api_key=GEMINI_API_KEY,
#         temperature=0.5
#     )


#     # Instantiate agents
#     url_agent = URLFetcherAgent("url_fetcher", model_client=gemini_llm)
#     scraper_agent = ScraperAgent("scraper", model_client=gemini_llm)
#     extractor_agent = ExtractorAgent("extractor", model_client=gemini_llm)
#     reporter_agent = ReportGeneratorAgent("reporter", model_client=gemini_llm)

#     # Example user input
#     company = "ExampleCorp"
#     product = "ExProduct"
#     intent = "technical summary"
#     subsections_spec = {
#         "capabilities_limits": {
#             "group": "capabilities_limits",
#             "relevant": True,
#             "topic": "Product Capabilities & Limitations",
#             "capabilities": [],
#             "limits": [],
#             "notes": ""
#         },
#         "provenance": {
#             "group": "provenance",
#             "relevant": True,
#             "topic": "Source Provenance",
#             "source": {
#                 "source_id": "",
#                 "title": "",
#                 "url": "",
#                 "publisher": "",
#                 "published_date": "",
#                 "accessed_date": "",
#                 "doc_type": ""
#             },
#             "untime_summary": {
#                 "detected_language": "",
#                 "word_count": 0
#             },
#             "note": ""
#         }
#     }

#     # Step 1: search URLs
#     search_output = await url_agent.run(company, product, intent, subsections_spec)
#     print("Search output:\n", json.dumps(search_output, indent=2))

#     if not search_output.get("urls"):
#         await gemini_llm.close()
#         return {"error": "No URLs found"}
    
#         print("No URLs found. Exiting.")
#         return

#     # Step 2: scrape first URL
#     first_url = search_output["urls"][0]["url"]
#     scrape_output = await scraper_agent.run(first_url)
#     print("Scrape output:\n", json.dumps(scrape_output, indent=2)[:500])

#     # Step 3: extract structured JSON
#     extract_output = await extractor_agent.run(scrape_output["content"], intent, subsections_spec)
#     print("Extract output:\n", json.dumps(extract_output, indent=2)[:500])

#     # Step 4: generate report
#     report_output = await reporter_agent.run(extract_output)
#     print("Report output:\n", json.dumps(report_output, indent=2))

#     await gemini_llm.close()
#     return report_output


# import asyncio
# import json
# from config import GEMINI_MODEL, GEMINI_API_KEY
# from autogen_ext.models.openai._model_info import ModelInfo
# from autogen_ext.models.openai import OpenAIChatCompletionClient
# from autogen_core.models import UserMessage
# from agents.url_fetcher_agent import URLFetcherAgent
# from agents.scraper_agent import ScraperAgent
# from agents.extractor_agent import ExtractorAgent
# from agents.report_generator_agent import ReportGeneratorAgent
# import logging

# from autogen_core.models._model_client import ModelClientHandler


# # 🧠 Custom handler to print LLM interactions (like CrewAI)
# class PrintHandler(ModelClientHandler):
#     async def on_llm_call_start(self, input_text, **kwargs):
#         print(f"\n🧠 [LLM CALL START]\n{input_text[:800]}...\n")

#     async def on_llm_call_end(self, response_text, **kwargs):
#         print(f"\n💬 [LLM RESPONSE]\n{response_text[:800]}...\n")

# # ====================================================
# # 🌟 1. Enable full debug + formatted logging
# # ====================================================
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
# )
# logging.getLogger("autogen_core").setLevel(logging.DEBUG)
# logging.getLogger("autogen_agent").setLevel(logging.DEBUG)
# logging.getLogger("autogen_ext").setLevel(logging.DEBUG)
# logging.getLogger("httpx").setLevel(logging.WARNING)
# logging.getLogger("aiohttp").setLevel(logging.WARNING)

# print("\n🚀 [INIT] Autogen Researcher System starting up...\n")


# # Create a ModelInfo object for Gemini
# gemini_model_info = ModelInfo(
#     model="gemini-1.5",
#     max_tokens=4096,
#     temperature=0.5,
#     vision=False,
#     function_calling=True,
#     json_output=True,
#     family="gemini",
#     structured_output=True
# )
# # -----------------------------
# # Initialize LLM
# # -----------------------------
# gemini_llm = OpenAIChatCompletionClient(
#     model=GEMINI_MODEL,
#     api_key=GEMINI_API_KEY,
#     model_info=gemini_model_info, 
#     handlers=[PrintHandler()]
# )

# # -----------------------------
# # Initialize agents
# # -----------------------------
# url_agent = URLFetcherAgent("url_fetcher", model_client=gemini_llm)
# scraper_agent = ScraperAgent("scraper", model_client=gemini_llm)
# extractor_agent = ExtractorAgent("extractor", model_client=gemini_llm)
# reporter_agent = ReportGeneratorAgent("reporter", model_client=gemini_llm)

# # -----------------------------
# # Main flow function
# # -----------------------------
# async def main_flow_function(company, product, intent, subsections_spec):
#     # Step 1: Search URLs
#     search_output = await url_agent.run(company, product, intent, subsections_spec)
#     print("Search output:\n", json.dumps(search_output, indent=2))

#     if not search_output.get("urls"):
#         print("No URLs found. Exiting.")
#         await gemini_llm.close()
#         return {"error": "No URLs found"}

#     # Step 2: Scrape first URL
#     first_url = search_output["urls"][0]["url"]
#     scrape_output = await scraper_agent.run(first_url)
#     print("Scrape output:\n", json.dumps(scrape_output, indent=2)[:500])

#     # Step 3: Extract structured JSON
#     extract_output = await extractor_agent.run(scrape_output["content"], intent, subsections_spec)
#     print("Extract output:\n", json.dumps(extract_output, indent=2)[:500])

#     # Step 4: Generate report
#     report_output = await reporter_agent.run(extract_output)
#     print("Report output:\n", json.dumps(report_output, indent=2))

#     # Close LLM
#     await gemini_llm.close()
#     return report_output

# # -----------------------------
# # Test run
# # -----------------------------
# if __name__ == "__main__":
#     example_company = "ExampleCorp"
#     example_product = "ExProduct"
#     example_intent = "technical summary"
#     example_subsections_spec = {
#         "capabilities_limits": {
#             "group": "capabilities_limits",
#             "relevant": True,
#             "topic": "Product Capabilities & Limitations",
#             "capabilities": [],
#             "limits": [],
#             "notes": ""
#         },
#         "provenance": {
#             "group": "provenance",
#             "relevant": True,
#             "topic": "Source Provenance",
#             "source": {
#                 "source_id": "",
#                 "title": "",
#                 "url": "",
#                 "publisher": "",
#                 "published_date": "",
#                 "accessed_date": "",
#                 "doc_type": ""
#             },
#             "untime_summary": {
#                 "detected_language": "",
#                 "word_count": 0
#             },
#             "note": ""
#         }
#     }

#     asyncio.run(main_flow_function(
#         example_company,
#         example_product,
#         example_intent,
#         example_subsections_spec
#     ))



import os
import json
import asyncio
from dotenv import load_dotenv
import google.generativeai as genai
from autogen_ext.models.openai._model_info import ModelInfo
from agents.url_fetcher_agent import URLFetcherAgent
from agents.scraper_agent import ScraperAgent
from agents.extractor_agent import ExtractorAgent
from agents.report_generator_agent import ReportGeneratorAgent

# -----------------------------
# Load environment variables
# -----------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# -----------------------------
# Custom Gemini client
# -----------------------------
class GeminiChatClient:
    def __init__(self, model: str, api_key: str, model_info=None):
        self.model = model
        self.api_key = api_key
        self.model_info = model_info
        genai.configure(api_key=self.api_key)

    async def create(self, messages):
        """Emulates OpenAIChatCompletionClient.create() used by your agents."""
        prompt = "\n".join(
            [m.get("content", "") if isinstance(m, dict) else str(m) for m in messages]
        )
        model = genai.GenerativeModel(self.model)
        loop = asyncio.get_event_loop()
        response = await loop.run_in_executor(None, lambda: model.generate_content(prompt))
        return {
            "choices": [
                {"message": {"content": response.text or ""}}
            ]
        }

    async def close(self):
        pass
print(genai.list_models()) 
# -----------------------------
# Gemini model configuration
# -----------------------------
gemini_model_info = ModelInfo(
    model="gemini-1.5-flash",
    family="gemini",
    max_tokens=4096,
    temperature=0.5,
    vision=False,
    function_calling=True,
    json_output=True,
    structured_output=True
)

# -----------------------------
# Initialize Gemini LLM client
# -----------------------------
gemini_llm = GeminiChatClient(
    model="gemini-1.5",
    api_key=GEMINI_API_KEY,
    model_info=gemini_model_info
)

# -----------------------------
# Initialize agents
# -----------------------------
url_agent = URLFetcherAgent("url_fetcher", model_client=gemini_llm)
scraper_agent = ScraperAgent("scraper", model_client=gemini_llm)
extractor_agent = ExtractorAgent("extractor", model_client=gemini_llm)
reporter_agent = ReportGeneratorAgent("reporter", model_client=gemini_llm)

# -----------------------------
# Main flow function
# -----------------------------
async def main_flow_function(company: str, product: str, intent: str, subsections_spec: dict):
    try:
        search_output = await url_agent.run(company, product, intent, subsections_spec)
        print("🔍 Search output:\n", json.dumps(search_output, indent=2))

        if not search_output.get("urls"):
            print("⚠️ No URLs found. Exiting.")
            return {"error": "No URLs found"}

        first_url = search_output["urls"][0]["url"]
        scrape_output = await scraper_agent.run(first_url)
        print("🧹 Scrape output:\n", json.dumps(scrape_output, indent=2)[:500])

        extract_output = await extractor_agent.run(scrape_output["content"], intent, subsections_spec)
        print("📦 Extract output:\n", json.dumps(extract_output, indent=2)[:500])

        report_output = await reporter_agent.run(extract_output)
        print("📝 Report output:\n", json.dumps(report_output, indent=2))

        return report_output

    except Exception as e:
        print(f"❌ Error in main flow: {str(e)}")
        return {"error": str(e)}
    finally:
        await gemini_llm.close()

# -----------------------------
# Local test run
# -----------------------------
if __name__ == "__main__":
    example_company = "ExampleCorp"
    example_product = "ExProduct"
    example_intent = "technical summary"
    example_subsections_spec = {
        "capabilities_limits": {
            "group": "capabilities_limits",
            "relevant": True,
            "topic": "Product Capabilities & Limitations",
            "capabilities": [],
            "limits": [],
            "notes": ""
        },
        "provenance": {
            "group": "provenance",
            "relevant": True,
            "topic": "Source Provenance",
            "source": {
                "source_id": "",
                "title": "",
                "url": "",
                "publisher": "",
                "published_date": "",
                "accessed_date": "",
                "doc_type": ""
            },
            "untime_summary": {
                "detected_language": "",
                "word_count": 0
            },
            "note": ""
        }
    }

    asyncio.run(main_flow_function(
        example_company,
        example_product,
        example_intent,
        example_subsections_spec
    ))

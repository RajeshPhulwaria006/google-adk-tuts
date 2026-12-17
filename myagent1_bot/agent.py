from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm


root_agent = LlmAgent(
    name="groq_assistant",
    model=LiteLlm(
        model="groq/openai/gpt-oss-120b"
    ),
    description="An AI assistant powered by OpenAI made by Rajesh Phulwaria.",
    instruction="""
    You are a helpful AI assistant.
    Explain technical concepts clearly.
    Use tools when they are available and useful.
    Do not invent facts when uncertain.
    """,
)

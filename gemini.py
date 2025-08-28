import os
from dotenv import load_dotenv
from agents import Agent, OpenAIChatCompletionsModel, RunConfig, Runner
from openai import AsyncOpenAI

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("API KEY IS NOT FIND")

external_client = AsyncOpenAI(
    api_key= api_key,
  base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
) 

modal = OpenAIChatCompletionsModel(
    model= "gemini-2.5-flash",
    openai_client= external_client
) 

config = RunConfig(
    model = modal,
    model_provider= external_client,
    tracing_disabled= True
)

agent = Agent(
    name= "Assistant",
    instructions="you are a helpful assistant"
)

result = Runner.run_sync(agent, "can you tell me today's weather? i'm in pakistan in karachi,", run_config=config)
print(result.final_output)
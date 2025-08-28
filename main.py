import os
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("KEY IS NOT FIND")


model = OpenAIChatCompletionsModel(
    model = "gpt-5",
    openai_client = api_key
)

agents = Agent (
    name = "Assistant",
    instructiona = "You are a helpfull assistant"
)

result = Runner.run_sync(agents, "who is the founder of Pakistan")
print(result.final_output)
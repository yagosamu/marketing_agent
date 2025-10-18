from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.tavily import TavilyTools
from agno.os import AgentOS

from transcription_reader import get_creator_transcriptions, list_available_creators
from dotenv import load_dotenv
load_dotenv()

# Create the copywriter agent
model = OpenAIChat(id="gpt-4o-mini")

copywriter = Agent(
    name="Content Creator Expert",
    model=model,
    tools=[
        TavilyTools(),
        list_available_creators,
        get_creator_transcriptions
    ],
    instructions=open("prompts/copywriter.md").read(),
    debug_mode=True,
)

# Initialize AgentOS with the agent
agent_os = AgentOS(
    agents=[copywriter],
)

# Get the FastAPI app
app = agent_os.get_app()

if __name__ == "__main__":
    # Run the AgentOS server
    agent_os.serve(app=agent_os.get_app(), host="localhost", port=7777)
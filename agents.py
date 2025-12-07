from crewai import Agent, LLM
import os
from dotenv import load_dotenv
load_dotenv()
# from langchain_google_genai import ChatGoogleGenerativeAI
from tools import tool

## call the llm model
llm = LLM(model="gemini/gemini-2.5-flash",
                             verbose=True,
                             temperature=0.5,
                             google_api_key =os.getenv("GOOGLE_API_KEY")
                             )
print("LLM TYPE =", type(llm))
print("LLM INSTANCE =", llm)
## creating a senior researcher agent with memory and verbose mode
researcher=Agent(
    role="Senior Researcher",
    goal="Uncover ground breaking technologies in {topic}",
    verbose =True,
    memory=True,
    backstory=(
        "Driven by curosity, you're at the forefront of"
        "innovation, eager to explore and share knowledge that could change"
        "the world."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=True
)

## creating a writer agent with custom tools responsible in writing new block
news_writer= Agent(
    role='writer',
    goal='Narrate compelling tech stories about {topic}',
    verbose=True,
    memory=True,
    backstory=(
        "with a flair for simplyfying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=False
)
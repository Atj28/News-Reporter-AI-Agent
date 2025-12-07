from crewai import Crew, Process
from agents import researcher, news_writer
from tasks import research_task,write_task

crew=Crew(
    agents = [researcher,news_writer],
    tasks=[research_task,write_task],
    process=Process.sequential
)

## starting the task excetion procees with ebhanced feedback

result = crew.kickoff(inputs={'topic':'AI in renewable energy'})
print(result)
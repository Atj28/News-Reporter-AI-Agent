from crewai import Task

from tools import tool
from agents import researcher, news_writer

# Research task
research_task=Task(
    description=(
        "Identify the next big trend in {topic}."
        "Focus on Identifying pros and cons and overall narrative"
        "Your final report should clearly articulate the key points"
        "its market opportunities, and potential risks"
    ),
    expected_output='A comprehnsive 3 paragrapgh long report on the latest AI trends',
    tools=[tool],
    agent=researcher
)

# Writing_task
write_task =Task(
    description=(
        "compare an insightfull article on {topic}."
        "Focus on the latest trends and how its impacting the industry"
        "this article should be easy to understand, engaging and positive."
    ),
    expected_output='A 4 paragraph article on {topic} advancement formatted as markdown.',
    tools=[tool],
    agent=news_writer,
    async_execution=False,
    output_file='new-blog-post-AI.md'
)



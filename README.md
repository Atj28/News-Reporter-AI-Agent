# News Reporter AI Agent

An AI-powered news reporting system built with CrewAI that automatically researches and writes compelling articles on technology topics. The system uses a multi-agent approach with a Senior Researcher and a Writer agent to produce well-researched, engaging content.

## Features

- **Multi-Agent Architecture**: Utilizes specialized AI agents for research and writing
- **Google Gemini Integration**: Powered by Google's Gemini 2.5 Flash model
- **Web Search Capabilities**: Uses SerperDevTool for real-time web research
- **Automated Content Generation**: Produces markdown-formatted articles on any tech topic
- **Memory-Enabled Agents**: Agents maintain context throughout the research and writing process

## Project Structure

```
news_reporter_AI_agent/
├── agents.py          # Defines the AI agents (Researcher and Writer)
├── tasks.py           # Defines the tasks for each agent
├── tools.py           # Configures the SerperDevTool for web search
├── crew.py            # Main execution file that orchestrates the crew
├── requirement.txt    # Python dependencies
└── new-blog-post-AI.md # Example output file
```

## Agents

### Senior Researcher
- **Role**: Senior Researcher
- **Goal**: Uncover groundbreaking technologies in the given topic
- **Capabilities**: 
  - Web research using SerperDevTool
  - Identifies pros and cons
  - Analyzes market opportunities and risks
  - Can delegate tasks if needed

### Writer
- **Role**: Writer
- **Goal**: Narrate compelling tech stories about the topic
- **Capabilities**:
  - Transforms research into engaging narratives
  - Simplifies complex topics
  - Creates accessible, educational content
  - Outputs markdown-formatted articles

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Create a virtual environment** (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirement.txt
```

4. **Set up environment variables**:
   Create a `.env` file in the project root with the following:
```env
GOOGLE_API_KEY=your_google_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

## API Keys Required

- **Google API Key**: Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **Serper API Key**: Get your API key from [Serper.dev](https://serper.dev)

## Usage

1. **Run the main script**:
```bash
python crew.py
```

2. **Customize the topic**:
   Edit `crew.py` to change the topic:
```python
result = crew.kickoff(inputs={'topic':'Your Topic Here'})
```

## Example Output

The system generates a markdown file (`new-blog-post-AI.md`) containing a well-researched article. Example topics include:
- AI in renewable energy
- Machine learning trends
- Blockchain technology
- Quantum computing
- Any technology-related topic

## Workflow

1. **Research Phase**: The Senior Researcher agent searches the web for the latest trends, pros/cons, and market opportunities related to the topic
2. **Writing Phase**: The Writer agent takes the research findings and creates an engaging, accessible article
3. **Output**: The final article is saved as a markdown file

## Dependencies

- `crewai[google-genai]` - CrewAI framework with Google Gemini support
- `crewai_tools` - Tools for CrewAI agents
- `langchain-google-genai` - LangChain integration for Google Gemini
- `google-generativeai` - Google Generative AI SDK
- `python-dotenv` - Environment variable management

## Configuration

### LLM Settings
The system uses Google Gemini 2.5 Flash with the following configuration:
- **Temperature**: 0.5 (balanced creativity and accuracy)
- **Verbose**: True (detailed logging)

### Agent Settings
- **Memory**: Enabled for both agents
- **Verbose**: Enabled for detailed execution logs
- **Delegation**: Enabled for Researcher, disabled for Writer

## Customization

### Modify Agent Behavior
Edit `agents.py` to customize:
- Agent roles and goals
- Backstories
- Tool assignments
- Delegation settings

### Modify Tasks
Edit `tasks.py` to customize:
- Task descriptions
- Expected outputs
- Output file names
- Execution settings

### Change LLM Model
Edit `agents.py` to use a different model:
```python
llm = LLM(model="your-model-name", ...)
```

## Notes

- The system requires internet connectivity for web research
- API keys must be valid and have sufficient quota
- Output quality depends on the topic and available information online
- The system uses sequential processing (one task after another)

## License

This project is for educational and demonstration purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.


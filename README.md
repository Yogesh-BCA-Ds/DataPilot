# DataPilot

**An AI-powered data analysis agent.**

DataPilot is an ongoing project aimed at building an intelligent data analysis agent that can understand datasets, execute analytical operations, and generate meaningful insights using AI and Python-based tools.

## Current Development Status

**Version:** 0.0.1
**Phase:** Project Foundation

Currently implemented:

- Flask application setup
- Python virtual environment
- Environment variable loading
- Basic homepage
- Initial project structure

## Technology Stack

- Python
- Flask
- python-dotenv
- Git and GitHub

## Project Structure

```text
DataPilot/
├── app/
│   ├── main.py
│   ├── agent/
│   ├── tools/
│   ├── data/
│   └── utils/
├── templates/
├── static/
├── tests/
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository.

2. Navigate to the project directory.

3. Create a virtual environment:

   `python -m venv venv`

4. Activate it on Windows:

   `.\venv\Scripts\Activate.ps1`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Run the application:

   `python -m app.main`

7. Open `http://127.0.0.1:5000` in your browser.

## Roadmap

- [x] Project foundation
- [ ] Agent architecture
- [ ] Dataset upload and processing
- [ ] Data analysis tools
- [ ] LLM integration
- [ ] Workflow execution
- [ ] Results and visualizations

## Project Status

DataPilot is currently under active development. Its capabilities will expand incrementally as new components are implemented.

# OpenRouter Q&A Application

## Project Overview

The OpenRouter Q&A Application is a Python-based application that allows users to ask questions and receive AI-generated answers using the OpenRouter API.

It uses the OpenAI Python SDK to communicate with OpenRouter and access AI models.

## Features

- Ask questions and receive AI-generated answers.
- Continuous question-and-answer interaction.
- Simple and clear AI responses.
- Secure API key management using environment variables.
- Input validation for empty questions.
- Error handling for API failures.
- Exit the application by typing `exit`.

## Technologies Used

- Python
- OpenRouter API
- OpenAI Python SDK
- python-dotenv

## Project Structure

```text
openrouter-qa-app/
│
├── .venv/
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd openrouter-qa-app
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## API Configuration

### 1. Get an OpenRouter API key

Visit:

https://openrouter.ai/settings/keys

Create an API key.

### 2. Create a `.env` file

Add your API key:

```env
OPENROUTER_API_KEY=your_api_key_here
```

**Important:** Never upload your `.env` file or expose your API key on GitHub.

## Run the Application

Execute the following command:

```bash
python main.py
```

## Application Usage

Example:

```text
===== OPENROUTER Q&A APP =====
Type 'exit' to quit.

You: What is Python?

AI: Python is a high-level programming language
used for software development, automation and AI.

You: What is an API?

AI: API stands for Application Programming Interface.
It allows different applications to communicate.

You: exit

Thank you for using Q&A app!
```

## How It Works

1. The application loads the API key from the `.env` file.
2. The OpenAI SDK creates a client connected to OpenRouter.
3. The user enters a question.
4. The application sends the question to the selected AI model.
5. The AI generates an answer.
6. Python extracts and displays the response.
7. The application continues until the user enters `exit`.

## Python Concepts Practiced

- Importing modules
- Environment variables
- Functions and parameters
- API integration
- Lists and dictionaries
- While loops
- Conditional statements
- Exception handling
- Return statements
- User input validation

## Future Improvements

- Conversation history and memory.
- Save questions and answers in JSON.
- Streaming AI responses.
- Support for selecting different AI models.
- Web-based user interface using FastAPI or Streamlit.

## Author

Developed as a Python and Large Language Model (LLM) learning project.
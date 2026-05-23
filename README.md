# Freddy CLI Agent

Freddy CLI Agent is an AI-powered command-line assistant built using LangChain and Mistral AI.

It is designed to perform intelligent multi-step tasks such as:

* Internet search
* File management
* Python code execution
* Workspace automation
* Conversational memory
* Autonomous tool calling

The assistant works completely inside the terminal and behaves like a lightweight local AI automation agent.

---

# Features

## AI Agent Capabilities

* Conversational AI assistant
* Context-aware memory
* Autonomous tool selection
* Multi-step reasoning workflows
* Personalized assistant behavior

---

## Workspace Management

The assistant can safely manage files inside a dedicated workspace folder.

Supported operations:

* Read files
* Write files
* Delete files
* List files
* Execute Python files

All operations are restricted to:

```text
agent_workspace/
```

for safer execution.

---

# Integrated Tools

## Internet Search Tool

Uses Tavily Search API for retrieving real-time information from the internet.

---

## Python REPL Tool

Allows the AI agent to dynamically execute Python code for:

* calculations
* debugging
* quick automation
* data analysis

---

## File Management Tools

Custom-built tools for:

* reading files
* writing files
* deleting files
* listing workspace files

---

## Python File Execution

The agent can:

1. Create Python scripts
2. Save them
3. Execute them automatically
4. Return execution results

---

## YouTube Search Tool

Generates YouTube search links for user queries.

---

# Memory System

Freddy CLI Agent uses:

```python
ConversationBufferWindowMemory
```

Features:

* remembers recent conversations
* maintains conversational context
* supports follow-up questions
* configurable memory window

Current configuration:

```python
k=5
```

which stores the last 5 conversational interactions.

---

# Logging System

The project includes structured logging using Python's built-in logging module.

Logged events include:

* user inputs
* AI responses
* file operations
* Python execution
* warnings
* errors
* assistant lifecycle events

Log file:

```text
agent.log
```

---

# Project Structure

```text
freddy-cli-agent/
│
├── ai_agent.py
├── requirements.txt
├── .gitignore
├── README.md
├── agent.log
└── agent_workspace/
```

---

# Tech Stack

* Python
* LangChain
* Mistral AI
* Tavily Search API
* LangChain Agents
* Python Logging

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/freddy-cli-agent.git
```

---

## 2. Move Into Project Folder

```bash
cd freddy-cli-agent
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## 4. Install Requirements

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a:

```text
.env
```

file and add:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

# How To Run

```bash
python ai_agent.py
```

---

# Example Usage

## Example 1 — Internet Search

```text
User: What is LangChain?
```

The agent automatically uses the internet search tool.

---

## Example 2 — File Creation

```text
User: Create hello.txt and write Freddy in it
```

The assistant creates the file inside:

```text
agent_workspace/
```

---

## Example 3 — Execute Python Script

```text
User: Create h.py and print Hello World and execute it
```

The assistant:

1. Creates the Python file
2. Executes the script
3. Returns execution output

---

# Security Design

The project intentionally avoids unrestricted shell execution.

Instead:

* file operations are sandboxed
* Python execution is controlled
* workspace access is limited
* path traversal checks are implemented

Example:

```python
if ".." in file_name:
    return "Invalid file path."
```

---

# Future Improvements

Potential future enhancements:

* FastAPI integration
* Persistent database memory
* Vector database support
* Voice integration
* Multi-agent workflows
* Planning agents
* GUI interface
* Docker deployment

---

# Why This Project

Freddy CLI Agent was built to explore:

* AI agents
* autonomous workflows
* tool orchestration
* conversational memory
* AI-powered automation
* GenAI engineering concepts

---

# Author

Robin

Interested in:

* AI
* Machine Learning
* Data Science
* Generative AI
* AI Agents
* Automation

---

# License

This project is intended for educational and personal learning purposes.

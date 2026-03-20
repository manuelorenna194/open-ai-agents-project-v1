OpenAI-powered Interactive Agent with Tooling

Overview
- This project demonstrates a minimal chat-based agent that uses OpenAI's API to interact with a custom Agent class. The agent can call built-in tools to perform simple filesystem operations (list files, read files, and edit files) in response to user queries. The pattern is designed to be easily extendable with additional tools and capabilities.

What you will find
- main.py: Orchestrates environment loading, initializes the OpenAI client and the Agent, and runs an interactive loop to chat with the agent.
- agent.py: Defines the Agent class, a set of available tools, and the logic to process model responses, call tools, and incorporate tool outputs back into the conversation.

Key concepts
- Tools: Small actions the agent can request the runtime (your Python process) to perform on your filesystem or in-memory state.
- Message history: The agent maintains a conversation history and sends it to the model along with the list of available tools.
- Function calling flow: The model can indicate it wants to call a tool; the agent executes the tool and feeds the results back to the model.

Prerequisites
- Python 3.8+ (tested with Python 3.x in this project)
- OpenAI Python client (openai)
- python-dotenv (for loading environment variables from a .env file)

Installation
- Ensure you have Python installed and create a virtual environment if desired.
- Install dependencies (example):
  - pip install openai python-dotenv
- Create a .env file (or set environment variables) with your OpenAI API key. Example:
  - OPENAI_API_KEY=your_key_here
  - You can also store parameters in a .env file and let dotenv load them.

Usage
- Run: python main.py
- The program enters an interactive prompt. Type your message to the assistant.
- To exit, type: exit

How it works (high level)
1. main.py loads environment variables and creates an OpenAI client and an Agent instance.
2. The user provides input, which is appended to the agent's conversation history.
3. The agent asks the model for a response, providing a list of available tools.
4. If the model decides to call a tool, the agent executes the corresponding function (list_files_in_dir, read_file, or edit_file) and passes the output back to the model.
5. The loop continues until the user exits.

Available tools (as defined in agent.py)
- list_files_in_dir
  - Description: Lists the files in a specified directory (defaults to the current directory).
  - Parameters:
    - directory (string, optional)
- read_file
  - Description: Reads the contents of a file at a given path.
  - Parameters:
    - path (string, required)
- edit_file
  - Description: Edits a file by replacing prev_text with new_text. Creates the file if it does not exist.
  - Parameters:
    - path (string, required)
    - prev_text (string, optional)
    - new_text (string, required)

Project structure
- main.py: Entry point and chat loop.
- agent.py: Agent class with tool definitions and response processing.

Extending the agent
- To add new tools, extend the setups_tools method in agent.py with a new tool dictionary that defines the tool type, name, description, and parameters.
- Implement the corresponding method in the Agent class and wire it to the tool invocation in process_response.

Notes
- The exact OpenAI model name in main.py (gpt-5-nano) and response handling may differ depending on your environment and OpenAI API capabilities. Replace with a valid model if needed.
- This is a minimal, illustrative example intended for experimentation and learning. In a production setup, you would add error handling, input validation, logging, and tests.

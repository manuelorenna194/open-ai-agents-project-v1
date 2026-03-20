"""Main chat loop integrating an OpenAI client with a custom Agent.
This script loads environment variables, initializes the OpenAI client and an Agent instance,
and then enters an interactive loop where user input is sent to the agent. The agent can
call tools via the provided response processing logic.
"""

from openai import OpenAI 
from dotenv import load_dotenv
import os 
import json
from agent import Agent 

# Load environment variables from .env file into the process
load_dotenv()

# Initialize the OpenAI client and the agent
client = OpenAI()
agent = Agent()

while True:
    user_input = input("You:  ").strip()

    # Validate and ignore empty input
    # If input is empty, skip to the next iteration
    if not user_input:
        continue
    
    # Exit command to gracefully terminate the loop
    if user_input.lower() in ("exit"):
        print('Assistant: Bye!')
        break 
 
    # Add the messages to the agent's conversation history
    agent.messages.append({"role": "user", "content": user_input})
     
    # Process the response, potentially invoking tools in a loop
    while True:
        response = client.responses.create(
            model="gpt-5-nano",
            input=agent.messages,
            tools=agent.tools  
        )

        called_tool = agent.process_response(response)
         
        if not called_tool:
            break
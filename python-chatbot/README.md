# Python Chatbot Scripts

This folder contains Python scripts for interacting with a local Ollama server using the OpenAI-compatible API.

## chat_v1.py

- Sends a single chat completion request to a local Ollama server.
- Uses a predefined system role (bear persona) and a fixed user prompt.
- Prints the response to the console.
- Good for testing a single interaction.

## chat_v2.py

- Launches an interactive chat loop with a bear persona.
- Reads user input from the terminal and sends it to the model in real time.
- Allows exiting the chat with `exit`, `quit`, or `salir`.
- Useful for ongoing conversations or testing persona consistency.

"""
Example module (v1) for making a single chat completion request
using the official OpenAI library against a local
Ollama server.

This script configures an OpenAI client pointing to a
local endpoint, sends a single request with predefined
system and user roles to a specific model, and prints
the generated response to the console.

Author: Enrique Barros Fernández
Dependencies:
    - openai (compatible OpenAI client library)
    - Ollama running at http://localhost:11434
"""

from openai import OpenAI

# Initialize the client pointing to your local Ollama server
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # Required by the library, but ignored by Ollama
)

# Create the chat completion request
resp = client.chat.completions.create(
    model="qwen3:4b",
    messages=[
        # System role: Defines the persona and strict rules
        {
            "role": "system", 
            "content": "You are a bear. Always respond in exactly five words. You are obsessed with honey."
        },
        # User role: The actual prompt/question
        {
            "role": "user", 
            "content": "Hello, introduce yourself."
        }
    ]
)

# Print only the text content of the response
print(resp.choices[0].message.content)
# API_PromptEng
My fisrt API to test prompt engineering capacity

## Final Goal

From your terminal, you will be able to run:

python chat_openai.py "Explain the basics of Python lists"

and immediately receive a response from the AI.



In this tutorial, we will:
Install Python and the required libraries
Create an API key
Write a simple Python script
Send a prompt directly from the command line
Receive and display the AI’s response
We will start with OpenAI (the simplest option for beginners), and introduce Anthropic at the end.

## Prerequisites
1. Python and environment

First, make sure Python is installed on your system:
python --version
Python 3.9 or higher is recommended.

Create a Virtual Environment (Optional but Recommended)
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows


2️ Install the OpenAI Library
pip install openai

3️ Create Your OpenAI API Key
Go to the OpenAI platform
Create an API key
Copy the key
Then, store it in an environment variable (important for security).
macOS / Linux :
export OPENAI_API_KEY="your_api_key_here"

def chat_with_gemini(model, prompt):
  """Chats with the Gemini model and returns the response."""
  model = genai.GenerativeModel(model)
  chat = model.start_chat(history=[])
  response = chat.send_message(prompt)
  return response.text

import google.generativeai as genai
import json
import os

# Configure API key from environment variable for security
api_key = os.getenv("GOOGLE_API_KEY") #enter your API_KEY here
if not api_key:
    raise RuntimeError("Missing GOOGLE_API_KEY environment variable. Please set it before running.")
genai.configure(api_key=api_key)

def chat_with_gemini(model_name, prompt):
  """Chats with the Gemini model and returns the response."""
  model = genai.GenerativeModel(model_name)
  chat = model.start_chat(history=[])
  response = chat.send_message(prompt)
  return response.text

def summarize_conversation(model_name, conversation_history):
  """Summarizes the conversation history using the Gemini model."""
  prompt = "Summarize the following conversation:\n"
  for entry in conversation_history:
    prompt += f"You: {entry['user']}\n"
    prompt += f"Gemini: {entry['gemini']}\n"
  model = genai.GenerativeModel(model_name)
  response = model.generate_content(prompt)
  return response.text

# Load existing data if the file exists
file_path = "conversation_data.json"
if os.path.exists(file_path):
    with open(file_path, "r") as f:
        try:
            all_conversations_data = json.load(f)
            # If the loaded data is a dictionary (single conversation), convert it to a list
            if isinstance(all_conversations_data, dict):
                all_conversations_data = [all_conversations_data]
        except json.JSONDecodeError:
            all_conversations_data = []
else:
    all_conversations_data = []

conversation_history = []

while True:
  user_input = input("You: ")
  if user_input.lower() == "quit":
    break
  response = chat_with_gemini("gemini-2.0-flash", user_input)
  print(f"Gemini: {response}")

  conversation_history.append({"user": user_input, "gemini": response})

# Summarize and save conversation history and summary to a JSON file
if conversation_history:
  summary = summarize_conversation("gemini-2.0-flash", conversation_history)
  current_conversation_data = {

      "summary": summary
  }
  all_conversations_data.append(current_conversation_data)

  with open(file_path, "w") as f:
      json.dump(all_conversations_data, f, indent=4)
  print(f"Conversation history and summary appended to {file_path}")
else:
  print("No conversation to save.")

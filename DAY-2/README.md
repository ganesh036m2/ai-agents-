# Task 2 – Prompts, Memory and Python for AI Agents

## Overview

This task focuses on building a conversational chatbot using Python and an LLM API. It introduces prompt engineering, conversation memory, structured data, functions, decorators, and error handling.

The project uses **Sweet Crumbs Home Bakery** as a case study to develop a chatbot that answers customer questions, remembers conversation details, provides menu prices, and handles errors politely.

## Objectives

- Understand messages and roles: `system`, `user`, and `assistant`.
- Create effective system prompts using Role, Facts, Rules, and Format.
- Use few-shot prompting to improve response consistency.
- Request structured JSON responses from an LLM.
- Implement conversation memory using message history.
- Understand Python dictionaries and JSON.
- Create functions with type hints and docstrings.
- Use decorators to log function calls.
- Handle API errors using `try` and `except`.

## Technologies Used

- Python
- OpenAI-compatible API
- Google Colab
- JSON
- `functools`
- LLM model: `openai/gpt-oss-20b`

## Case Study: Sweet Crumbs Home Bakery

The chatbot is designed to assist customers of Sweet Crumbs Home Bakery.

### Menu

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### Bakery Information

- Orders require 24 hours' notice.
- All cakes have eggless versions.
- The chatbot must not promise delivery times.
- If information is unavailable, it should say: "I'll check with the owner."

## Key Concepts Implemented

### 1. Prompt Engineering

The system prompt is structured into four parts:

- **Role:** Defines the chatbot's identity.
- **Facts:** Provides menu details and bakery information.
- **Rules:** Defines what the chatbot must and must not do.
- **Format:** Controls response length, tone, and language.

### 2. Few-Shot Prompting

Few-shot prompting provides example inputs and outputs in the messages list to guide the model's responses.

Example categories:

- `order`
- `question`
- `complaint`

### 3. JSON Output

The chatbot can extract customer order details into JSON format, including:

- Customer name
- Item
- Quantity
- Date
- Eggless preference

The `json.loads()` function converts a JSON string into a Python dictionary.

### 4. Conversation Memory

Conversation history is maintained using a Python list of messages.

The chatbot uses previous user and assistant messages to remember details during the conversation. Recent messages are selected using a history limit.

### 5. Python Functions and Decorators

A `get_price()` function calculates the total price of a menu item based on its quantity.

A decorator named `log_call` logs the function call and its result.

### 6. Error Handling

The chatbot handles API errors such as:

- `RateLimitError`
- `APIConnectionError`

Instead of crashing, it returns a polite message asking the customer to try again.

## Expected Output

Example:

```text
Total for 6 cupcakes: 480

You: Hi, my name is Ravi.
Bot: Hello Ravi! Welcome to Sweet Crumbs.

You: I want 2 chocolate cakes.
Bot: Sure! Two chocolate cakes cost ₹1300.

You: What did I order?
Bot: You ordered 2 chocolate cakes.

You: exit
Bot: Thank you for visiting Sweet Crumbs!
```

## How to Run

1. Open the notebook in Google Colab.
2. Run the Day 1 setup cell to install the required packages and configure the API client.
3. Add your API key securely using the supported Colab secret setup.
4. Run the Day 2 implementation cells.
5. Test the chatbot with different customer messages.
6. Type `bye`, `exit`, or `quit` to end the conversation.

## Learning Outcome

By completing this task, I learned how to structure prompts, maintain conversation history, work with JSON data, create Python functions and decorators, and handle API errors while developing a basic conversational chatbot.

## Conclusion

Task 2 extends a simple LLM API call into a more practical chatbot. The implementation combines prompt engineering, memory, Python data structures, reusable functions, and error handling to create a bakery assistant that responds consistently and politely.

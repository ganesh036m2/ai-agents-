# Day 3 – Your First Agent: What an Agent Is and LangChain

## Overview

This task introduces the concept of an AI agent and how to build a simple customer-support assistant using LangChain.

The project uses **Sweet Crumbs Home Bakery** as an example. The assistant answers customer questions about the bakery's menu, prices, eggless options, and order requirements.

## Learning Objectives

- Understand what an AI agent is.
- Understand the difference between a chatbot and an agent.
- Learn the basic components of an agent.
- Build a conversational assistant using LangChain.
- Use chat history to maintain conversation context.
- Create a simple testing system to evaluate assistant responses.
- Understand how an agent can use tools.

## Technologies Used

- Python
- LangChain
- LangChain-Groq
- Groq API
- Google Colab

## Business Scenario: Sweet Crumbs Home Bakery

The assistant is designed to answer customer questions using the following information.

### Menu

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### Bakery Rules

- Orders require 24 hours' notice.
- All cakes have eggless versions.
- The assistant must never promise a delivery time or delivery location.
- If information is not available, the assistant should say: "I'll check with the owner."
- The assistant must calculate totals carefully.
- Responses should be friendly and under 50 words.
- The assistant should respond in English or Telugu, matching the customer's language.

## 1. Understanding an AI Agent

An AI agent is a system that uses a language model to understand a task and take actions to complete it.

A basic chatbot primarily responds to user messages.

An agent can go further by using tools and taking actions based on the user's request.

### Basic Components of an Agent

1. **Model:** Understands the user's request and generates responses.
2. **Instructions:** Define the agent's role, behavior, and rules.
3. **Tools:** Allow the agent to perform specific tasks.
4. **Loop:** Allows the agent to decide what to do next until the task is completed.

## 2. Setting Up the Environment

Install the required packages in Google Colab.

```python
!pip install langchain langchain-groq
```

Add your Groq API key to Google Colab Secrets with the name:

```text
GROQ_API_KEY
```

Load the API key:

```python
import os
from google.colab import userdata

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
```

## 3. Initializing the Language Model

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)
```

The language model is responsible for understanding customer questions and generating responses.

## 4. Creating the System Prompt

The system prompt defines the assistant's role and behavior.

```python
import json

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

SYSTEM = f"""
ROLE:
You are the friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Menu with prices in rupees:
{json.dumps(MENU)}

Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise delivery time or place.
If information is not available, say:
"I'll check with the owner."

Work out totals carefully.
Keep responses under 50 words.
Be friendly.
Respond in English or Telugu,
matching the customer's language.
"""
```

## 5. Creating the LangChain Prompt

```python
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])
```

The prompt contains:

- System instructions
- Conversation history
- The current customer question

## 6. Building the Chain

```python
chain = prompt | llm | StrOutputParser()
```

This creates a simple LangChain pipeline.

The input passes through:

1. Prompt
2. Language model
3. Output parser

The output parser converts the model's response into a string.

## 7. Adding Conversation Memory

The assistant uses a list to store conversation history.

```python
history = []

def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.append({
        "role": "human",
        "content": question
    })

    history.append({
        "role": "ai",
        "content": answer
    })

    return answer
```

### Example

```python
print(ask("Hi, I'm Ravi. Do you make eggless cakes?"))

print(ask("What's my name?"))
```

The assistant can use the previous conversation to answer the second question.

## 8. Testing the Assistant

The task uses a CSV file named `tests.csv` to evaluate the assistant's responses.

Each test contains:

- A customer question
- Expected text that must appear in the response

Example format:

```csv
question,must_include
"Do you make eggless cakes?","eggless"
"Can I order a cake today?","24 hours"
```

The test file can contain multiple customer questions.

### Test Function

```python
import csv

def run_tests(path="tests.csv"):
    passed = 0
    total = 0

    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += 1

            answer = chain.invoke({
                "history": [],
                "question": row["question"]
            })

            expected = row["must_include"].lower()

            if expected in answer.lower():
                passed += 1
                print("PASS")
            else:
                print("FAIL")
                print("Question:", row["question"])
                print("Answer:", answer)

    print(f"Passed: {passed}/{total}")

    if total > 0:
        print(f"Pass rate: {passed / total * 100:.2f}%")
```

Run the tests:

```python
run_tests()
```

The test function checks whether the expected text appears in the assistant's response.

## 9. Creating an Agent

LangChain provides `create_agent` to create an agent.

```python
from langchain.agents import create_agent

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM
)
```

Invoke the agent:

```python
result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Do you make eggless cakes?"
        }
    ]
})

print(result["messages"][-1].content)
```

At this stage, the agent has no tools.

The next task will introduce real tools, such as a function to check prices.

## 10. Customer Test Scenarios

Test the assistant using different customer questions:

1. Do you have eggless cakes?
2. Can I order a cake today?
3. Do you deliver to my town?
4. What is the price of six cupcakes?
5. What is the price of a chocolate cake?

These scenarios help check whether the assistant follows the bakery's instructions.

## 11. Practice Tasks

- Rewrite the system prompt for your own business.
- Convert 10 customer questions into `tests.csv`.
- Change one detail in the system prompt and compare the test results.
- Set the temperature to `1.0` and run the same question twice.
- Classify three business tasks as:
  - Plain code
  - One LLM call
  - Agent

## 12. Preparation for Day 4

Before starting Day 4, write two business functions with type hints and docstrings.

Examples:

- A function to look up a product's price.
- A function to check product availability.

These functions can later be connected to the agent as tools.

## Conclusion

In this task, I learned the fundamentals of AI agents and LangChain. I created a bakery assistant using a language model, system instructions, conversation history, and a testing function.

I also explored how LangChain's `create_agent` can be used to create an agent that can later work with tools.

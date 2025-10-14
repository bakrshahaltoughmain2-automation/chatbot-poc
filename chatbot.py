import os
from openai import OpenAI

# Create an OpenAI client using your environment key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_reply(user_question):
    """
    Sends a user's question to the ChatGPT API and returns the response.
    """
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_question}
        ]
    )
    
    # Extract and return the text part of the response
    reply = response.choices[0].message.content
    return reply


# Test it manually
if __name__ == "__main__":
    user_input = input("Ask ChatGPT something: ")
    answer = generate_reply(user_input)
    print("\n🤖 ChatGPT says:", answer)

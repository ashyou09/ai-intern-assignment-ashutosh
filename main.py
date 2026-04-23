import os
from groq import Groq
from dotenv import load_dotenv

# Grab the variables from our .env file
load_dotenv()

def main():
    # Fetching the API key we stored in .env
    api = os.getenv("GROQ_API_KEY")
    
    if not api:
        print("Wait, I couldn't find the API key. Make sure it's in the .env file!")
        return

    # Setting up the Groq client with our key
    client = Groq(api_key=api)

    # Just a nice header for the console
    print("--- Simple AI Assistant ---")
    
    # Ask the user for their question
    user_query = input("Hi👋, How can I help you?")

    if not user_query.strip():
        print("You didn't ask anything!")
        return

    try:
        # Sending the question to the API
        # Using openai/gpt-oss-120b
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": user_query}
            ]
        )

        # Print the answer we got back
        print("\nAI Response:")
        print(response.choices[0].message.content)

    except Exception as e:
        # Just in case something breaks (like a network issue)
        print(f"Oops, something went wrong: {e}")

if __name__ == "__main__":
    main()

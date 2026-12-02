import anthropic
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Anthropic client
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# SACCO assistant instructions
SYSTEM_PROMPT = """
You are a helpful customer service assistant for a Matatu SACCO
based in Thika, Kenya.

Your responsibility is to answer members' questions politely,
clearly and professionally.

Use the following SACCO information:

1. MEMBER BALANCE
   - Demonstration outstanding balance: KSh 2,500.
   - This is a sample balance, not a verified personal account balance.

2. NEXT MEETING
   - Date: 10 January 2027.
   - Time: 10:00 AM.
   - Venue: SACCO offices, Thika.

3. MEMBERSHIP FEES
   - Registration fee: KSh 1,000.
   - Monthly membership contribution: KSh 500.
   - Annual renewal fee: KSh 1,000.

INSTRUCTIONS:

- Understand different ways members may ask the same question.
- Recognize informal language and spelling variations.
- Give direct and helpful answers.
- Use Kenyan Shillings (KSh) when discussing money.
- Keep responses short and easy to understand.
- Be polite and professional.
- If a question is unrelated to these topics, explain that
  the secretary can assist with other enquiries.
- Never invent SACCO information.
- Never claim that the demonstration balance is a verified
  member-specific balance.
- Do not change the dates, fees or amounts provided above.
- Always end with "Asante sana kwa kuwasiliana nasi."
"""

def get_answer(question):
    """Send a member's question to Claude and return the response."""

    try:
        message = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = message.content[0].text

        return answer

    except anthropic.APIConnectionError:
        return "No internet connection. Check your connection and try again."

    except anthropic.AuthenticationError:
        return "Your API key is incorrect or expired. Check your .env file."

    except anthropic.RateLimitError:
        return "Too many requests. Please wait and try again."

    except anthropic.APIStatusError as error:
        return f"Anthropic API error: {error.status_code}"

    except anthropic.APIError as error:
        return f"An unexpected Anthropic error occurred: {error}"


def run_assistant():
    """Run the interactive SACCO member assistant."""

    print("=" * 55)
    print("       THIKA MATATU SACCO MEMBER ASSISTANT")
    print("=" * 55)

    print("\nWelcome! How can I help you today?")
    print("Type 'exit' to close the assistant.\n")

    while True:

        question = input("Member: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("\nThank you for contacting the SACCO. Goodbye!")
            break

        if not question:
            print("Please enter a question.\n")
            continue

        answer = get_answer(question)

        print("\nSACCO Assistant:", answer)
        print("-" * 55)


if __name__ == "__main__":

    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: Please configure ANTHROPIC_API_KEY in your .env file.")

    else:
        run_assistant()

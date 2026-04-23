import json
import anthropic
from dotenv import load_dotenv
load_dotenv()
def load_profile(path: str) -> dict:
    with open(path) as f:
        return json.load(f)

def build_prompt(profile: dict) -> str:
    return f"""You are a professional profile reviewer.
Analyze this SingleStore developer profile and give specific,
actionable feedback on strengths and gaps.

Profile:
{json.dumps(profile, indent=2)}

Provide feedback on:
1. Bio clarity and impact
2. Skills completeness for a SingleStore role
3. Project descriptions — are they specific enough?
4. Certifications gap
5. Overall profile score out of 10 with reasoning
"""

def analyze_profile(path: str = "sample_profile.json"):
    profile = load_profile(path)
    prompt  = build_prompt(profile)

    client = anthropic.Anthropic()          # reads ANTHROPIC_API_KEY from env
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    print(message.content[0].text)

if __name__ == "__main__":
    analyze_profile()

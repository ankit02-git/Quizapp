from tools.scheme_search import find_schemes
from tools.llm import call_llm


class SchemeAgent:

    def check_missing_info(self, profile):
        required = ["income"]
        missing = [r for r in required if r not in profile]

        return missing

    def process(self, message: str, user_profile: dict):
        missing = self.check_missing_info(user_profile)

        if missing:
            return f"Please provide your {', '.join(missing)} to check eligibility."

        schemes = find_schemes(user_profile)

        if not schemes:
            return "❌ No schemes found for your profile."

        # Format nicely using LLM
        prompt = f"""
Explain these government schemes simply:

{schemes}

For each scheme include:
- Name
- Benefits
- Documents required

Keep it easy to understand.
"""

        return call_llm(prompt)
from tools.llm import call_llm


class FirstAidAgent:

    def process(self, message: str):
        prompt = f"""
You are a first aid assistant.

User situation:
"{message}"

Give:
1. Immediate steps (numbered)
2. What NOT to do
3. When to go to hospital

Keep it simple and clear.
"""
        return call_llm(prompt)
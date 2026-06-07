from openai import OpenAI

client = OpenAI()

class LLMService:

    def generate(self, prompt, trace, agent_name):

        span = trace.span(
            name=agent_name
        )

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.choices[0].message.content

        span.generation(
            name="llm-call",
            model="gpt-4o",
            input=prompt,
            output=answer
        )

        span.end()

        return answer
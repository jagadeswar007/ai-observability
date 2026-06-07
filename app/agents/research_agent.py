from agents.base_agent import BaseAgent

class ResearchAgent(BaseAgent):

    def execute(self, query, trace):

        prompt = f"""
        Research:

        {query}
        """

        return self.llm_service.generate(
            prompt,
            trace,
            self.name
        )
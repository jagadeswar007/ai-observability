from agents.base_agent import BaseAgent

class PlannerAgent(BaseAgent):

    def execute(self, query, trace):

        prompt = f"""
        Create execution plan:

        {query}
        """

        return self.llm_service.generate(
            prompt,
            trace,
            self.name
        )
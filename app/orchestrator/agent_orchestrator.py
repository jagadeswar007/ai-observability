from agents.planner_agent import PlannerAgent
from agents.research_agent import ResearchAgent

class AgentOrchestrator:

    def __init__(self, llm_service):

        self.planner = PlannerAgent(
            "PlannerAgent",
            llm_service
        )

        self.research = ResearchAgent(
            "ResearchAgent",
            llm_service
        )

    def run(self, query, trace):

        plan = self.planner.execute(
            query,
            trace
        )

        research = self.research.execute(
            plan,
            trace
        )

        return {
            "plan": plan,
            "research": research
        }
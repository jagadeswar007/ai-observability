from services.langfuse_service import create_trace
from services.llm_service import LLMService
from orchestrator.agent_orchestrator import AgentOrchestrator

def main():

    query = "Build a customer churn prediction model"

    trace = create_trace(
        user_id="user123",
        session_id="session123"
    )

    llm_service = LLMService()

    orchestrator = AgentOrchestrator(
        llm_service
    )

    result = orchestrator.run(
        query,
        trace
    )

    trace.update(
        output=result
    )

    print(result)

if __name__ == "__main__":
    main()
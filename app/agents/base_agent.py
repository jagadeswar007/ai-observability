from abc import ABC, abstractmethod

class BaseAgent(ABC):

    def __init__(self, name, llm_service):
        self.name = name
        self.llm_service = llm_service

    @abstractmethod
    def execute(self, query, trace):
        pass
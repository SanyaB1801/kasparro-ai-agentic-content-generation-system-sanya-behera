from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the system.

    Design principles:
    - Single responsibility per agent
    - Explicit input/output contracts
    - No hidden global state
    - Deterministic behavior given the same input
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's responsibility.

        Args:
            input_data (dict): Structured input required by the agent

        Returns:
            dict: Structured output produced by the agent
        """
        pass

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"
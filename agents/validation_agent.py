from agents.base_agent import BaseAgent

class ValidationAgent(BaseAgent):
    def __init__(self):
        super().__init__("ValidationAgent")

    def run(self, input_data: dict) -> dict:
        if "page_type" not in input_data:
            raise ValueError("Missing page_type in output")

        return {
            "status": "validated",
            "data": input_data
        }
from agents.product_parsing_agent import ProductParsingAgent
from agents.question_generation_agent import QuestionGenerationAgent
from agents.content_logic_agent import ContentLogicAgent
from agents.template_assembly_agent import TemplateAssemblyAgent
from agents.comparison_agent import ComparisonAgent


class Orchestrator:
    def __init__(self):
        self.parser = ProductParsingAgent()
        self.question_agent = QuestionGenerationAgent()
        self.logic_agent = ContentLogicAgent()
        self.template_agent = TemplateAssemblyAgent()
        self.comparison_agent = ComparisonAgent()

    def run(self, raw_data: dict) -> dict:
        parsed = self.parser.run(raw_data)
        product = parsed["product"]

        questions = self.question_agent.run({"product": product})
        blocks = self.logic_agent.run({"product": product})["blocks"]

        pages = self.template_agent.run({
            "questions": questions,
            "blocks": blocks
        })

        comparison_page = self.comparison_agent.run({"product": product})

        pages["comparison_page"] = comparison_page
        return pages
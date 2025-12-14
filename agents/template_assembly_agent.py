from agents.base_agent import BaseAgent
from templates.faq_template import FAQ_TEMPLATE
from templates.product_page_template import PRODUCT_PAGE_TEMPLATE


class TemplateAssemblyAgent(BaseAgent):
    def __init__(self):
        super().__init__("TemplateAssemblyAgent")

    def run(self, input_data: dict) -> dict:
        return {
            "faq": {
                "page_type": FAQ_TEMPLATE["page_type"],
                "questions": input_data["questions"],
                "answers": input_data["blocks"]
            },
            "product_page": {
                "page_type": PRODUCT_PAGE_TEMPLATE["page_type"],
                "content": input_data["blocks"]
            }
        }

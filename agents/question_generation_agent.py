from agents.base_agent import BaseAgent
from models.product_model import ProductModel
from typing import Dict, List


class QuestionGenerationAgent(BaseAgent):
    """
    Generates categorized user questions based purely on product attributes.
    """

    def __init__(self):
        super().__init__("QuestionGenerationAgent")

    def run(self, input_data: dict) -> Dict[str, List[str]]:
        product: ProductModel = input_data["product"]

        return {
            "Informational": [
                f"What is {product.name}?",
                f"What are the key ingredients in {product.name}?",
                f"What are the benefits of {product.name}?"
            ],
            "Usage": [
                f"How do I use {product.name}?",
                f"When should I apply {product.name}?",
                f"Can {product.name} be used daily?"
            ],
            "Safety": [
                f"Does {product.name} cause side effects?",
                f"Is it suitable for sensitive skin?",
                f"Is {product.name} safe to combine with other products?"
            ],
            "Purchase": [
                f"What is the price of {product.name}?",
                f"Is {product.name} worth buying?",
                f"Who should use {product.name}?"
            ],
            "Comparison": [
                f"How does {product.name} compare to other serums?",
                f"Is {product.name} better than alternatives?",
                f"How does its price compare?"
            ]
        }

    def _informational_questions(self, product: ProductModel) -> List[str]:
        return [
            f"What is {product.name}?",
            f"What are the key ingredients in {product.name}?",
            f"What are the main benefits of using {product.name}?"
        ]

    def _usage_questions(self, product: ProductModel) -> List[str]:
        return [
            f"How do I use {product.name}?",
            f"When should I apply {product.name}?",
            f"Can {product.name} be used daily?"
        ]

    def _safety_questions(self, product: ProductModel) -> List[str]:
        return [
            f"Is {product.name} suitable for sensitive skin?",
            f"Does {product.name} have any side effects?",
            f"Is it safe to use {product.name} with other skincare products?"
        ]   

    def _purchase_questions(self, product: ProductModel) -> List[str]:
        return [
            f"What is the price of {product.name}?",
            f"Is {product.name} worth the price?",
            f"Who should buy {product.name}?"
        ]

    def _comparison_questions(self, product: ProductModel) -> List[str]:
        return [
            f"How is {product.name} different from other Vitamin C serums?",
            f"Is {product.name} better than similar products?",
            f"How does {product.name} compare in terms of price and benefits?"
        ]
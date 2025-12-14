from agents.base_agent import BaseAgent
from models.product_model import ProductModel

from logic_blocks.benefits import generate_benefits_block
from logic_blocks.ingredients import generate_ingredients_block
from logic_blocks.usage import generate_usage_block
from logic_blocks.safety import generate_safety_block
from logic_blocks.pricing import generate_pricing_block


class ContentLogicAgent(BaseAgent):
    """
    Applies reusable content logic blocks to a ProductModel
    and returns structured content fragments.
    """

    def __init__(self):
        super().__init__(name="ContentLogicAgent")

    def run(self, input_data: dict) -> dict:
        product: ProductModel = input_data["product"]

        blocks = {
            "benefits": generate_benefits_block(product),
            "ingredients": generate_ingredients_block(product),
            "usage": generate_usage_block(product),
            "safety": generate_safety_block(product),
            "pricing": generate_pricing_block(product),
        }

        return {
            "blocks": blocks
        }
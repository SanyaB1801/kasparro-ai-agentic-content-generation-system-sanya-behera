from agents.base_agent import BaseAgent
from logic_blocks.comparison import compare_products
from models.product_model import ProductModel

class ComparisonAgent(BaseAgent):
    def __init__(self):
        super().__init__("ComparisonAgent")

    def _create_fictional_product(self) -> ProductModel:
        return ProductModel(
            name="RadiantGlow Serum",
            concentration="5% Niacinamide",
            skin_type=["All"],
            key_ingredients=["Niacinamide"],
            benefits=["Even skin tone"],
            how_to_use="Apply twice daily",
            side_effects="None",
            price=899
        )

    def run(self, input_data: dict) -> dict:
        product_a: ProductModel = input_data["product"]
        product_b = self._create_fictional_product()

        return {
            "page_type": "comparison_page",
            "product_a": product_a.name,
            "product_b": product_b.name,
            "comparison": compare_products(product_a, product_b)
        }
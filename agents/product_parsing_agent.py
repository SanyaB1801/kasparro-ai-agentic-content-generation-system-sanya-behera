from agents.base_agent import BaseAgent
from models.product_model import ProductModel


class ProductParsingAgent(BaseAgent):
    """
    Responsible for converting raw product input data
    into a validated ProductModel instance.
    """

    def __init__(self):
        super().__init__(name="ProductParsingAgent")

    def run(self, input_data: dict) -> dict:
        product = ProductModel(
            name=input_data["Product Name"],
            concentration=input_data["Concentration"],
            skin_type=input_data["Skin Type"],
            key_ingredients=input_data["Key Ingredients"],
            benefits=input_data["Benefits"],
            how_to_use=input_data["How to Use"],
            side_effects=input_data["Side Effects"],
            price=input_data["Price"]
        )

        return {
            "product": product
        }
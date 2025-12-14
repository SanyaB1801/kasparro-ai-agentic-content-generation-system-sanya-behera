from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ProductModel:
    """
    Internal, normalized representation of a product.

    This model is created once by the ProductParsingAgent
    and then passed immutably across the system.
    """

    name: str
    concentration: str
    skin_type: List[str]
    key_ingredients: List[str]
    benefits: List[str]
    how_to_use: str
    side_effects: str
    price: int

    def to_dict(self) -> dict:
        """
        Convert the ProductModel into a serializable dictionary.
        Useful for JSON outputs and logging.
        """
        return {
            "name": self.name,
            "concentration": self.concentration,
            "skin_type": self.skin_type,
            "key_ingredients": self.key_ingredients,
            "benefits": self.benefits,
            "how_to_use": self.how_to_use,
            "side_effects": self.side_effects,
            "price": self.price,
        }
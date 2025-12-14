from models.product_model import ProductModel


def generate_ingredients_block(product: ProductModel) -> dict:
    return {
        "key_ingredients": product.key_ingredients,
        "concentration": product.concentration
    }
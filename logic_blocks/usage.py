from models.product_model import ProductModel


def generate_usage_block(product: ProductModel) -> dict:
    return {
        "how_to_use": product.how_to_use
    }
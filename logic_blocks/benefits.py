from models.product_model import ProductModel


def generate_benefits_block(product: ProductModel) -> dict:
    return {
        "benefits": product.benefits
    }
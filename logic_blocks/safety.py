from models.product_model import ProductModel


def generate_safety_block(product: ProductModel) -> dict:
    return {
        "side_effects": product.side_effects,
        "recommended_skin_type": product.skin_type
    }
from models.product_model import ProductModel


def generate_pricing_block(product: ProductModel) -> dict:
    return {
        "price_inr": product.price
    }
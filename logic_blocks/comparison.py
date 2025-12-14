from models.product_model import ProductModel

def compare_products(product_a: ProductModel, product_b: ProductModel) -> dict:
    return {
        "ingredients": {
            "product_a": product_a.key_ingredients,
            "product_b": product_b.key_ingredients
        },
        "benefits": {
            "product_a": product_a.benefits,
            "product_b": product_b.benefits
        },
        "price": {
            "product_a": product_a.price,
            "product_b": product_b.price
        }
    }
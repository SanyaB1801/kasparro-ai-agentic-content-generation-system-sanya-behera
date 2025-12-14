# templates/comparison_page_template.py

COMPARISON_PAGE_TEMPLATE = {
    "page_type": "comparison_page",
    "entities": ["product_a", "product_b"],
    "comparison_blocks": [
        "ingredients_comparison",
        "benefits_comparison",
        "pricing_comparison"
    ],
    "rules": {
        "highlight_differences": True
    }
}
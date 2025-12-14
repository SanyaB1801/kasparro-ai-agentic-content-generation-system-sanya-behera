# templates/product_page_template.py

PRODUCT_PAGE_TEMPLATE = {
    "page_type": "product_page",
    "sections": [
        {
            "id": "overview",
            "blocks": ["ingredients", "benefits"]
        },
        {
            "id": "usage",
            "blocks": ["usage"]
        },
        {
            "id": "safety",
            "blocks": ["safety"]
        },
        {
            "id": "pricing",
            "blocks": ["pricing"]
        }
    ]
}
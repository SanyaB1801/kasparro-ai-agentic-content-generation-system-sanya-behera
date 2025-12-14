import json
from data.input_product import RAW_PRODUCT_DATA
from orchestrator.pipeline import Orchestrator

if __name__ == "__main__":
    orchestrator = Orchestrator()
    pages = orchestrator.run(RAW_PRODUCT_DATA)

    with open("outputs/faq.json", "w") as f:
        json.dump(pages["faq"], f, indent=2)

    with open("outputs/product_page.json", "w") as f:
        json.dump(pages["product_page"], f, indent=2)

    with open("outputs/comparison_page.json", "w") as f:
        json.dump(pages["comparison_page"], f, indent=2)

    print("All pages generated successfully.")
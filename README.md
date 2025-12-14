
# Kasparro – Agentic Content Generation System

This repository implements a modular, multi-agent automation system that transforms structured
product data into multiple machine-readable content pages using an explicit agent orchestration
pipeline.

The system is designed to demonstrate production-style agentic system design, not prompt-based
content generation.

## Key Features
- Clear agent boundaries with single responsibility
- Reusable, deterministic content logic blocks
- Template-driven page assembly
- DAG-style orchestration pipeline
- Strictly machine-readable JSON outputs
- No external data or research used

## Generated Outputs
- FAQ Page (`faq.json`)
- Product Page (`product_page.json`)
- Comparison Page (`comparison_page.json`)

## How to Run

1. Create and activate a virtual environment (optional but recommended)
2. Install dependencies (if any)
3. Run the system:

```bash
python main.py
````

The generated JSON files will be written to the `outputs/` directory.

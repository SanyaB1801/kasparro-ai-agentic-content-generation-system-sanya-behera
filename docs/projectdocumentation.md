# Agentic Content Generation System

## Problem Statement
Design and implement a modular, agent-driven automation system that converts structured product
data into multiple machine-readable content pages. The system must avoid monolithic scripts and
prompt-only approaches, and instead demonstrate clear system design, orchestration, and
reusable logic.

## Solution Overview
The solution is implemented as a multi-agent pipeline where each agent has a single,
well-defined responsibility. Agents communicate through explicit input/output contracts and are
orchestrated via a deterministic pipeline that mirrors production-grade system design.

The system transforms raw product data into normalized models, applies reusable content logic,
assembles structured pages via templates, and outputs clean JSON artifacts.

## Scope & Assumptions
- Only the provided product data is used
- No external research or enrichment is performed
- Product B in the comparison page is fictional but schema-consistent
- All outputs are strictly JSON (no free-form text)

## System Design

### Agents
- **ProductParsingAgent**  
  Normalizes raw input data into an immutable internal product model

- **QuestionGenerationAgent**  
  Generates categorized user questions based on product attributes

- **ContentLogicAgent**  
  Applies reusable content logic blocks (benefits, usage, safety, pricing)

- **TemplateAssemblyAgent**  
  Assembles final pages using templates and content blocks

- **ComparisonAgent**  
  Generates structured comparison content against a fictional product

- **ValidationAgent**  
  Ensures correctness and structural integrity of generated outputs

### Automation Flow
Raw Product Data  
→ Product Parsing  
→ Question Generation + Content Logic  
→ Template Assembly  
→ Comparison Generation  
→ Validation  
→ JSON Output

This architecture ensures modularity, extensibility, correctness, and production-level
maintainability.
````
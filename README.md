# Shopping Agent

An AI agent that helps you choose a phone, smartwatch or pair of earphones.
It searches real product data, reads customer reviews, and recommends what to
buy with reasons.

Runs locally with Llama 3.2 through Ollama. No API key and no agent framework:
the agent loop is written from scratch in Python.

## Demo

<img width="1742" height="417" alt="image" src="https://github.com/user-attachments/assets/156643f2-0fdf-4915-bcfc-4fe2ceb80c2d" />
<img width="1730" height="386" alt="image" src="https://github.com/user-attachments/assets/b301b1e9-0524-4707-989e-cac96b4aa7d5" />
<img width="1737" height="305" alt="image" src="https://github.com/user-attachments/assets/13bfe7ab-f298-4bea-aa6c-083ef4b874fb" />



## How it works

```mermaid
flowchart TD
    A[User request] --> B[Llama 3.2]
    B -->|needs data| C[Run a tool]
    C -->|result| B
    B -->|has enough| D[Answer or follow-up question]
```

| Tool | What it does |
|---|---|
| `search_products` | Finds the 5 top-rated products in a category within a budget |
| `get_reviews` | Returns the customer reviews for one product |

The model decides which tool to call. Python runs it and sends back the result.

## Setup

1. Install [Ollama](https://ollama.com/download)
2. Run:

```bash
git clone https://github.com/PravarGarg/Llama3.2-shopping-agent
cd Llama3.2-shopping-agent
pip install ollama pandas
ollama pull llama3.2
python agent.py
```

Try: `earphones under 1000 for the gym`

## Project structure

| File | Purpose |
|---|---|
| `dataset_processing.py` | Cleans the raw dataset |
| `tools.py` | The functions the agent can call |
| `agent.py` | The agent loop and chat |
| `products.csv`, `reviews.csv` | Cleaned data for 181 products |

## Limitations

- Covers three categories, and prices are from an old snapshot
- Cannot filter by features such as "wired" yet
- The model can still make mistakes, so check its answers

## Data

[Amazon Sales Dataset](https://www.kaggle.com/datasets/karkavelrajaj/amazon-sales-dataset)
from Kaggle. See that page for its licence.

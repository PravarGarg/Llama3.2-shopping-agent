# Shopping Agent

An AI agent that helps you choose a phone, smartwatch or pair of earphones.
It searches real product data, reads customer reviews, and recommends what to
buy with reasons.

Runs locally with Llama 3.2 through Ollama. No API key and no agent framework:
the agent loop is written from scratch in Python.

## Demo

<!-- Add a screenshot of a good conversation here -->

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

## What I learned

- Small models can make up missing inputs. When I gave no budget, the model
  searched with a budget of 0, so I check for this in code as well as in the prompt.

## Limitations

- Covers three categories, and prices are from an old snapshot
- Cannot filter by features such as "wired" yet
- The model can still make mistakes, so check its answers

## Next steps

- [ ] Keyword search
- [ ] Test on 20 requests and report the score
- [ ] Streamlit chat page

## Data

[Amazon Sales Dataset](https://www.kaggle.com/datasets/karkavelrajaj/amazon-sales-dataset)
from Kaggle. See that page for its licence.

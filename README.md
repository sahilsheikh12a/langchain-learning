# LangChain Models — Learning Repository

A hands-on exploration of LangChain components: LLMs, Chat Models, Embeddings, Chains, Document Loaders, and Text Splitters — all using the OpenAI API.

---

## Project Structure

```
langchain-models/
├── 1.LLMs/
│   └── 1_llm_demo.py               # Basic LLM invocation with ChatOpenAI
├── 2.ChatModels/
│   └── 1_chatmodel_openai.py       # Chat model demo (gpt-4)
├── 3.EmbeddedModels/
│   ├── 1_embedding_openai_query.py # Embed a single query string
│   ├── 4_document_similarity.py    # Cosine similarity: query vs document list
│   └── Vector.py                   # Greedy disjoint pair matching via embeddings
├── 4.LANGCHAIN-CHAINS/
│   ├── simple-chain.py             # Basic prompt | model | parser chain
│   ├── sequential_chain.py         # Two-step sequential chain
│   ├── parallel_chain.py           # RunnableParallel — notes + quiz merged
│   └── conditional_chain.py        # RunnableBranch — sentiment-based routing
├── 6.Langchain-Document-Loadter/
│   ├── test_loader.py              # Load and inspect a PDF with PyPDFLoader
│   └── GENAI_ML.pdf                # Sample PDF used for loading demo
├── 7.Text_Splitter/
│   └── length_based.py             # CharacterTextSplitter (in progress)
├── requirements.txt
└── .env                            # (not committed) your API keys go here
```

---

## Topics Covered

### 1. LLMs
Basic invocation of a language model using `langchain_openai.ChatOpenAI`.

### 2. Chat Models
Direct chat model usage with temperature control and response inspection.

### 3. Embedding Models
- Generating vector embeddings with `OpenAIEmbeddings` (`text-embedding-3-large`)
- Computing cosine similarity between a query and a list of documents
- Greedy algorithm to find closest disjoint pairs from a document set

### 4. LangChain Chains (LCEL)
All chains are built using LangChain Expression Language (LCEL — the `|` pipe syntax):

| File | Pattern |
|---|---|
| `simple-chain.py` | `prompt \| model \| parser` |
| `sequential_chain.py` | `prompt1 \| model \| parser \| model \| parser` |
| `parallel_chain.py` | `RunnableParallel({...}) \| merge_chain` |
| `conditional_chain.py` | `classifier_chain \| RunnableBranch(...)` |

### 5. Document Loaders
Loading PDF files page-by-page using `PyPDFLoader` from `langchain_community`.

### 6. Text Splitters
Using `CharacterTextSplitter` from `langchain_text_splitters` for chunking documents.

---

## Setup

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd langchain-models
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-...
```

---

## Running Examples

```bash
# LLM demo
python 1.LLMs/1_llm_demo.py

# Chat model
python 2.ChatModels/1_chatmodel_openai.py

# Embeddings
python 3.EmbeddedModels/1_embedding_openai_query.py
python 3.EmbeddedModels/4_document_similarity.py
python 3.EmbeddedModels/Vector.py

# Chains
python 4.LANGCHAIN-CHAINS/simple-chain.py
python 4.LANGCHAIN-CHAINS/sequential_chain.py
python 4.LANGCHAIN-CHAINS/parallel_chain.py
python 4.LANGCHAIN-CHAINS/conditional_chain.py

# Document loader (run from its directory — PDF path is relative)
cd 6.Langchain-Document-Loadter && python test_loader.py
```

---

## Dependencies

| Package | Purpose |
|---|---|
| `langchain`, `langchain-core` | Core framework |
| `langchain-openai` | OpenAI LLM & embedding integrations |
| `langchain-community` | Document loaders (PyPDFLoader, etc.) |
| `langchain-google-genai` | Google Gemini integration |
| `langchain-anthropic` | Anthropic Claude integration |
| `langchain-huggingface` | HuggingFace / local model support |
| `scikit-learn` | Cosine similarity computations |
| `pydantic` | Structured output parsing |
| `python-dotenv` | `.env` file loading |

---

## Requirements

- Python 3.9+
- OpenAI API key

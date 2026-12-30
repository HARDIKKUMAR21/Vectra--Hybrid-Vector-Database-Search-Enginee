# Vectra — Hybrid Vector Database & Search Engine

A C++17 in-memory vector-search engine with a browser-based exploration dashboard and a movie recommendation demo. Vectra combines dense nearest-neighbor retrieval with BM25 keyword scoring and allows search strategies to be compared using actual query latency.

This is a cleaned portfolio presentation of the collaborative [original Vectra project](https://github.com/singhtheking060605/vectra). The original team implementation and attribution are retained; the repository layout, portable build instructions, and validation tests have been simplified for review.

## Features

- **Vector indexing:** hierarchical navigable small world (HNSW), KD-tree, brute-force search and IVF.
- **Hybrid retrieval:** dense vector similarity and BM25 keyword scores combined by weighted scoring. The implementation supports fixed or adaptive weights and category filters.
- **Distance metrics:** Euclidean, cosine distance, and Manhattan distance.
- **REST API:** insert, search, delete and list vector items; inspect clusters and benchmark indexing strategies.
- **Visualization:** vector clusters and PCA, index inspection, a document similarity panel and an interactive movie recommendation demo.
- **Python data preparation:** scripts generate and expand the bundled movie dataset.

## Architecture

```mermaid
flowchart LR
  UI[Web dashboard / C++ REST client] --> API[HTTP API]
  API --> E[16-dimensional local text features or supplied vectors]
  E --> D[Dense indexes]
  API --> B[BM25 sparse index]
  D --> F[Weighted score fusion]
  B --> F
  F --> R[Ranked results and latency]
  DATA[Movie metadata JSON] --> API
```

The engine runs in memory. Its server-side text encoder is a deterministic, lightweight feature-based method, rather than a trained embedding model. The dashboard may optionally use browser inference or a Hugging Face API request for text embeddings and includes a fallback; the HTTP API works without an AI service or API key.

## Quick start (macOS / Linux)

Install a C++17 compiler, Make and Python 3. On macOS, the Xcode command-line tools provide the compiler and Make:

```bash
xcode-select --install
```

From the repository root:

```bash
make
make run
```

Open **http://127.0.0.1:8081** for the vector database dashboard or **http://127.0.0.1:8081/movies.html** for the movie demo. The server automatically seeds its demo catalog.

To use another port:

```bash
make run PORT=8090
```

The bundled cpp-httplib header means no separate C++ dependency installation is needed. Run commands from the repository root so the web and data files are found. The web interfaces use externally hosted JavaScript and optional fonts/models; core API tests do not require those assets.

## API examples

```bash
curl http://127.0.0.1:8081/status

curl -X POST http://127.0.0.1:8081/search \
  -H 'Content-Type: application/json' \
  -d '{"query":"binary search tree","algo":"hnsw","metric":"cosine","k":3,"alpha":0.5}'

curl 'http://127.0.0.1:8081/bench?query=binary%20search%20tree'
```

| Route | Purpose |
|---|---|
| `GET /status` | Server, dataset and dimension information |
| `GET /items` | List in-memory records |
| `POST /insert` | Add a record with metadata, category and optional embedding |
| `POST /search` | Search by query or embedding; select algorithm, metric, result count and filter |
| `POST /delete` | Remove an item by ID |
| `GET /bench` | Compare average measured query times for four index strategies |
| `GET /clusters` | List categories |
| `POST /pca/fit` | Fit the dimensionality-reduction view |

For hybrid search, `alpha=1.0` weights dense similarity, `alpha=0.0` weights BM25, and intermediate values combine them. Negative alpha uses the engine's adaptive weighting; its exact-match logic can override the requested weight.

## Tests

```bash
make test
```

The test suite validates distance calculations, BM25 retrieval, indexed search, filtering, deletion, API health, static pages, search responses and the benchmark route. The smoke test launches an isolated local server on a temporary port.

## Repository layout

```text
src/main.cpp              C++ database engine and REST API
third_party/              Bundled cpp-httplib header and license
web/index.html            Vector search and index visualization
web/movies.html           Movie recommendation demo
data/movies.json          Demo catalog
scripts/                  Python dataset preparation
tests/                    Algorithm checks and HTTP smoke test
Makefile                  Build, run and test targets
```

## Limitations

- This is an educational, local in-memory demo, not a production database. It is not intended for public deployment without authentication, access controls, input validation, and durable storage.
- The included source uses scalar distance functions. This version does not claim AVX2/SIMD acceleration, SQ8 quantization, persistent WAL recovery, or measured hardware-specific speedups.
- The benchmark reports timings on the running machine for the loaded dataset, not a fixed performance guarantee. Its results depend on dataset size and hardware.
- The movie dataset and generated feature vectors are demonstration data, not an exhaustive recommendation corpus.

## Attribution

Original collaborative project: [singhtheking060605/vectra](https://github.com/singhtheking060605/vectra). Original contributors retain credit for their work. The vendored `cpp-httplib` library is Copyright (c) 2026 Yuji Hirose and is distributed with its MIT license in `third_party/`.

# KB: Data Pipelines, Reports, Machine Learning and AI Apps

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain dataengineering -q <word>` — no web search needed.*

The first choices are in [security-auth-payments-obs-ai.md](./security-auth-payments-obs-ai.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Move and Prepare Data
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Apache Airflow** | Scheduled data jobs (Python) | Many nightly jobs that depend on each other | Open Source | **Apache-2.0** (heavy for a few jobs: cron or pg-boss is enough) |
| **Dagster** | Data jobs built around tables (Python) | Data teams that want tests and a clear map | Open Source + Paid Cloud | **Apache-2.0** (more ideas to learn than Airflow) |
| **Prefect** | Data jobs in plain Python | Python scripts that need retries and a screen | Open Source + Paid Cloud | **Apache-2.0** (the nicer features are in the cloud version) |
| **Kestra** | Data jobs in simple files | Teams with several languages | Open Source + Paid | **Apache-2.0** (some company features are paid) |
| **Apache NiFi** | Data flow with a screen | Moving files and messages between old systems | Open Source | **Apache-2.0** (needs much memory and care) |
| **dbt Core** | SQL transformations | Clean report tables inside the database or warehouse | Open Source + Paid Cloud | **Apache-2.0** (needs somebody who knows SQL well) |
| **SQLMesh** | SQL transformations with safe previews | Larger data teams | Open Source | **Apache-2.0** (smaller community than dbt) |
| **Airbyte** | Copies data from many products | Bringing CRM, shop and accounts data together | Open Source + Paid Cloud | **⚠️ ELv2 and MIT parts** (not for selling it as a service; needs a strong server) |
| **Meltano** | Copies data, from the command line | Small data teams that like code | Open Source | **MIT** (quality differs per connector) |
| **dlt** | Loads data with a Python library | Small loads without a server | Open Source | **Apache-2.0** (you write Python) |
| **Fivetran** | Copies data as a service | Companies without data engineers | Paid | Proprietary (price grows with changed rows) |
| **Great Expectations** | Checks data quality | Stopping bad data before the reports | Open Source + Paid Cloud | **Apache-2.0** (belongs to Fivetran now; start with few rules) |
| **Pandera** | Checks tables in Python | Small Python data jobs | Open Source | **MIT** (Python only) |
| **OpenMetadata** | Catalogue of all data | Large companies with many databases | Open Source | **Apache-2.0** (a system of its own to look after) |

## 2. Work With Very Much Data
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Apache Spark** | Large-scale data processing | Many terabytes, large batch jobs | Open Source | **Apache-2.0** (below about 1 TB use DuckDB, Polars or ClickHouse) |
| **Apache Flink** | Live stream processing | Results within seconds from endless events | Open Source | **Apache-2.0** (needs specialists) |
| **Apache Beam** | One code for batch and stream | Google Dataflow users | Open Source | **Apache-2.0** (one more layer) |
| **Trino** | SQL over many sources | One question across warehouse, files and databases | Open Source | **Apache-2.0** (does not store data itself) |
| **Apache Iceberg** | Table format on files | Large tables in cheap file storage, used by many engines | Open Source | **Apache-2.0** (for data teams, not for a normal app) |
| **Delta Lake** | Table format on files | Spark and Databricks users | Open Source | **Apache-2.0** (Iceberg is the more open choice) |
| **Apache Hudi** | Table format on files | Many small changes to large tables | Open Source | **Apache-2.0** (harder to run) |
| **Apache Hadoop** | Old large-data platform | Existing clusters | Open Source | **Apache-2.0** (for new work use file storage with Iceberg and Trino or Spark) |
| **Databricks** | Data and AI platform | Companies with a data team | Paid | Proprietary (watch the cost of running clusters) |
| **pandas** | Tables in Python | Files up to a few GB, reports | Open Source | **BSD-3** (all data must fit in memory) |
| **Polars** | Fast tables (Python, Rust) | Larger files than pandas on one machine | Open Source | **MIT** (own way of writing) |
| **Dask** | Parallel pandas and NumPy (Python) | Python data jobs on several machines | Open Source | **BSD-3** (try Polars or DuckDB first) |

## 3. Reports and Dashboards
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Apache Superset** | Dashboards on SQL | Many dashboards, large data | Open Source | **Apache-2.0** (more set-up than Metabase) |
| **Lightdash** | Dashboards on dbt | Teams that already use dbt | Open Source + Paid Cloud | **MIT** with paid parts (needs dbt) |
| **Evidence** | Reports from SQL and Markdown | Reports kept in git | Open Source + Paid Cloud | **MIT** (for people who write SQL) |
| **Redash** | SQL questions and charts | Existing Redash users | Open Source | **BSD-2** (slow development: Metabase or Superset for new work) |
| **Streamlit** | Data apps in Python | Internal tools and demos in hours | Open Source | **Apache-2.0** (not for a public product with many users) |
| **Gradio** | Screens for AI models (Python) | Showing a model to testers | Open Source | **Apache-2.0** (for demos) |
| **Plotly Dash** | Data apps in Python | Scientific dashboards | Open Source + Paid | **MIT** (company features are paid) |
| **Microsoft Power BI** | Dashboards | Companies that already pay for Microsoft 365 | Paid | Proprietary (price per user) |
| **Tableau** | Dashboards | Analysts who explore much data | Paid | Proprietary (high price per user) |
| **Google Data Studio (was Looker Studio)** | Dashboards from Google | Google Ads, Analytics and Sheets reports | Free Tier + Paid | Proprietary (slow with large data) |
| **JasperReports / Eclipse BIRT** | Printed reports (Java) | Invoices and government forms from Java | Open Source | **⚠️ LGPL-3.0 / EPL-2.0** (old-style design programs) |

## 4. Machine Learning
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **scikit-learn** | Classic machine learning (Python) | Forecasts, groups and scores from tables | Open Source | **BSD-3** (try this before any deep learning) |
| **XGBoost** | Decision trees | The strongest usual choice for table data | Open Source | **Apache-2.0** (explain results to users with care) |
| **LightGBM** | Decision trees from Microsoft | Fast training on large tables | Open Source | **MIT** (same job as XGBoost) |
| **PyTorch** | Deep learning | Training or changing neural networks | Open Source | **BSD-3** (most apps only need a ready model) |
| **TensorFlow** | Deep learning | Existing systems and small devices | Open Source | **Apache-2.0** (most new research uses PyTorch) |
| **Keras** | Deep learning in simple form | Learning and quick models on PyTorch, JAX or TensorFlow | Open Source | **Apache-2.0** (less control) |
| **JAX** | Fast numeric computing | Research | Open Source | **Apache-2.0** (for experts) |
| **Hugging Face Transformers** | Ready models (Python) | Running open text, picture and sound models | Open Source | **Apache-2.0** (check the licence of every model, not only of the library) |
| **ONNX Runtime** | Runs trained models anywhere | A model inside an app, phone or browser | Open Source | **MIT** (the model must be converted first) |
| **OpenCV** | Picture and video processing | Barcodes, counting, camera checks | Open Source | **Apache-2.0** (much tuning for real light and cameras) |
| **Ultralytics YOLO** | Finds objects in pictures | Counting people, cars or goods | Open Source + Paid | **⚠️ AGPL-3.0 or paid** (a closed product needs the paid licence) |
| **spaCy** | Text processing (Python) | Names, dates and places in text, without an AI service | Open Source | **MIT** (good models exist only for some languages) |
| **Prophet** | Time forecasts | Simple sales forecasts | Open Source | **MIT** (in maintenance only since 2026: compare with a simple average first) |
| **MLflow** | Keeps models and trials | Data teams with several models | Open Source | **Apache-2.0** (not needed for one model) |
| **DVC** | Versions of data files | Repeating a model result | Open Source | **Apache-2.0** (large files need own storage) |
| **Kubeflow** | Machine learning on Kubernetes | Large teams | Open Source | **Apache-2.0** (very heavy) |
| **Ray** | Python on many machines | Large training and serving | Open Source + Paid Cloud | **Apache-2.0** (for large loads only) |
| **Amazon SageMaker** | Machine learning service | AWS companies with a data team | Paid | Proprietary (stop unused machines) |
| **Jupyter** | Notebook for data work | Trying ideas | Open Source | **BSD-3** (notebooks are not the finished system) |

## 5. Apps With AI Models
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Vercel AI SDK** | AI library (TypeScript) | Chat and typed answers in web apps, many model makers | Open Source | **Apache-2.0** (changes fast between main versions) |
| **LangChain** | AI app toolkit (Python, TypeScript) | Many ready connections | Open Source + Paid Cloud | **MIT** (many layers: for one simple call use the model's own library) |
| **LangGraph** | AI steps with memory (Python, TypeScript) | Long AI tasks with human approval | Open Source + Paid Cloud | **MIT** (first ask whether fixed steps in code are enough) |
| **LlamaIndex** | Questions over own documents (Python, TypeScript) | Document search with AI | Open Source + Paid Cloud | **MIT** (start with PostgreSQL + pgvector and few parts) |
| **Haystack** | Document search and AI steps (Python) | Clear, tested pipelines | Open Source | **Apache-2.0** (smaller community than LangChain) |
| **Pydantic AI** | Typed AI agents (Python) | FastAPI teams | Open Source | **MIT** (young) |
| **DSPy** | Tunes prompts from examples (Python) | Teams with test data | Open Source | **MIT** (needs good examples first) |
| **CrewAI** | Several AI agents (Python) | Trying agent ideas | Open Source + Paid Cloud | **MIT** (several agents cost more and are harder to check) |
| **Mastra** | AI agents and steps (TypeScript) | TypeScript teams | Open Source + Paid | **Apache-2.0** core (company features have another licence) |
| **Claude Agent SDK** | Agent library from Anthropic (Python, TypeScript) | Agents that work with files and commands | Open Source + Paid | MIT for Python, own terms for TypeScript (model use costs money) |
| **OpenAI Agents SDK** | Agent library from OpenAI (Python, TypeScript) | Agents with hand-over and checks | Open Source | **MIT** (model use costs money) |
| **Microsoft Agent Framework** | Agent library (.NET, Python) | .NET companies; follows AutoGen and Semantic Kernel | Open Source | **MIT** (younger than its two parents) |
| **Spring AI** | AI library (Java) | Spring Boot apps | Open Source | **Apache-2.0** (Java only) |
| **Model Context Protocol** | Open way to give tools to AI | Your system offers its actions to AI assistants | Open Source | Open standard (limit rights and ask the user before changes) |
| **Dify** | AI apps with a screen | Trying AI flows without much code | Source-Available + Paid | **⚠️ Changed Apache-2.0** (not for running it for several customers without permission) |
| **Flowise** | AI flows with a screen | None: move away | Open Source | **Apache-2.0** (**STOPPED: development ended in July 2026 and the repository is archived**; use Dify, n8n or code) |
| **Open WebUI** | Chat page for own models | A private company chat | Source-Available + Paid | **⚠️ Own licence** (the name must stay visible for larger use) |
| **llama.cpp** | Runs models on normal computers | Small private models without a big graphics card | Open Source | **MIT** (slow for many users) |
| **Unsloth** | Trains models cheaper | Adapting an open model | Open Source + Paid | **Apache-2.0** (try better instructions and examples first) |
| **Mistral / DeepSeek / Qwen** | More model makers | Lower price, or models for your own server | Free Tier + Paid | Proprietary (check where data goes and the licence of each model) |
| **ElevenLabs / Deepgram** | Speech services | Natural voice and live speech to text | Free Tier + Paid | Proprietary (price per minute or letter; ask before copying a voice) |

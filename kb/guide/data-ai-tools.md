# Where, when and why: data-ai-tools

One row for each tool in [`../data-ai-tools.md`](../data-ai-tools.md), which has the use, the price and the licence.

## 1. Move and Prepare Data

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Apache Airflow** | Data teams | Ten or more nightly jobs in order | Most known and most connectors; Dagster is clearer for new work |
| **Dagster** | Data teams | Tables and their origin matter | Built around tables and how fresh they are; Airflow thinks in jobs first, though newer versions know tables too |
| **Prefect** | Python teams | Scripts need retry and overview | Least change to your code; fewer connectors |
| **Kestra** | Mixed teams | Jobs in several languages | Simple files and a good screen; younger than Airflow |
| **Apache NiFi** | Company integration | Files and messages from old systems | Draw the flow and follow each file; heavy |
| **dbt Core** | Report tables | Several people write report SQL | Gives report SQL tests, an order and documents, which loose SQL files never have; does not copy data itself |
| **SQLMesh** | Report tables | Changes are expensive to compute | Shows the effect before running, dbt does less; fewer users |
| **Airbyte** | Copies from many products | CRM, shop and accounts into one database | Hundreds of ready connectors; heavy server |
| **Meltano** | Copies by command line | Team works in git | Light and free; less polished than Airbyte |
| **dlt** | Copies inside Python | One or two sources | Only a library, no server; you write code |
| **Fivetran** | Copies as a service | No data engineer | Runs without care; expensive with much change |
| **Great Expectations** | Data checks | Wrong data costs money | Readable reports; Pandera is lighter |
| **Pandera** | Data checks in Python | pandas or Polars jobs | Checks tables with a few lines inside your Python code; Great Expectations adds readable reports |
| **OpenMetadata** | Large companies | Nobody knows which table is right | One place for meaning and owners; needs a person |

## 2. Work With Very Much Data

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Apache Spark** | Very large data | Data does not fit on one big machine | Spreads work over many machines; DuckDB is simpler below that |
| **Apache Flink** | Live calculations | Fraud or alarms within seconds | True stream work with memory; Spark is better for nightly work |
| **Apache Beam** | Google Dataflow | You run on Dataflow | Same code for live and nightly; extra layer |
| **Trino** | Large companies | One question over several stores | Asks several databases with one SQL question without copying data first; needs a cluster, DuckDB is simpler for files |
| **Apache Iceberg** | File storage of data teams | Several engines use the same tables | Safe changes on files and open to all; not for normal apps |
| **Delta Lake** | Databricks and Spark | You use Databricks | Works best inside Databricks; outside it Apache Iceberg is understood by more tools |
| **Apache Hudi** | Large data with many updates | Rows change all the time | Good at updates; harder than Iceberg |
| **Apache Hadoop** | Existing clusters | Only when it already runs | Was the start of big data; cheaper ways exist now |
| **Databricks** | Data teams | Reports and AI on the same large data | Ready platform around Spark; watch the bill |
| **pandas** | Analysis in Python | Files up to a few GB | Everybody who works with data in Python knows it and most guides use it; Polars is faster with large files |
| **Polars** | Analysis in Python or Rust | pandas is too slow | Uses all cores and less memory; other way of writing |
| **Dask** | Python on several machines | pandas code must grow | Keeps pandas style; Polars on one machine is often enough |

## 3. Reports and Dashboards

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Apache Superset** | Dashboards for data teams | Many charts on large data | More charts and rights than Metabase; harder |
| **Lightdash** | Dashboards on dbt | You use dbt | Uses the numbers already defined in dbt, so each report counts the same way; without dbt choose Metabase |
| **Evidence** | Reports as text | Reports should be in git | Reports are text files, so changes can be checked like code; people who do not write SQL prefer Metabase |
| **Redash** | Existing users | Only when it already runs | Simple SQL to chart; Metabase is more active |
| **Streamlit** | Internal data apps | A data person shows results | Screen in a few lines of Python; not for many users |
| **Gradio** | Demos of AI models | Testers try a model | Ready parts for pictures and sound; only demos |
| **Plotly Dash** | Scientific dashboards | More control than Streamlit | Gives more control over layout and clicks than Streamlit; needs more code |
| **Microsoft Power BI** | Companies with Microsoft 365 | Managers build reports | Feels familiar to Excel users and connects to Microsoft 365; price per user, Metabase is free |
| **Tableau** | Analysts | Free exploring of data | The best for exploring data by dragging and dropping; expensive, Metabase is enough for fixed reports |
| **Google Data Studio (was Looker Studio)** | Marketing reports | Data is in Google products | Free and quickly connected to Google Ads and Sheets; slow with much data, Metabase is better on your own database |
| **JasperReports / Eclipse BIRT** | Invoices and forms from Java | Fixed printed forms | Exact print layout; HTML to PDF is easier for new work |

## 4. Machine Learning

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **scikit-learn** | Forecasts from tables | First machine learning step | Simple, proven and runs on any computer; XGBoost is often more exact, PyTorch is for pictures and text |
| **XGBoost** | Scores and forecasts from tables | scikit-learn is not exact enough | Often the most exact for tables; explain it carefully |
| **LightGBM** | Large tables | Training takes too long | Faster on much data; same class as XGBoost |
| **PyTorch** | Training neural networks | You change or train a model | Most research and help; not needed to use a ready model |
| **TensorFlow** | Existing systems, small devices | Already in use | Good on phones and chips; PyTorch for new work |
| **Keras** | Learning, quick models | You start with deep learning | Least code; less control than PyTorch |
| **JAX** | Research | Experts need speed | Runs mathematics very fast on special chips, good for new research; hard, PyTorch has far more help |
| **Hugging Face Transformers** | Open models | You run a model yourself | Thousands of models with the same code |
| **ONNX Runtime** | Model in an app or browser | No Python where it runs | Small and quick; convert the model first |
| **OpenCV** | Cameras, barcodes, measuring | Fixed rules can solve it | No training needed; AI models for harder scenes |
| **Ultralytics YOLO** | Counting and finding objects | Live video | Quick start and fast; licence costs in closed products |
| **spaCy** | Names and dates in text | Much text, private, same task | Cheap and fast; an AI model understands more |
| **Prophet** | Sales forecasts | Yearly and weekly patterns | Easy to read; often no better than simple averages |
| **MLflow** | Data teams | More than one model in use | Remembers what was trained how; not for one model |
| **DVC** | Data and models | A result must be repeatable | Works beside git; large files stay outside |
| **Kubeflow** | Large AI teams | Kubernetes is there | Everything on own servers; very heavy |
| **Ray** | Large AI work | One machine is not enough | Spreads normal Python code over many machines with few changes; not needed while one machine is enough |
| **Amazon SageMaker** | AWS data teams | Models trained and run on AWS | No own machines; stop what you do not use |
| **Jupyter** | Trying with data | Exploring | Shows the result after every step, ideal for trying; finished work belongs in normal files with tests |

## 5. Apps With AI Models

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Vercel AI SDK** | AI in web apps | TypeScript app with chat | Streaming and typed answers ready; change model by one line |
| **LangChain** | AI apps with many links | You need ready connectors | Most connectors; more layers than needed for simple calls |
| **LangGraph** | Long AI tasks | Steps, memory, human approval | Can stop and go on; plain code for fixed steps |
| **LlamaIndex** | Questions over documents | Many file types and sources | Best loaders for documents; pgvector plus own code for small cases |
| **Haystack** | Document search with AI | Python team wants clear pipelines | Calmer and easier to test than LangChain; fewer connectors |
| **Pydantic AI** | AI in Python apps | You use FastAPI and types | Checked answers; less than LangChain on purpose |
| **DSPy** | Tuning prompts | You have examples with right answers | Improves by measuring instead of guessing; not without examples |
| **CrewAI** | Trying agents | Several roles should work together | Quick to show; costs more and is harder to check |
| **Mastra** | AI in TypeScript | Agents, memory and tests in one | Complete for TypeScript; the Vercel SDK is enough for chat |
| **Claude Agent SDK** | Agents that work on files and code | The agent needs tools, commands and permissions | Ready agent loop with permission checks; made for Claude models |
| **OpenAI Agents SDK** | Agents with several roles | You use OpenAI models | Small and clear; other libraries are more neutral |
| **Microsoft Agent Framework** | Agents in .NET | Company uses Azure and C# | Replaces two older Microsoft tools; young |
| **Spring AI** | AI in Java apps | You have Spring Boot | Feels like other Spring parts; only Java |
| **Model Context Protocol** | Between AI assistants and your system | Assistants should use your functions | One connection works for many assistants |
| **Dify** | AI apps by non-developers | Trying ideas with a screen | Search, chat and flows ready; licence limits resale |
| **Flowise** | Only where it already runs | Until you have moved away | Not better any more: development ended in July 2026; use Dify, n8n or own code |
| **Open WebUI** | Private chat in a company | Own models for staff | Looks like ChatGPT on your server; licence on the name |
| **llama.cpp** | Laptops, small servers | No graphics card | Runs nearly anywhere; slow for many users |
| **Unsloth** | Adapting open models | Good examples are there and prompts are not enough | Less memory and time; try better prompts first |
| **Mistral / DeepSeek / Qwen** | Cheaper AI or own servers | Price or own hosting decides | Open models exist; check data place and licence |
| **ElevenLabs / Deepgram** | Voice assistants, subtitles | Natural voice (first), live text (second) | Better live than Whisper; price per use |

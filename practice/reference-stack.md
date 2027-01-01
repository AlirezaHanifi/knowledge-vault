# The reference stack

The vault's *In practice* callouts tie each book's ideas to one concrete, ordinary data platform: the kind a small data team runs for a product that moves money. It is a composite. It describes no particular company, and it names no internal systems, tables or figures. Every callout and *Your turn* question is written against this page, so update it here (and only here) when the stack changes.

## The path of the data

```mermaid
flowchart TB
    S1["OLTP source A<br/>read-only replica, row store<br/>read every hour"] --> L["Loader<br/>Python (dlt), one pod per table"]
    S2["OLTP source B<br/>filled by a partner's nightly batch<br/>read once a day"] --> L
    L -->|"personal-data columns:<br/>one canonical form, then<br/>deterministic encryption"| M["Staging<br/>Parquet files on S3-compatible object storage"]
    M -->|"bulk INSERT … SELECT"| B["Bronze<br/>raw copy of each source table"]
    B -->|"dbt staging views<br/>deduplicate once"| SV["Silver<br/>cleaned, joined, tested"]
    SV -->|dbt| G["Gold<br/>business tables and metrics"]
    G --> BI["BI dashboards"]
    SV --> NB["Notebooks"]
    NB --> ML["Model registry and a prediction API"]
```

*The vault's own diagram of the reference stack.*

```mermaid
flowchart TB
    MR["Merge request<br/>in GitLab"] --> CI["GitLab CI<br/>test, lint, dbt parse, build image"]
    CI --> REG["Image registry"]
    CI -->|"bump image tag"| DR["Deployment repo<br/>(Kubernetes manifests)"]
    DR --> ARGO["Argo CD<br/>syncs the cluster to Git"]
    ARGO --> K8S["Kubernetes<br/>loader and dbt pods, Airflow, API, BI"]
    ANS["Ansible"] --> VM["Stateful hosts<br/>warehouse, object storage"]
    K8S --> OBS["Prometheus (metrics)<br/>OpenTelemetry Collector (logs)"]
    VM --> OBS
    OBS --> GRAF["Grafana<br/>dashboards and alerts"]
    AUTH["Authentik SSO"] -.-> K8S
    AUTH -.-> GRAF
```

*The vault's own diagram of how changes reach production and how the platform is watched.*

| Part | What it is | What matters for the books |
|---|---|---|
| **Sources** | Two relational OLTP databases the team reads but does not own. One is a read-only replica of the product's main database (users, loans, payments), read every hour with each table at its own minute; the other receives accounts and transactions in one nightly batch from a partner and is read once a day after it. | Normalized schemas, many small linked tables, IDs everywhere. The team cannot change them, and a replica can lag the database it copies. |
| **Ingestion** | A loader built on dlt. Each table is declared in one YAML file: columns to include, how each personal column is protected, a schedule, retries, `write_disposition: append`, and an **incremental cursor** on an `update_date` column. The same file becomes the table's Airflow DAG. Each table has its own pipeline state and at most one run at a time; a backfill passes an explicit window and leaves the live cursor alone. | ELT, not ETL. The loader sees only rows whose `update_date` moved, so **hard deletes in the source are invisible** to it. A killed pod loses its local files and the next run reads the same window again, which is safe because a repeated row is only another copy of the same version. |
| **Personal data** | Phone numbers, national IDs, account and card numbers are rewritten to one **canonical form** per kind, then **encrypted deterministically** inside the loader, before anything is stored. Equal values give equal tokens, so protected columns still join; the kind is bound into the token, so the same digits as a phone number and as an account number never match. Masked or placeholder values (`null`, `test`, `555****123`) become `NULL` instead of a token. A small audited group can decrypt through an API. A plain salted hash is kept for values nobody should ever read back, and masking for values people must recognise but never join on. | Tokens are stable join keys only because of the canonical form. Changing a rule or the key changes the tokens, so old and new rows stop joining until the table is reloaded. Equal values are visibly equal: encrypted data is still personal data. |
| **Staging files** | Parquet files on S3-compatible object storage, kept only until the table's next load. | Not a lake: a short stop that makes bulk loads safer than one long request. |
| **Warehouse** | ClickHouse: column-oriented, one shard with two replicas and a third coordination-only Keeper member, so any one machine can fail. Tables are partitioned by month on a date that **never changes** (a creation time, not the cursor), with a sparse primary index on `ORDER BY`. Tables that keep the latest state use `ReplacingMergeTree` with a version column; duplicates disappear only when parts merge, and only inside one partition, so each such table has a `_view` that reads it with `FINAL`. Everyone queries through a SQL proxy that applies per-person logins and limits, because the warehouse's own limits are counted per node. | OLAP, not OLTP. Reads only the columns a query names; joins and updates are possible but cost more than in a row store, and there are no multi-statement transactions: a job that dies half way leaves what it finished. Two replicas are for availability, not scale, and they copy a mistaken `DROP` as faithfully as an insert. |
| **Layers (medallion)** | **Bronze**: the rows as they arrived, same tables and columns as the source; a row that changed at the source arrives again as a newer version. Most Bronze tables keep only the newest version once their parts merge; a table whose history matters is append-only and keeps them all. **Silver**: one row per real event (newest version of each row), sources joined on shared keys. **Gold**: one row per business question (by month, segment, customer); still small, one report at a time. | Silver and Gold can be rebuilt from Bronze by rerunning SQL, without reading the source again. That gives back the latest state; history (a customer's old segment) exists only where every version was kept on purpose, from the day it was. |
| **Transformation** | **dbt**, as SQL inside the warehouse, one file per table. `ref()` gives the build order. **Staging views** are the only models that read Bronze: one per source table, no joins, and they deduplicate once. Silver and Gold are tables. A daily run checks source freshness, then runs `dbt build` for one `run_date`; an incremental model rebuilds the rows changed on that day and a few days before it with `delete_insert`. | Declarative SQL; models are `SELECT`s. A model that skips staging and counts Bronze rows directly gets a wrong number quietly. |
| **Rewriting safely** | Two units. A daily dbt run replaces rows **by key**: it deletes the keys it is about to write, then inserts them, so the same day can run again. A large rebuild replaces a whole **month**: build it in a staging table with the same structure, check it, then `REPLACE PARTITION` swaps it in one step. | Never clear a month and write back only one day or one run's rows. Replacing by key leaves behind rows the new result no longer contains, and readers can catch the gap between its delete and its insert; the month swap has neither problem but rebuilds more. |
| **Data quality** | dbt tests sit beside each model (`not_null`, `unique`, accepted values) and a failed test stops the models built on it. Source freshness is checked before each build. For the tables that matter most, a task after the load counts the same window in the source and in Bronze. A full gate between loading and Silver, and written data contracts with the source owners, are the next step. | A check that runs after publishing tells you about bad data; a check that stops the build keeps it from being published. |
| **Serving** | A BI tool (Metabase) as two instances: analysts build on the staging one, and the production one loads reviewed dashboards from Git. Per-person notebooks (JupyterHub); a model registry (MLflow) and a small HTTP prediction API, e.g. classifying a transaction's merchant text into a spending category, which loads one model version at start-up and keeps it in memory. | Analysts wrangle DataFrames; apps call a narrow API, never raw SQL. A new model version needs a restart, and a registry outage does not stop a running API. |
| **Around it** | Three zones: production, where pipelines run and personal data is protected; analytical, where people work on protected data only; and dev, where every change is built first. Every change goes through Git and CI. A data catalog (OpenMetadata) for owners, descriptions and lineage is being introduced. | Governance is a design constraint, not an afterthought. |
| **Orchestration** | Airflow, one Kubernetes pod per task. DAGs are **generated from YAML files**: one per source table, one per dbt model. A bad file is skipped and logged, so it cannot take the other DAGs down, but its DAG is missing without an error on screen. Image tags are read when a task starts and have no default. | The declaration is data and the generator is the only code. Time in a run is its data interval, not the wall clock. |
| **Runtime** | Every service is a Docker image: loader and dbt jobs, Airflow, the prediction API, Metabase, JupyterHub. Stateless services run on Kubernetes (Deployments, CronJobs, Jobs for one-off backfills); smaller hosts run Docker Compose. Stateful hosts (the warehouse, object storage) are virtual machines provisioned with Ansible, and nothing is edited on a host by hand. | A job is a pod that can be killed and rescheduled at any time: retries, idempotent writes and checkpoints are not optional. |
| **Delivery** | GitLab CI runs tests, linting and SQL checks on every merge request, builds and pushes images, and bumps an image tag in a deployment repository. Argo CD watches that repository and syncs the cluster to it (GitOps); rollback is a Git revert, or setting a job's image tag back. Secrets live outside Git and are injected at deploy time. | The Git history *is* the deployment history: what runs is what the repository says, so drift is visible and reversible. Rolling code back does not roll back the data it already wrote. |
| **Observability** | Prometheus scrapes metrics from services, Kubernetes and the warehouse; Grafana shows dashboards and fires alerts. Services send their logs to an OpenTelemetry Collector, the one place that masks sensitive values, and it writes them in batches to a warehouse table kept for a limited time; no service writes there itself. Pipeline health (row counts, lag, freshness, failed runs) is exported as metrics next to system health. | Data incidents and system incidents are read on the same screen; an alert should point at a run, a table and a trace. The Collector's queue is in memory: a long warehouse outage drops logs, never requests. |
| **Identity** | Authentik is the single sign-on provider (OIDC/SAML) in front of the human-facing tools: Metabase, JupyterHub, Airflow, Grafana, Argo CD, GitLab. Groups in Authentik map to roles in each tool; service accounts are separate from people. | Who can see which layer is decided in one place; offboarding is one switch. |

## Typical entities

Customers, accounts, cards, transactions (postings), loans and loan requests, transfers between accounts, merchants and spending categories. Customers and accounts are many-to-many (joint accounts, business accounts with several signatories); cards and transactions each belong to one account.

## How the team works

The management and leadership books are tied to the same composite team, not to the platform's machines.

| Part | What it is | What matters for the books |
|---|---|---|
| **People** | A small data team inside a product company: a lead, a few data and analytics engineers, analysts, one platform-minded engineer who owns the runtime. Stakeholders are product, finance and risk teams who consume dashboards and models. | Most work is requested by other teams; priorities compete, and "data is wrong" arrives as an interrupt. |
| **Flow of work** | Issues and merge requests in GitLab; every change is reviewed; small batches merged often; a short planning rhythm with a visible board. | Review, small changes and CI are the team's main quality and knowledge-sharing tools. |
| **Running it** | An on-call rota answers Grafana alerts for failed or late pipelines and stale dashboards; incidents get a blameless written review with follow-up issues. | Operational load is visible in alerts and incident reviews, so it can be measured and planned for. |
| **Measuring it** | Delivery is read from GitLab (lead time of merge requests, deploy frequency through Argo CD, change failure rate from rollbacks) and from data health (freshness, failed runs, data incidents). | Numbers describe the system of work, never individual performance. |

<p align="center">
  <img src="./assets/header.svg" alt="Akash Kore: Senior Software Engineer, Java backends and governed AI agent platforms" width="100%" />
</p>

<p align="center">
  <a href="https://akashkore.in"><img src="https://img.shields.io/badge/Portfolio-akashkore.in-0f766e?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/akash-kore-/"><img src="https://img.shields.io/badge/LinkedIn-akash--kore-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:akashkore5@gmail.com"><img src="https://img.shields.io/badge/Email-akashkore5%40gmail.com-334155?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <img src="https://komarev.com/ghpvc/?username=akashkore5&label=Profile%20views&color=0f766e&style=for-the-badge" alt="Profile views" />
</p>

---

### About me

I'm a **Senior Software Engineer at Zaggle** in Pune with **4+ years** of Java backend experience. I hold a B.Tech in Computer Science from **NIT Nagpur**.

I build high-throughput fintech backends in **Java 21 / Vert.x / Spring Boot** on **AWS ECS** and **GCP Cloud Run**. Most of my recent work is a multi-tenant billing engine and the governed AI agent platform that runs on top of it. I care most about concurrency, idempotency, and keeping latency and cost under control.

```java
record Engineer(String name, String role, String base, List<String> focus) {}

var me = new Engineer(
    "Akash Kore",
    "Senior Software Engineer @ Zaggle",
    "Pune, India",
    List.of("Distributed systems", "Event-driven microservices",
            "Governed AI agents", "Cost & latency engineering")
);
```

### What I've built

| | Highlight |
|---|---|
| 🧾 **Enterprise billing engine** | Primary author of a Java 21 / Vert.x 5 / Hibernate 7 multi-tenant platform (~130k LOC, 58-table PostgreSQL schema). It covers contracts, a 7-model pricing engine, GST invoicing, payments and settlement. Ingest sustains **10k+ RPS** using Kafka, a transactional outbox, DLQs and a Redis idempotency ledger. |
| 🤖 **Governed AI agent platform** | Multi-agent runtime with a single AI gate (kill switch, RBAC, autonomy ceiling, token and spend caps), a supervisor with an intent router, and a tool gateway where writes are **propose-then-approve**. |
| 🔎 **RAG, evals & cost control** | Hybrid retrieval (pgvector HNSW + full-text search, Reciprocal Rank Fusion), versioned prompts, Redis result cache, a spend ledger, a 90-day audit trail and a deterministic eval harness on **Gemini** and **Claude**. |
| 📄 **LLM invoice & KYC extraction** | Vertex AI Gemini pipeline for invoice OCR, KYC and 3-way PO/GRN/invoice matching. It automates **10,000+ invoices a month** with ~85% less manual work. |
| ⚙️ **Reliability & performance** | Cut core query latency **35% at 99.9% uptime**, shrank a 3.48M-row table from 1.1 GiB to tens of MiB, and moved archival to S3 Parquet + Athena at ~100x lower cost per GB than RDS. |
| 📦 **Platform SDK** | Zero-dependency Java SDK (one jar for JDK 8–25, HMAC-signed ingest, idempotent retries) used across **8 Zaggle products**. |

### Tech stack

<p>
  <img src="https://skillicons.dev/icons?i=java,spring,python,postgres,mysql,mongodb,redis,kafka,rabbitmq&perline=9" alt="Languages, frameworks and data stores" />
  <br />
  <img src="https://skillicons.dev/icons?i=aws,gcp,docker,gitlab,grafana,prometheus,linux,git&perline=9" alt="Cloud, DevOps and observability" />
</p>

- **Backend:** Java (8 → 21, virtual threads), Vert.x, Spring Boot, Hibernate/JPA, RxJava, REST and SDK design, event-driven architecture, outbox pattern, circuit breakers, multi-tenancy, SAML 2.0 SSO, JWT
- **AI:** multi-agent orchestration, tool gateways with action approval, RAG (pgvector), prompt versioning, eval harnesses, Vertex AI Gemini, Anthropic Claude, Spring AI, LangGraph4j, MCP
- **Cloud & data:** AWS (ECS, ECR, S3, RDS, Lambda, Athena), GCP (Cloud Run, Vertex AI), PostgreSQL, Redis (Redisson, Streams, Lua), Kafka, RabbitMQ, Cassandra
- **Quality:** JUnit 5, jqwik, Playwright + axe-core, SonarQube, JaCoCo, Grafana Loki

### Experience

- **Zaggle** · Senior Software Engineer, Java Backend · *Jul 2024 – present* · Pune
- **MindTeck Technology** · Software Engineer · *Aug 2023 – Jun 2024* · Warehouse management backend (Java 11, Spring, Hibernate), +30% throughput
- **NetCracker Technology** · Software Engineer · *Sep 2022 – Jul 2023* · Telecom online charging system: Balance Transfer plugin handling millions of transactions

### GitHub activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/akashkore5/akashkore5/output/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/akashkore5/akashkore5/output/stats-light.svg" />
    <img src="https://raw.githubusercontent.com/akashkore5/akashkore5/output/stats-dark.svg" alt="Contribution stats: contributions in the last 12 months, all time, active days and longest streak" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/akashkore5/akashkore5/output/snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/akashkore5/akashkore5/output/snake-light.svg" />
    <img src="https://raw.githubusercontent.com/akashkore5/akashkore5/output/snake-dark.svg" alt="Animated snake eating the contribution graph" width="100%" />
  </picture>
</p>

<p align="center"><sub>Includes private work. Refreshed daily by a GitHub Action in this repo.</sub></p>

### Outside work

I learn by building on weekends. Two of my hobby projects are [KhetiSetu](https://khetisetu.com), an AI farming assistant built with Spring Boot and LangGraph4j, and [DevExCode](https://devexcode.com), a practice platform for developers.

---

<p align="center"><sub>Most of my professional work lives in private company repositories. Happy to talk through any of it: <a href="https://www.linkedin.com/in/akash-kore-/">LinkedIn</a> · <a href="https://akashkore.in">akashkore.in</a></sub></p>

<div align="center">

<img src="./assets/hero-banner.svg?v=2" alt="Enrique Rodrigues Martel — Senior Data & AI Engineer | Neo4j Certified Professional | Founder @ RAEVAN" width="100%" />

<br />

[![LinkedIn](https://img.shields.io/badge/LinkedIn-in%2Fmartelr-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/martelr)
[![Neo4j Certified](https://img.shields.io/badge/Neo4j_Certified_Professional-Verified_12f017cd-018BFF?style=for-the-badge&logo=neo4j&logoColor=white)](https://graphacademy.neo4j.com/c/12f017cd-fe07-46b6-a967-66e8eee8a8cf/)
[![RAEVAN Tech Group](https://img.shields.io/badge/RAEVAN_Tech_Group-raevan.com.br-06B6D4?style=for-the-badge&logo=vercel&logoColor=white)](https://raevan.com.br)
[![GraphAcademy Profile](https://img.shields.io/badge/GraphAcademy-Public_Profile-0A6ED1?style=for-the-badge&logo=neo4j&logoColor=white)](https://graphacademy.neo4j.com/u/8489bd45-50cf-4c95-8355-aea373c6e359/)
[![Email](https://img.shields.io/badge/Contato-martel.r%40outlook.com-1E293B?style=for-the-badge&logo=microsoftoutlook&logoColor=white)](mailto:martel.r@outlook.com)

</div>

---

## Perfil Executivo

Sou **Engenheiro de Computação** com pós-graduação em **Business Intelligence, Big Data e Inteligência Artificial**, atuando como **Senior Data Engineer na Keyrus** (alocado em ambiente enterprise de grande porte na **SulAmérica**) e como **Founder & Principal Architect no [RAEVAN Tech Group](https://raevan.com.br)**.

Minha trajetória combina **Engenharia de Dados Corporativa em Larga Escala** — orquestração de pipelines ETL/ELT críticos com **Apache Airflow, Informatica Cloud (IICS), PySpark e Google BigQuery**, **Master Data Management (MDM)**, **Engenharia de Grafos (Neo4j Certified Professional)** e **Governança de Dados (LGPD/DPO)** — com a construção ponta a ponta de **Agentes Autônomos de IA (GraphRAG)** e **Produtos SaaS Multiplataforma** (Web, Mobile Nativo Android/iOS, Desktop Hardware e Smart IoT).

<div align="center">
  <a href="https://graphacademy.neo4j.com/c/12f017cd-fe07-46b6-a967-66e8eee8a8cf/">
    <img src="./assets/credentials-and-telemetry.svg?v=2" alt="Certificações Verificadas e Telemetria GitHub" width="100%" />
  </a>
</div>

---

## Destaque de Certificação & Showcase: Neo4j Graph Engineering

> **Credencial Oficial Verificável:** [**Neo4j Certified Professional** — Emitida pela Neo4j GraphAcademy](https://graphacademy.neo4j.com/c/12f017cd-fe07-46b6-a967-66e8eee8a8cf/) (`ID: 12f017cd-fe07-46b6-a967-66e8eee8a8cf`)

Para demonstrar na prática a aplicação de **Bancos de Dados em Grafos (Neo4j 5, Cypher Avançado, Graph Data Science & Vector Indexes)** em cenários reais de **Seguros/Saúde, Governança de Dados e IA Generativa**, desenvolvi a arquitetura aberta de referência abaixo:

### [`Martel-R/projeto-neo4j` — Neo4j Graph Intelligence Platform](https://github.com/Martel-R/projeto-neo4j)
* **Master Data Management (MDM) & Entity Resolution:** Consolidação idempotente (`UNWIND $batch`, `CALL IN TRANSACTIONS`, constraints compostas e **GDS Weakly Connected Components**) unificando registros fragmentados entre CRM, ERP legado e canais digitais em `:GoldenCustomer`.
* **Detecção Multi-Hop de Anéis de Fraude & Smurfing:** Uso de **Neo4j 5 Quantified Path Patterns**, `shortestPath` e **GDS PageRank** para identificar conluio circular via PII compartilhado e fracionamento de sinistros abaixo da alçada manual.
* **Data Lineage & Governança LGPD (DPO):** Análise de *blast-radius* (`PostgreSQL -> Airflow 3 -> BigQuery -> Superset`) e detecção automática de fluxos de dados sensíveis não mascarados nas camadas `GOLD` e `BI_SERVING`.
* **Hybrid GraphRAG:** Busca vetorial nativa (`db.index.vector.queryNodes`) combinada com expansão topológica determinística de 2 saltos em Cypher + API REST em **FastAPI** e suíte **Pytest**.

---

## Verticais de Engenharia

<div align="center">
  <img src="./assets/engineering-pillars.svg" alt="Verticais de Engenharia: Data & Graph, Applied AI e Multi-Platform SaaS" width="100%" />
</div>

---

## Portfólio Selecionado (Repositórios Públicos em Destaque)

| Projeto | Domínio & Arquitetura | Stack Principal |
| :--- | :--- | :--- |
| **[`projeto-neo4j`](https://github.com/Martel-R/projeto-neo4j)** | **Enterprise Graph Intelligence:** MDM Entity Resolution, Multi-Hop Fraud Rings, Linhagem LGPD/DPO & Hybrid GraphRAG evidenciando a certificação *Neo4j Certified Professional*. | `Neo4j 5` `Cypher` `GDS` `Python` `FastAPI` `Pytest` |
| **[`DataPilot`](https://github.com/Martel-R/DataPilot)** | **Conversational Data & Lakehouse Platform:** Pipeline ETL distribuído em camadas Bronze/Gold (ACID) com API multitenant autenticada via JWT para análise conversacional assistida por IA. | `Apache Airflow` `Apache Spark` `Delta Lake` `MinIO` `FastAPI` |
| **[`airflow_datalake`](https://github.com/Martel-R/airflow_datalake)** | **Containerized Airflow 3.3 Production Pipelines:** Orquestração automatizada com extração documental (PyMuPDF/Tesseract OCR), classificação inteligente com Gemini SDK e deploy contínuo via GitHub Actions. | `Apache Airflow 3` `Python` `PostgreSQL` `Docker` `GitHub Actions` |
| **[`raevan_portal`](https://github.com/Martel-R/raevan_portal)** | **RAEVAN Tech Group Hub ([raevan.com.br](https://raevan.com.br)):** Portal institucional das divisões *Rextor AI & Data*, *RAEVAN Systems* e *RAEVAN Smart Spaces* com arquitetura Bento Grid e renderização interativa. | `Next.js` `TypeScript` `Tailwind CSS` `Framer Motion` |
| **[`treinoria_ios`](https://github.com/Martel-R/treinoria_ios)** & **[`treinoria_android`](https://github.com/Martel-R/treinoria_android)** | **TreinorIA PRO Mobile Ecosystem:** Aplicativos nativos iOS e Android integrados ao schema dedicado `gym` no Supabase com autenticação JWT customizada, biometria, Health Connect, câmera IA biomecânica e Coach IA em tempo real. | `SwiftUI` `Kotlin` `Jetpack Compose` `Supabase` `PLpgSQL` |
| **[`familia_os_ai`](https://github.com/Martel-R/familia_os_ai)** • **[`web`](https://github.com/Martel-R/familia_os_web)** • **[`android`](https://github.com/Martel-R/familia_os_android)** • **[`backend`](https://github.com/Martel-R/familia_os_backend)** | **Ecossistema Multiplataforma Integrado:** Microsserviço IA com OCR de cupons fiscais e Text-to-SQL conversacional, dashboard Web Next.js 15, app Android Clean Architecture e schema dedicado PostgreSQL/Supabase. | `FastAPI` `LangChain` `Next.js 15` `Kotlin` `PostgreSQL` |
| **[`passflow-desktop-totem`](https://github.com/Martel-R/passflow-desktop-totem)** | **Hardware Kiosk & Thermal Printing Engine:** Terminal touch-screen portátil de autoatendimento com pareamento dinâmico via PIN, fila virtual por QR Code e impressão térmica gráfica silenciosa (80mm/58mm). | `C#` `.NET 8 WPF` `ESC/POS` `REST API` |

---

## Matriz Tecnológica

### Data Engineering, Graph & Cloud Warehousing
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Neo4j](https://img.shields.io/badge/Neo4j_5_%26_Cypher-018BFF?style=flat-square&logo=neo4j&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache_Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark_%2F_PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white)
![Google BigQuery](https://img.shields.io/badge/Google_BigQuery-4285F4?style=flat-square&logo=googlebigquery&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-00ADD8?style=flat-square&logo=databricks&logoColor=white)
![Informatica Cloud](https://img.shields.io/badge/Informatica_Cloud_(IICS)-FF4D00?style=flat-square&logo=informatica&logoColor=white)
![Apache Superset](https://img.shields.io/badge/Apache_Superset-20A7C9?style=flat-square&logo=apachesuperset&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL_%26_PLpgSQL-336791?style=flat-square&logo=postgresql&logoColor=white)
![Google Cloud](https://img.shields.io/badge/GCP-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)

### Artificial Intelligence & Backend Microservices
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain_%26_GraphRAG-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LLMs](https://img.shields.io/badge/Autonomous_AI_Agents-7C3AED?style=flat-square)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=flat-square&logo=supabase&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

### Full-Stack, Native Mobile, Desktop & Smart Spaces
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js_15-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin_%2F_Jetpack_Compose-7F52FF?style=flat-square&logo=kotlin&logoColor=white)
![Swift](https://img.shields.io/badge/Swift_%2F_SwiftUI-F05138?style=flat-square&logo=swift&logoColor=white)
![.NET 8](https://img.shields.io/badge/C%23_%2F_.NET_8_WPF-512BD4?style=flat-square&logo=dotnet&logoColor=white)
![Home Assistant](https://img.shields.io/badge/Home_Assistant_%2F_MQTT_%2F_Zigbee-18BCF2?style=flat-square&logo=homeassistant&logoColor=white)

---

<div align="center">
  <sub><b>Enrique Rodrigues Martel</b> • Senior Data & AI Engineer • <a href="https://www.linkedin.com/in/martelr">LinkedIn</a> • <a href="https://graphacademy.neo4j.com/c/12f017cd-fe07-46b6-a967-66e8eee8a8cf/">Neo4j Certified Professional</a> • <a href="https://raevan.com.br">RAEVAN Tech Group</a></sub>
</div>

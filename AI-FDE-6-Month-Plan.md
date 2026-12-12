# AI Forward Deployed Engineer: 6-Month Plan

> **Your profile.** You're a **Senior Software Test Engineer at Cisco**, leading the test team for StackWise Virtual (SVL / next-gen SVL) on the Catalyst 9400, with junior engineers reporting to you. Your experience:
> - Writing programmability test frameworks; testing NETCONF/YANG XPaths.
> - Meraki API automation, platform feature testing, Ixia traffic generators.
> - Python. You've built MCP servers, a tracker dashboard and a guideline script for your team, and experimented with AI agents.
>
> You haven't shipped production LLM apps or deployed web services to the cloud, and you haven't been in front of external customers. You're targeting the **US, Canada, remote roles, and well-paid Middle East roles**. Still assumed: **15 hrs/week**, **$50/month**, based in **Toronto**.
>
> **What changed because of your answers:**
> - A positioning section: you're a test lead, and that is an advantage for FDE roles.
> - **Capstone: Option B (your choice)**, ideally run for a networking-related open-source project. Option D, a networking copilot, is kept as an alternative.
> - Faster evals work, earlier coding-interview prep and more production-backend practice.
> - Networking and telecom companies added to the targets.
> - Resume advice for moving from test engineering to FDE.
>
> **Knowledge freshness.** My knowledge runs to mid-2026. Anything marked **⚠ Verify** changes fast (model names, SDKs, pricing, interview formats, which companies are hiring FDEs). Check those items against current sources before you rely on them.

---

## 1. Role Breakdown

### What an AI FDE actually does

An FDE is an engineer who **owns a customer's outcome end to end**. You sit with the customer, work out what they actually need, build it on their data and in their environment, and stay until it works in production. Then you feed what you learned back to the product team.

**A typical week looks like this:**

| Share of time | Activity | Concrete example |
|---|---|---|
| ~40% | Building | Writing the retrieval pipeline over the client's SharePoint, or a tool-calling agent that files tickets in their ServiceNow |
| ~15% | Evals and debugging | "Accuracy dropped to 71% on Tuesday's batch." Then you trace it to a new PDF template the client's vendor started sending |
| ~15% | Customer communication | Discovery calls, weekly status updates, demos to a VP, saying "no, not in this phase" |
| ~10% | Integration and IT | SSO, network allow-lists, data-access approvals, security questionnaires |
| ~10% | Scoping and writing | Turning "we want AI for claims" into a two-page spec with success metrics |
| ~10% | Product feedback | "Three customers needed the same connector, so here's an internal RFC to build it into the platform" |

Travel or on-site time is common (roughly 10–30%, depending on the company).

### How the FDE role compares with similar roles

| Role | Main output | Code in production? | Customer-facing? | Success metric |
|---|---|---|---|---|
| **Software Engineer (SWE)** | Product features for many users | Yes, in the company's own codebase | Rarely | Shipped features, reliability |
| **ML Engineer** | Trained or tuned models, ML pipelines | Yes, model-centric | Rarely | Model quality, training and serving efficiency |
| **Solutions Engineer (Sales Engineer)** | Demos, proofs of concept and technical answers before the sale | Mostly demos and PoCs | Heavily, before the sale | Deals closed |
| **Solutions Architect** | Reference architectures and design guidance | Little: they design, others build | Heavily, before and after the sale | Customer adoption, sound designs |
| **AI FDE** | **A working, deployed solution for one specific customer** | **Yes, often in the customer's environment** | **Heavily, throughout the engagement** | **The customer's business metric moves; the deployment expands** |

**In short:** an FDE combines a Solutions Engineer's people skills with a SWE's obligation to ship. At an AI company, almost all of the technical work is LLM application engineering (prompts, tools, retrieval, evals). Training models is rare.

### Skills hiring managers look for, ranked

1. **Shipping working software fast when the problem is vague.** This is the core of the job. Can you go from a fuzzy problem to something deployed in days?
2. **LLM application engineering.** That means prompting, context engineering, tool use, structured outputs, RAG and agents, plus knowing *why* something fails.
3. **Evaluation discipline.** You need to prove a system works, and how well, with numbers. This is the most common gap, so getting it right is a big differentiator.
4. **Customer communication.** Discovery, scoping, explaining tradeoffs to people who aren't technical, and pushing back politely.
5. **Debugging in unfamiliar systems.** You'll work in someone else's codebase, cloud, data and access controls.
6. **Product judgment.** Knowing what *not* to build. Picking the 80% solution.
7. **Production basics.** Deployment, observability, cost and latency, security and PII.
8. **Enterprise integration awareness.** SSO, connectors, data governance, procurement realities.
9. **Writing.** Specs, status updates and post-mortems. Underrated, and often tested in interviews.

### Your positioning: test lead → "evals-first FDE with networking depth"

**Strengths you already have, mapped to the ranked list above:**

| Your experience | FDE skill it proves | How to say it |
|---|---|---|
| Leading SVL test strategy, test plans, release sign-off | **#3 Evals.** An eval set is a test plan for a system that doesn't behave the same way every time | "I've spent years deciding whether complex systems are ready to ship. Evals are the same discipline applied to LLMs." |
| Programmability frameworks, NETCONF/YANG XPaths, Meraki API automation | **#5 Debugging unfamiliar systems**, API integration, structured data | "I automate against vendor APIs and data models for a living." |
| Ixia traffic generation, platform testing | Load and failure testing, edge cases | Use it in latency and scale questions |
| Leading juniors, working with dev teams, triaging bugs | **#4 Stakeholder communication**, prioritizing under ambiguity | Behavioral stories |
| MCP servers, team dashboard, agent experiments | **#2 LLM engineering** (early), **#1 shipping tools people use** | "I built tools my team adopted." Get adoption numbers |
| Networking domain (switching, HA, telemetry) | A domain most FDE candidates don't have | Enterprise networking, telcos, data centers and Gulf infrastructure clients all need this |

**Gaps that will be probed, and where the plan closes them:**
- **"Can a test engineer write production software?"** This is the biggest risk. You close it with *deployed* services that have tests, CI, auth and observability (months 1, 3 and 4) and with earlier coding-interview prep (from month 2).
- **Cloud and web backend:** FastAPI, Docker, Cloud Run, Postgres (months 1–4).
- **RAG and retrieval:** month 2.
- **External customers:** your capstone client plus the role-play practice (months 3–6).

Treat the Cisco job as a source of material too. If you can get approval to build an internal AI tool, such as an assistant that triages test failures and syslogs for your team, it becomes your strongest FDE story: real users, a real stakeholder (your manager), adoption metrics. **Use only company-approved AI tools and never put Cisco-internal data, configs or code in a public repo.** Describe the internal work only in general terms on your resume.

---

## 2. Concept Map

Depth levels:
- **A** = Awareness: you can explain it and know when to use it.
- **W** = Working knowledge: you've built with it and can debug it.
- **E** = Expert: you can teach it, make design calls under pressure and defend tradeoffs.

### Foundations (mostly a refresher for you)

| Topic | Why it matters for an FDE | Depth |
|---|---|---|
| Python (async, typing, packaging) | Almost every LLM SDK and data pipeline is in Python | **E** (you have this) |
| REST APIs, FastAPI, webhooks | Every integration is an API | **E** (you have this) |
| SQL and Postgres | Client data lives in databases, and pgvector lets you skip a separate vector database | **E** (you have this) |
| Git, Linux, shell | You'll debug on client machines and VMs | **W** |
| Docker | It's how you ship into any customer environment | **W** |
| A light frontend (Streamlit, or Next.js basics) | Demos win deals, and a CLI doesn't impress a VP | **W** (Streamlit) / **A** (React) |

### LLM engineering

| Topic | Why it matters | Depth |
|---|---|---|
| Prompting (system prompts, examples, XML/structured prompts, chain-of-thought) | It's the cheapest lever, and the first thing to try on any problem | **E** |
| Context engineering (what goes in the window, ordering, compaction, caching) | Most production failures are context failures, not model failures | **E** |
| Tool use / function calling | Everything an agent does goes through tools | **E** |
| Structured outputs (JSON schema, Pydantic validation, retries) | Enterprise systems need parseable output | **E** |
| Model selection and tradeoffs (cost, latency, capability, context length) | Customers will ask "why not the cheaper model?" | **W** |
| Prompt caching and batching | Cuts cost by large factors at enterprise volume | **W** |
| Fine-tuning | Rarely the answer for FDE work, but you need to say *why* | **A** |

### Retrieval

| Topic | Why it matters | Depth |
|---|---|---|
| Embeddings and vector search | The core of RAG | **W** |
| Chunking strategies (structure-aware, contextual chunking) | The biggest quality lever in most RAG systems | **E** |
| Hybrid search (BM25 + vectors) | Pure vector search misses IDs, codes and names, which enterprise data is full of | **W** |
| Reranking | A cheap, large precision gain | **W** |
| Document parsing (PDFs, tables, scans, OCR) | Messy client documents are the real job | **W** |
| Vector databases (pgvector, plus awareness of Pinecone, Weaviate, Qdrant) | Clients will have opinions about which one to use | **W** (pgvector) / **A** (others) |
| Metadata filtering and access control in retrieval | Users must never see documents they lack permission for | **W** |

### Agents

| Topic | Why it matters | Depth |
|---|---|---|
| The agent loop (model → tool → observe → repeat) | You should be able to build one from scratch in 30 minutes; this is a common interview task | **E** |
| Workflows vs agents (when *not* to use an agent) | Most client problems are better solved by a deterministic workflow with LLM steps | **E** |
| MCP (Model Context Protocol): servers, clients, tools/resources | The emerging standard way to connect models to enterprise systems | **W** |
| Agent SDKs and frameworks (Claude Agent SDK, OpenAI Agents SDK, LangGraph) | Clients use them, so know them, but don't depend on them | **A**–**W** ⚠ Verify current versions |
| Guardrails (input/output filtering, permission scopes, human-in-the-loop) | Enterprises won't let an agent act without them | **W** |
| Prompt injection and tool-permission security | It's the top security question you'll be asked | **W** |

### Evaluation

| Topic | Why it matters | Depth |
|---|---|---|
| Building eval sets (golden sets from real data, edge cases, adversarial cases) | Without evals you're guessing, and so is the client | **E** |
| Error analysis (reading traces, categorizing failures) | It's how you find what to fix | **E** |
| LLM-as-judge (rubrics, calibrating against human labels, bias) | It's the only way to grade open-ended output at scale | **W**–**E** |
| Retrieval metrics (recall@k, MRR) and answer-faithfulness metrics | Lets you separate "retrieval failed" from "generation failed" | **W** |
| Regression testing in CI | Prompt changes break things silently | **W** |
| Measuring hallucination (citation checking, grounding checks) | It's the client's #1 fear | **W** |
| Online metrics (deflection rate, time saved, thumbs-up/down) | This is how the business case gets proven | **W** |

### Production

| Topic | Why it matters | Depth |
|---|---|---|
| Cloud deployment (one cloud deeply; GCP Cloud Run or AWS ECS/Lambda) | You have to ship, and you should know at least one cloud well | **W** |
| Awareness of all three clouds' AI platforms (Bedrock, Vertex AI, Azure AI Foundry) | Enterprises often require models served through their own cloud | **A** ⚠ Verify product names |
| Observability and tracing (Langfuse, OpenTelemetry, LangSmith) | You can't debug an agent without traces | **W** |
| Latency and cost tuning (streaming, caching, model routing, parallel tool calls) | Clients complain about both | **W** |
| Security: secrets, least privilege, OWASP Top 10 for LLM Applications | Security review blocks deployments | **W** |
| PII handling (detection and redaction with Presidio, data residency) | Regulated clients won't let you start without it | **W** |
| Rate limits, retries, fallbacks | Production LLM APIs fail | **W** |

### Enterprise integration

| Topic | Why it matters | Depth |
|---|---|---|
| SSO and auth (OAuth 2.0, OIDC; awareness of SAML) | "Can it use our Okta/Entra ID?" comes up in every engagement | **W** (OAuth/OIDC) / **A** (SAML) |
| Data connectors (Google Drive, SharePoint/Graph API, Salesforce, Slack, Jira) | Every engagement starts with "the data is in X" | **W** for 1–2 / **A** for the rest |
| Messy data (scanned PDFs, inconsistent schemas, duplicates, stale documents) | It's 50% of the real work | **E** |
| Data governance (permissions, retention, audit logs) | Procurement and security teams will ask about it | **A** |
| VPCs, private networking, on-prem constraints | "The data can't leave our cloud" is a common requirement | **A** |

### Customer skills

| Topic | Why it matters | Depth |
|---|---|---|
| Discovery calls (asking about past behavior, not hypotheticals) | The stated problem is rarely the real problem | **E** |
| Scoping (phases, success metrics, explicit out-of-scope lists) | Unscoped engagements fail | **E** |
| Requirements → specs | The handoff from conversation to code | **E** |
| Demos (a story, not a feature tour) | Demos win buy-in for the next phase | **W**–**E** |
| Stakeholder communication (execs vs end users vs IT/security) | Each group cares about different things | **W** |
| Handling ambiguity and pushback | Conversations like "the CEO saw a demo of X and wants it by Friday" | **W**–**E** |
| Writing (status updates, post-mortems, one-page proposals) | It's how trust scales | **W** |

---

## 3. Month-by-Month Roadmap

**Budget plan (~$50/month):** about $20–25 on LLM API credits (use the small, cheap models while developing, prompt caching, and the free tier on your eval runs where available). About $5–10 on cloud (GCP Cloud Run's free tier covers small demos; AWS moved to a credit-based free tier in 2025, ⚠ Verify current terms). The rest goes on one-time purchases, mainly two books in months 1–2 (~$80 total; spread the cost if needed). Tooling costs nothing: Langfuse (self-hosted or free cloud tier), Postgres+pgvector, Streamlit, GitHub, Loom.

### Overview

| Month | Theme | Mini-project | Capstone milestone |
|---|---|---|---|
| 1 | LLM engineering fundamentals + Docker/cloud basics | Messy-document extraction API | Read the 3 capstone options |
| 2 | Retrieval + evaluation | RAG with an eval harness over messy docs | Choose a capstone; gather data |
| 3 | Agents, MCP, production deployment | MCP-powered agent deployed with tracing | Client brief, discovery, spec, architecture |
| 4 | Enterprise integration + customer skills; capstone build | (The capstone is the project) | v1 end to end, deployed |
| 5 | Capstone evals and hardening; interview prep starts | (Capstone) | Eval report, v2, demo video, deck |
| 6 | Interview prep, applications, speed builds | Two 48-hour "speed builds" | Polish; present it in interviews |

---

### Month 1: LLM Engineering Fundamentals

**Learning objectives**
- Call LLM APIs fluently: messages, system prompts, streaming, tool use, structured outputs.
- Build a tool-calling loop from scratch, without a framework.
- Write prompts that are robust across a varied set of inputs, and measure that with a small eval.
- Containerize a FastAPI app and deploy it to one cloud.

**Resources**

| Resource | Cost | Why this one |
|---|---|---|
| **Anthropic Courses** (GitHub: `anthropics/courses`): API fundamentals, the prompt engineering interactive tutorial, real-world prompting, tool use | Free | Hands-on Jupyter notebooks; the most practical prompting curriculum available |
| **Anthropic Academy** (anthropic.skilljar.com): API and MCP courses | Free | Structured; certificates are a minor resume signal ⚠ Verify the course list |
| **Anthropic engineering blog posts:** "Building effective agents" and "Effective context engineering for AI agents" | Free | The clearest mental models for workflows vs agents and for context |
| **OpenAI Cookbook** (structured outputs and function-calling sections) | Free | Teaches you the second major API; FDEs need to be vendor-fluent |
| **Docker "Get started" guide** and **GCP Cloud Run quickstart** | Free | Covers your stated cloud gap with the lowest-friction path |
| **MIT "Missing Semester"** (shell, git, debugging lectures only) | Free | Fills any gaps in Linux and git |
| **Chip Huyen, *AI Engineering*** (O'Reilly, 2025) | ~$45–60, one-time | The best single book for this field; read chapters 1–5 this month |

**For you specifically:** write this mini-project to production-backend standards, not as a test script, because this is the gap interviewers will probe. Use a proper package layout, type hints, pytest unit tests, structured logging, config through environment variables, a Dockerfile, and a GitHub Actions workflow that runs lint, tests and evals. You already know how to test; the new habit is building the service that gets tested.

**Mini-project: "Invoice and contract extractor"**
- Collect 30–50 messy real-world documents: public invoices, scanned receipts and contracts (try SEC EDGAR exhibits, or public procurement documents). Include ugly ones: scans, tables, multiple languages.
- Build a FastAPI endpoint that accepts a PDF or image and returns validated JSON (Pydantic) with confidence flags. When validation fails, it retries with the error fed back to the model.
- Hand-label 30 documents and write an eval script that reports field-level accuracy. Try 3 prompt or model variants and record the results in a table.
- Dockerize it and deploy it to Cloud Run.

**Definition of done**
- [ ] I can write a tool-calling agent loop from scratch in under 30 minutes, without looking anything up.
- [ ] The extractor is deployed at a public URL, behind an API key.
- [ ] My eval script prints per-field accuracy, and I improved it by at least 10 points through prompt or context changes.
- [ ] I can explain when to use structured outputs vs tool use vs plain JSON prompting.
- [ ] I can explain the cost difference between two model tiers for my workload, with numbers.
- [ ] I've written a 300-word LinkedIn or blog post: "What broke when I extracted data from 50 messy invoices."

**Weekly hours (15 hrs):** 5 learning · 8 building · 1 writing · 1 review and planning

---

### Month 2: Retrieval and Evaluation

**Learning objectives**
- Build RAG that holds up on messy, real documents.
- Separate retrieval failures from generation failures, using metrics.
- Run error analysis on traces and build an LLM-as-judge you've calibrated.

**Resources**

| Resource | Cost | Why this one |
|---|---|---|
| **Anthropic: "Introducing Contextual Retrieval"** (blog post + cookbook) | Free | A concrete, measurable chunking improvement, with code |
| **Hamel Husain's blog:** "Your AI Product Needs Evals," "Creating a LLM-as-a-Judge That Drives Business Results," and the field guide to evals | Free | The most practical evals writing anywhere; hiring managers know it |
| **Jason Liu's blog (jxnl.co)**, RAG posts ("Levels of complexity: RAG applications," "systematically improving RAG") | Free | Treats RAG as a product to improve, which is exactly the FDE mindset |
| **Eugene Yan: "Patterns for Building LLM-based Systems & Products"** | Free | Good overview of evals, guardrails and RAG patterns |
| **pgvector docs** + **Postgres full-text search docs** | Free | Hybrid search inside the database you already know |
| **Docling** (IBM) or **Unstructured** for parsing | Free (open source) | Real document parsing for PDFs and tables ⚠ Verify which is best today |
| *AI Engineering*, chapters 6–8 (RAG, agents, evals) | (already bought) | Theory behind what you're building |
| *(Optional, over budget)* Hamel & Shreya's "AI Evals" course on Maven | ~$hundreds ⚠ Verify | Only if an employer will pay; the free blog posts cover about 70% of it |

**For you specifically:**
- **Evals will come fast.** Spend the time you save on retrieval, which is new to you. Aim for expert depth on evals: read Hamel Husain's posts all the way through.
- **Start coding-interview prep now,** at 2 hrs/week (taken from the learning hours): NeetCode easies → mediums, in Python, timed. Interviewers will check harder whether a test engineer can solve algorithm problems, and a slow, steady start beats cramming in month 6.
- **Head start on the capstone:** use your shortlisted open-source project's docs as the corpus. They become the retrieval layer of your Option B capstone, and in week 4 you can start pulling its GitHub issues.

**Mini-project: "Policy Q&A with receipts"**
- Corpus: 200–500 messy public documents from one domain. Good choices: Government of Canada HR/benefits policies, a university's policy library, or Ontario insurance regulations. Include scanned PDFs, tables, superseded versions and near-duplicates.
- Pipeline: parse → structure-aware chunking → contextual chunk headers → hybrid search (BM25 + pgvector) → rerank (an open-source bge-reranker or a hosted rerank API) → an answer with **inline citations**, plus "I don't know" when the evidence is weak.
- **Eval harness:**
  - 75 questions in 3 buckets: simple lookup, multi-document synthesis, and unanswerable. Write them yourself from the documents.
  - Retrieval: recall@5 and MRR.
  - Generation: correctness and faithfulness from an LLM judge, which you calibrate against your own labels on 30 items (report the agreement rate).
  - Hallucination: % of claims without a supporting citation.
- An ablation table: vector-only, then +BM25, then +rerank, then +contextual chunks.

**Definition of done**
- [ ] I can say, with numbers, which component improved quality the most.
- [ ] My LLM judge agrees with my labels at least 85% of the time, and I can explain where it disagrees.
- [ ] The system correctly refuses at least 80% of the unanswerable questions.
- [ ] I've done error analysis on 50 failures, sorted into categories (parsing / chunking / retrieval / generation).
- [ ] Evals run with one command (`make eval`) and write a markdown report.
- [ ] I've written a post: "Ablation: what actually improved my RAG system."

**Weekly hours:** 4 learning · 9 building · 1 writing · 1 review. In week 4, spend 2 of those hours reading the capstone options and gathering data.

---

### Month 3: Agents, MCP and Production

**Learning objectives**
- Design agents that take *actions* safely: scoped tools, confirmation steps, audit logs.
- Build and use MCP servers.
- Deploy with observability, cost tracking, rate-limit handling and secrets management.
- Run discovery for the capstone and write a spec.

**Resources**

| Resource | Cost | Why this one |
|---|---|---|
| **modelcontextprotocol.io**: spec, Python SDK quickstarts (servers and clients) | Free | MCP is becoming the enterprise integration standard ⚠ Verify the spec version |
| **Claude Agent SDK docs** and **OpenAI Agents SDK docs** | Free | Learn the agent-harness patterns clients are adopting ⚠ Verify current APIs |
| **Anthropic: "Writing effective tools for agents"** | Free | Tool design is where most agent quality comes from |
| **LangGraph quickstart** (skim) | Free | Awareness only: clients use it and you'll inherit their code |
| **Langfuse docs** (tracing, scores, datasets) | Free (open source) | Open-source observability; self-host it on the cheap |
| **OWASP Top 10 for LLM Applications** (2025 edition) | Free | The vocabulary of security reviews |
| **Simon Willison's blog**, prompt injection tag | Free | The best ongoing coverage of real attacks |

**Mini-project: "Ops agent with MCP"**
- Build an MCP server over a Postgres database of fake orders and customers, plus a mock ticketing REST API. Expose 5–8 tools, some read-only and some write.
- Build an agent that resolves requests like *"Customer 4411 says their order never arrived; check status, issue a refund if eligible under policy, and update the ticket."*
- Guardrails:
  - Write tools need human approval above a dollar threshold.
  - Run a prompt-injection test: put a malicious instruction inside a ticket body and show that the agent doesn't follow it.
  - Every tool call is written to an audit log.
- Deploy it with Langfuse tracing and report cost and latency per task (p50/p95).
- Eval: 30 scenarios with expected end states. Measure task success rate and the rate of unsafe actions (target: 0).

**Adjusted for your MCP experience:** you've already built MCP servers, so skip the quickstarts. Spend the saved ~6 hours on what enterprise clients actually ask about:
- **Remote MCP servers:** the streamable HTTP transport, with OAuth authorization (the spec's auth flow, using Auth0 or Okta's free developer tier). "Can your MCP server use our SSO?" is a real deal-blocker question ⚠ Verify the current spec revision.
- **Per-user permissions in tools.** Tools act as the signed-in user, never as a shared admin account.
- **Tool-description quality as an eval target.** Measure how often the agent picks the right tool, then rewrite the tool descriptions and measure again.

**Capstone work (weeks 3–4):** choose a capstone (see section 4). Write the client brief, run a mock discovery call (role-play it with an LLM playing a difficult client; record yourself), and write the spec and architecture document.

**Definition of done**
- [ ] My MCP server works from at least 2 different clients (for example Claude Desktop/Code and my own agent).
- [ ] The deployed agent has traces, a cost-per-task number and p95 latency.
- [ ] The prompt-injection test passes, and I can explain my defense layers and their limits.
- [ ] I can whiteboard "workflow vs agent" for 3 example problems and defend each choice.
- [ ] The capstone spec is written: problem, users, success metrics, out of scope, architecture, risks.

**Weekly hours:** 4 learning · 8 building · 2 capstone discovery and spec · 1 review

---

### Month 4: Capstone Build, Enterprise Integration and Customer Skills

**Learning objectives**
- Ship capstone v1 end to end, deployed with real (or realistic) messy data.
- Implement OAuth/OIDC login, one real data connector and PII redaction.
- Practice discovery, scoping and demo storytelling.
- **Start networking** (see section 5).

**Resources**

| Resource | Cost | Why this one |
|---|---|---|
| **Rob Fitzpatrick, *The Mom Test*** | ~$15–20 | The best short book on asking customers questions that get honest answers; it maps directly onto discovery calls |
| **Palantir blog:** "A Day in the Life of a Palantir Forward Deployed Software Engineer" + the a16z essay on forward deployed engineers (2025) | Free | Shows how the companies that coined the role think about it ⚠ Verify links |
| **Auth0 or Okta developer docs:** OAuth 2.0 / OIDC flows | Free | SSO is asked about in every enterprise deal |
| **Microsoft Presidio** | Free (open source) | Standard PII detection and anonymization |
| **Google Drive API** or **Microsoft Graph (SharePoint) API** quickstart | Free | Build one real connector; SharePoint is the most common enterprise ask |
| **Streamlit docs**, or Next.js if you want more polish | Free | A demo UI is required |

**Capstone tasks:** ingestion with the connector → core pipeline → UI → SSO login → PII redaction → deploy → a first eval run (even a rough one).

**Customer-skills practice (2 hrs/week):**
- Weekly mock discovery call with a friend, or with an LLM playing a client persona.
- Write a one-page status update for your capstone "client" every Friday.
- Record one 5-minute demo and watch it back critically.

**Definition of done**
- [ ] Capstone v1 is deployed: a user can log in, ask or act, and get results from messy data.
- [ ] One real connector works (Drive or SharePoint), with incremental sync or at least re-sync.
- [ ] PII is redacted before anything reaches the LLM or the logs; I can show this.
- [ ] The first eval report exists, even if the numbers are bad.
- [ ] I've had 4 networking conversations with practicing FDEs or hiring managers.
- [ ] I can run a 30-minute discovery call that uncovers at least one hidden requirement.

**Weekly hours:** 2 learning · 9 capstone · 2 customer-skills practice · 2 networking and writing

---

### Month 5: Capstone Evals, Hardening and Presentation; Interview Prep Starts

**Learning objectives**
- Turn the capstone from "it works" into "here's proof it works": an eval report, regression tests in CI, cost and latency numbers.
- Package it like a real engagement deliverable: README, demo video, write-up, pitch deck.
- Start structured interview prep.

**Resources**

| Resource | Cost | Why this one |
|---|---|---|
| Your own Months 2–3 eval tooling + GitHub Actions | Free | Regression evals in CI are a strong signal to hiring managers |
| **"System Design Interview" framework** (any free summary) + the **"LLM app system design" practice set** in section 5 below | Free | Adapt classic system design to LLM apps |
| **NeetCode 150** (focus: arrays, hashing, strings, two pointers, BFS/DFS, heaps) | Free | FDE coding rounds are usually practical, but some still ask LeetCode-medium questions |
| **Pramp / interviewing.io peer mocks** | Free tier ⚠ Verify | Live mock practice |

**Capstone tasks:**
- Expand the eval set to 100+ cases; add CI regression evals; write an eval report with ablations.
- v2 improvements driven by error analysis. Write a "before/after" table.
- Measure cost per task, p50/p95 latency and the estimated monthly cost at the client's volume.
- Deliverables: README, 3–5 minute demo video, a 1,500-word write-up/case study, an 8–10 slide client pitch deck.

**Definition of done**
- [ ] The eval report has: dataset description, metrics, baseline vs final, failure taxonomy, known limitations.
- [ ] CI blocks a PR that drops eval scores by more than a threshold.
- [ ] Demo video and deck are done; I've presented the deck out loud to at least one person and gotten feedback.
- [ ] I've solved 40 NeetCode problems (mostly mediums) and done 3 mock system design sessions.
- [ ] I've written my story bank: 8 STAR stories (see section 5).
- [ ] I've sent the first 5–10 referral-backed applications (late in the month).

**Weekly hours:** 7 capstone · 4 interview prep · 2 networking/applications · 2 writing/presentation

---

### Month 6: Interview Readiness and Applications

**Learning objectives**
- Pass every stage of the loop: coding, LLM system design, customer role-play, behavioral.
- Show velocity: two 48-hour "speed builds."
- Run a disciplined application pipeline.

**Speed builds (each one weekend, ~10 hrs):** pick a company you're applying to. Build a small thing that solves a plausible problem for one of *their* customers, using *their* product or API. Example: a document-review prototype in a legal-AI company's style, or a tool built on a support-AI company's platform. Write a one-page README and a two-minute Loom video. Then attach it to your application or outreach message. This is the single highest-converting tactic for FDE roles.

**Definition of done (= readiness to interview)**
- [ ] I can build a working tool-calling or RAG app from scratch in 60–90 minutes, under observation.
- [ ] I've done 6+ mock interviews across all 4 round types; I pass most of them by my own rubric.
- [ ] 2 speed builds are shipped.
- [ ] I have 20–40 targeted applications out (with referrals for at least half), and interviews are in progress.

**Weekly hours:** 5 interview prep (mocks!) · 5 speed builds · 3 applications and networking · 2 capstone polish

---

## 4. Capstone Project Options

All three are framed as real engagements: a client with a business problem, messy data, a deployed solution and measured results.

### Option A: Insurance Claims Intake Copilot

**The client's words:** *"We're a mid-size Ontario auto insurer. Our adjusters spend about 40 minutes per new claim reading the first-notice-of-loss email, police reports, repair estimates and photos, then checking them against the policy wording. We'd like that to take 10 minutes. We can't send customer PII to a third party without redaction, and adjusters must be able to see where every recommendation came from."*

- **Data:** The Ontario Automobile Policy (OAP 1) wording is public; use it as the policy corpus. Generate 100–200 synthetic claims packets with an LLM, then *make them messy*: scanned and rotated PDFs, handwriting-style forms, inconsistent dates, missing fields, contradictory statements.
- **Architecture:** email/upload ingestion → Docling parsing + OCR → Presidio PII redaction → structured extraction (Pydantic) → RAG over the policy wording → coverage-analysis step with citations → a draft adjuster memo → human review UI (Streamlit) → audit log. Postgres+pgvector, FastAPI, Cloud Run, Langfuse, SSO via OIDC.
- **Evaluation:** extraction F1 per field; coverage-recommendation accuracy against labels (you label 60 claims); citation faithfulness; % PII leaked into prompts or logs (target 0); estimated time saved per claim; cost per claim.
- **Strengths:** a regulated domain, documents plus PII plus compliance. Very representative of enterprise FDE work.
- **Weaknesses:** synthetic data is less convincing than real data. Labeling coverage decisions takes domain thinking.

### Option B: Support Triage and Resolution Agent for a Real Open-Source Project ⭐ Your choice

**The client's words:** *"We maintain a popular open-source developer tool. We get about 300 GitHub issues and discussion posts a month; about half are duplicates, questions already answered in the docs, or missing reproduction info. Our maintainers burn out on triage. We want something that labels and routes issues, finds duplicates, drafts an answer with links to docs when the answer exists, and asks for missing info, without ever posting anything that's wrong."*

- **Data:** *Real* and messy. Pick an active OSS project with thousands of issues and decent docs: all of its GitHub issues and comments, discussions, docs, changelogs and release notes, via the GitHub API. Real duplicates, stale docs, version drift, people pasting stack traces. Historical maintainer labels and "closed as duplicate" links give you **free ground truth**.
- **Architecture:**
  - Ingestion: a GitHub connector with incremental sync via webhooks.
  - Indexing: docs and past resolved issues, using hybrid search and reranking.
  - Pipeline (deterministic workflow with LLM steps):
    1. Classify (bug/feature/question/docs) and route to an area label.
    2. Detect duplicates (embedding search + LLM verification).
    3. Check whether a repro or version is missing.
    4. Draft a cited answer.
  - An **MCP server** exposing issue-search and docs-search tools, so maintainers can query it from Claude/ChatGPT/IDE tools.
  - Human-in-the-loop: posting a draft requires a maintainer's 👍. Nothing is posted autonomously.
  - Infra: Postgres+pgvector, FastAPI, a GitHub App, Cloud Run, Langfuse.
  - A small dashboard: deflection, accuracy and cost.
- **Evaluation:**
  - Label accuracy vs maintainers' historical labels.
  - Duplicate detection precision and recall vs "closed as duplicate" links.
  - Answer correctness with an LLM judge calibrated to your labels, *plus* a blind review of 20 drafts by a real maintainer, if you can get one.
  - Projected maintainer hours saved per month; cost per issue.
  - A backtest: replay the last 3 months of issues and report what the system would have done.
- **Strengths:** real data, real ground truth, and **a chance at a real client.** Offer it to the maintainers. Even one maintainer saying "this was useful" is a more powerful interview story than any synthetic project.
- **Weaknesses:** it's a widely chosen domain (support bots), so the *eval rigor and backtest* are what make it stand out.

### Option C: Natural-Language Analytics Agent over a Messy Warehouse

**The client's words:** *"Our ops managers at a mid-size e-commerce company keep filing data requests: 'Which carriers were late most in Q3 for orders over $200 in Quebec?' Our two analysts are buried. We want ops to ask questions in plain English and get correct numbers with the SQL shown, without anyone seeing customer emails or phone numbers, and without anyone running a query that takes down the database."*

- **Data:** the **Olist Brazilian e-commerce dataset** (Kaggle, about 100k orders across 9 tables). Make it realistically ugly: cryptic column names (`ord_dlv_dt_2`), a deprecated table that looks correct but isn't, mixed currencies, nulls and a few duplicates.
- **Architecture:** a semantic layer (a YAML of business metrics and definitions) → schema and example-query retrieval → SQL generation → validation (read-only role, `EXPLAIN` cost check, row limits, a PII-column blocklist) → execute → answer + chart + SQL shown → feedback capture. Exposed as an MCP server and a Streamlit app.
- **Evaluation:** execution accuracy on 100 gold question/SQL pairs you write (tiered by difficulty); % of unsafe queries blocked; % of ambiguous questions where the agent asks a clarifying question instead of guessing; latency and cost.
- **Strengths:** plays straight to your SQL strength; text-to-SQL is a common enterprise request; correctness is objective, so evals are clean.
- **Weaknesses:** fewer document-handling and customer-communication elements; public datasets make the "messy data" partly artificial.

### Option D: Network Troubleshooting and Change-Safety Copilot (alternative; good as a later speed build)

**The client's words:** *"We're the network operations team at a regional ISP (or a hospital network, or a university). Our L1/L2 engineers escalate about 60% of incidents to two senior engineers, who are burning out. Most of those incidents turn out to be known patterns: an interface flapping, an OSPF or BGP neighbor down because of a config mismatch, an MTU problem, a bad change. We'd like a copilot that gathers evidence from the devices, finds the likely root cause, cites the evidence, and proposes a fix, without ever pushing a config change unless a human approves it. Our network is multi-vendor, and the documentation is half-outdated."*

- **Data, with automatic ground truth:**
  - **A lab built with containerlab** running open network operating systems (for example Nokia SR Linux and FRRouting, which are free) in a 6–10 node topology with OSPF/BGP, VLANs and a stretched L2 segment.
  - **Fault injection:** a script you write injects known faults: wrong OSPF area or timers, BGP ASN or password mismatch, MTU mismatch, interface shut, ACL blocking a protocol, a static route to nowhere, duplicate IP. **Every incident comes with a perfect label**, because you caused it. This is your test-engineering skill turned into an eval generator.
  - **Messy inputs:** syslog streams, `show` output, configs with outdated comments, and a deliberately stale runbook wiki.
  - **Cisco-flavored extra:** Cisco DevNet's free always-on and reservable sandboxes (IOS XE, Meraki) for a second vendor via NETCONF/RESTCONF and the Meraki API ⚠ Verify current sandbox availability.
  - **Hardware:** containerlab needs Linux. On your Mac, use a Linux VM such as OrbStack or UTM, or a small cloud VM. Check that the NOS images run on arm64 ⚠ Verify.
- **Architecture:**
  - **MCP servers** for device access: read-only `show` and NETCONF `get` tools, plus a separate, gated "propose config change" tool that writes only a diff for approval and never pushes it. Add a syslog search tool and a topology tool.
  - **RAG** over vendor docs, the runbooks and past incident write-ups.
  - **The agent:** gathers evidence, forms hypotheses, tests them with more read-only commands, then writes a root-cause report with a cited evidence chain and a proposed fix (a config diff + rollback plan).
  - **Safety:** an allow-list of read-only commands, an audit log, human approval for any change, and a test that tries prompt injection through device descriptions and syslog messages.
  - **The rest:** FastAPI + Postgres/pgvector, a Streamlit UI, Langfuse tracing, an SSO login, deployed on a cloud VM.
- **Evaluation (this is where you shine):**
  - **Root-cause accuracy** over 100+ injected incidents, sliced by fault type and difficulty (single fault, two simultaneous faults, misleading symptoms).
  - **Evidence quality:** % of cited evidence that actually supports the diagnosis.
  - **Unsafe actions:** proposed commands that aren't on the allow-list, or changes without approval. Target: 0.
  - **Cost:** commands run and tokens used per diagnosis, plus mean time to diagnosis vs a scripted baseline.
  - **Regression evals in CI:** a new prompt or model version must not drop accuracy on any fault category.
  - **Model comparison:** a hosted model vs an open-weight model running locally. Telcos, governments and Gulf clients care about this.
- **Your real client:** a network engineer outside Cisco (a former colleague, a contact at an ISP or university, someone from a network-engineering forum, Discord or a NANOG/TorIX-type community) who reviews the diagnoses and runs a 30-minute "discovery call" with you. The test-failure triage idea in section 1 is a second, internal, version if Cisco approves it.
- **Strengths:**
  - It's a domain where you're already an expert, so your discovery questions and evals will be sharp and credible.
  - Fault injection gives you unlimited labeled data at no cost.
  - Very few FDE candidates can do this, so it's memorable in interviews.
  - It maps directly onto telcos, ISPs, data centers, network vendors, and Gulf infrastructure and telecom clients.
- **Weaknesses:**
  - It's a narrower audience than support bots for generalist AI-app startups. Offset this by presenting it as "an agent acting safely on production infrastructure"; that framing transfers to any enterprise.
  - Lab setup on an arm64 Mac takes effort. Budget a weekend for it in month 3.
- **Confidentiality:** build it only from public software, your own lab and DevNet. Nothing from Cisco's internal tools, test plans, images or bug data.

### Milestones (applies to any option)

| When | Milestone |
|---|---|
| Month 2, week 4 | Choose; pull the data; skim 100 records to see how messy it is |
| Month 3, weeks 3–4 | Client brief, mock discovery call (recorded), spec, architecture, 30-case seed eval set |
| Month 4, weeks 1–2 | Ingestion + connector + core pipeline working locally |
| Month 4, weeks 3–4 | UI, SSO, PII handling, deployed v1, first eval report |
| Month 5, weeks 1–2 | 100+ case eval set, error analysis, v2, CI regression evals |
| Month 5, weeks 3–4 | README, demo video, write-up, deck; (Option B) maintainer feedback |
| Month 6 | Polish; use it as the centerpiece of every interview |

### How to present it

- **README (top to bottom):**
  1. One-sentence problem and result: *"Cuts maintainer triage time ~60% (backtest on 3 months of real issues)."*
  2. A 90-second GIF.
  3. Architecture diagram.
  4. Headline metrics table.
  5. How to run it (one command).
  6. Eval methodology.
  7. Known limitations.
  8. What I'd do in phase 2.
- **Demo video (3–5 minutes, Loom):** start with the client's pain, not the tech. Show one happy path, one failure being handled gracefully, and the eval dashboard. End with the business numbers.
- **Write-up (1,500 words, blog or LinkedIn):** structure it like a consulting case study. Situation → what we found in discovery → approach and tradeoffs → results → what didn't work → next steps. The "what didn't work" section is what makes it credible.
- **Client pitch deck (8–10 slides):**
  1. Problem in the client's words + cost of status quo
  2. What we found (discovery insights)
  3. Proposed solution (one diagram)
  4. Demo screenshots
  5. Results (eval table)
  6. Risks and mitigations (hallucination, PII, cost)
  7. Rollout plan (phases)
  8. Cost at scale
  9. Success metrics for phase 2
  10. Ask / next steps

### Decision: Option B (your choice)

**You chose Option B.** It works for generalist AI startups as well as AI labs, it uses real public data with ground truth built in, and the project's maintainers can become a real client.

**Keep your networking edge by choosing a networking-related open-source project as the "client".** Good candidates: NetBox, Nautobot, Netmiko, NAPALM, containerlab, FRRouting, Batfish, Ansible's network collections. Check that each has enough issue volume and recent triage activity ⚠ Verify. You'll ask better discovery questions, judge answer quality faster, and get a portfolio piece that appeals to both generalist and networking employers.

**Why Option D was the original recommendation (kept for reference; consider it for a month-6 speed build):**
1. **It turns your test-lead experience into your main advantage.** Fault injection plus sliced, regression-tested evals is exactly how you already think about test plans. Evals are the #3 hiring criterion and the most common gap among candidates. For you they're a strength.
2. **You have domain authority.** In interviews you can discuss network failure modes in depth, and that depth makes your claims about the system believable.
3. **It shows the skill enterprises worry about most:** an agent touching production systems *safely* (read-only tools, gated changes, audit logs, injection tests).
4. **It builds on what you've done:** MCP servers, NETCONF/YANG, the Meraki API, framework design.
5. **It opens a niche.** Network vendors, telcos, ISPs and Gulf infrastructure clients are hiring for AI deployment, and few candidates can talk to them credibly.

**When to choose Option B instead:** if you mainly want generalist AI-app startups (support, legal, finance) and want a capstone that has nothing to do with networking. It has real public data with ground truth and a recruitable OSS client. You could also do B as a month-6 speed build to show range.

**Recruit your Option B client (months 2–3):**
1. **Shortlist 5 projects.** Each should have 1k+ open or closed issues, active triage in the last 30 days, visible maintainer fatigue (a "needs-triage" backlog, duplicate-heavy issues, or "please search before posting" templates), and decent docs. Mid-size projects (2k–20k stars) are better than giant ones: their maintainers actually answer.
2. **Build the backtest before you reach out.** Run on public data only, with no access needed, and write a one-page result, e.g. *"On your last 500 issues, it flagged 61 likely duplicates; 48 match ones you closed as duplicates."*
3. **Contact the maintainers with the result, not a pitch.** Post in their Discussions or Discord, or message the most active triager: *"I built a triage experiment on your public issues; here are the results. Would a read-only bot that only suggests labels and duplicates in a comment be useful? I'll run it for free for 4 weeks."* Follow the project's bot and AI-contribution policies; many projects ban unsolicited AI comments, so propose opt-in only.
4. **Treat it as an engagement.** Discovery call → agreed scope → weekly 3-line status update → close-out summary with metrics. Every step becomes interview material.
5. **If nobody says yes, you still have an interview story.** Run it on your own fork, or in shadow mode where it posts nothing, and say so honestly in interviews. The backtest alone still makes a strong project.

**Fallback:** if you'd rather go deep on your SQL strength, or target data-platform companies (Databricks, Snowflake, Hex-type roles), choose Option C. Option A is best if you're targeting fintech/insurtech or regulated-industry FDE roles specifically.

---

## 5. Interview and Job-Search Prep

### Typical FDE interview loop ⚠ Verify per company; formats change often

| Stage | What it tests | Notes |
|---|---|---|
| Recruiter screen (30 min) | Motivation, communication, logistics (location, travel, work authorization) | Have a crisp 60-second "why FDE" answer |
| Hiring manager (45 min) | Customer orientation, ownership, your best project | Your capstone story goes here |
| Coding (60 min) | Practical coding: parsing, APIs, data manipulation; sometimes building a small LLM app live; sometimes LeetCode-medium | Palantir-style "decomposition" and "learning" rounds test breaking down a problem and picking up a new domain quickly |
| Take-home or work trial (some companies) | Building something real in 3–8 hrs (or a paid trial of 1+ days) | Treat it like a client deliverable: README, evals, tradeoffs |
| System design (60 min) | Designing an LLM application end to end | Retrieval, agents, evals, cost, security, scale |
| Customer scenario / role-play (45–60 min) | Discovery, scoping, handling pushback, explaining tradeoffs to non-technical people | The interviewer plays a customer; often the most FDE-specific round |
| Behavioral / values (45 min) | Ownership, ambiguity, conflict, failure, judgment | Mission-driven companies (Anthropic, OpenAI) weight this heavily ⚠ Verify |

### How to practice

**Coding rounds:**
- 40–60 NeetCode mediums (insurance against algorithm-style rounds).
- Weekly timed practical drills (45–60 min each):
  - Parse a messy CSV/log file and answer questions about it.
  - Build an API client with retries, pagination and rate limiting.
  - Implement a tool-calling agent loop from scratch.
  - Build a minimal RAG in 45 minutes.
  - Build a small JSON-schema validation and retry wrapper.
- Practice **talking while coding.** Explaining your reasoning is graded.

**System design for LLM apps.** Use this framework:
1. Clarify the users, the volume and what "good" means.
2. Data sources and access control.
3. Workflow vs agent.
4. Retrieval design.
5. Model choice and routing.
6. Evals (offline + online).
7. Guardrails and security.
8. Latency and cost estimate, with numbers.
9. Observability.
10. Rollout plan.

Practice prompts:
- "Enterprise search over 2M SharePoint docs with permissions"
- "Voice agent for a pharmacy refill line"
- "Contract-review assistant for a legal team"
- "Agent that resolves IT helpdesk tickets"
- "Analytics Q&A over a data warehouse"

**Customer role-plays:** use an LLM as the customer, with a hidden-agenda persona prompt: *"You're a VP of Ops who thinks AI will replace 3 headcount; the real problem is data quality; you're skeptical of cloud vendors; reveal information only when asked good questions."* Record yourself. Score yourself on:
- Did I ask about past behavior and current workflow before proposing anything?
- Did I quantify the problem?
- Did I find the hidden constraint?
- Did I propose a phased scope with a success metric?
- Did I say "no" or "not yet" to something?

**Behavioral:** write 8 STAR stories that you can adapt to different questions:
1. Shipping under a tight deadline
2. A production incident you owned
3. Disagreeing with a stakeholder
4. An ambiguous project you scoped yourself
5. A failure and what changed afterwards
6. Learning something fast
7. Influencing without authority
8. Choosing simplicity over cleverness

Use stories from your backend job; FDE interviewers value real production experience.

### 10 sample questions and what a strong answer looks like

1. **"A client's RAG system gives wrong answers about 20% of the time. Walk me through your first week."**
   *Strong:* Don't touch the code first. Collect 50–100 real failing queries. Do error analysis to sort failures into parsing, chunking, retrieval and generation buckets. Measure retrieval recall separately from answer quality. Fix the biggest bucket first. Set up a regression eval. Report back to the client with numbers on day 5. *Weak:* "I'd switch to a better embedding model."

2. **"Design an agent that can issue refunds for an e-commerce company."**
   *Strong:* Ask about volume, refund policy complexity and risk tolerance. Prefer a workflow with an LLM step for policy interpretation. Use scoped tools (read order, calculate eligibility, then issue refund *only* through an approval gate above $X). Make tool calls idempotent. Keep audit logs. Explain the prompt-injection risk from customer messages and how you'd mitigate it. Evals: scenario suite with expected outcomes; unsafe-action rate must be 0. Roll out in shadow mode first, then cap autonomous refunds at a low limit.

3. **"The customer's CTO says, 'Why don't we just fine-tune a model on our data?' How do you respond?"**
   *Strong:* Take the question seriously. Ask what problem they want fine-tuning to solve. Explain that knowledge changes, so retrieval is better for facts, while fine-tuning suits style, format or narrow tasks at high volume. Propose measuring a RAG/prompting baseline with evals first, and revisiting fine-tuning if a specific gap remains. Not dismissive, and not technical for its own sake.

4. **"Implement a function-calling loop with these two tools in 30 minutes."** (live)
   *Strong:* Gets the loop correct (handles multiple tool calls, feeds results back, has a stop condition and a max-iterations guard), handles tool errors by returning them to the model, adds a simple test, and narrates tradeoffs while coding.

5. **"How would you know your LLM-as-judge is trustworthy?"**
   *Strong:* Label a sample yourself (or have experts do it). Measure agreement (and precision/recall on the "fail" class). Iterate on the judge rubric. Watch for position/verbosity/self-preference bias. Use binary or few-point scales rather than 1–10. Re-calibrate periodically.

6. **"Tell me about a time you had to deliver with incomplete requirements."**
   *Strong:* A STAR story showing that you made assumptions explicit, shipped a thin version early to get feedback, and updated the plan. Include a quantified result and what you'd do differently.

7. **"Latency is 12 seconds and users are abandoning. What do you do?"**
   *Strong:* Measure first: trace where the time goes. Then:
   - Stream responses.
   - Parallelize tool calls and retrieval.
   - Use a smaller model for routing and classification steps.
   - Use prompt caching.
   - Trim the context.
   - Precompute where possible.

   Quantify each lever's expected gain, and say which tradeoffs you'd check with the client (for example, quality vs speed).

8. **"The client's security team blocks your deployment. They're worried about data leakage. What do you do?"**
   *Strong:* Meet them. Ask for their specific concerns or questionnaire. Bring a data-flow diagram, data-retention terms of the model provider, PII redaction, encryption, access controls and audit logs. Offer deployment inside their cloud (Bedrock/Vertex/Azure) if needed. Treat security as a stakeholder, not an obstacle.

9. **Role-play: "I'm the Head of Customer Support. I need an AI chatbot live in 3 weeks to cut tickets by half."**
   *Strong:* Ask what's driving the 3-week deadline, current ticket volume and categories, and what "half" is measured against. Find the top 3 ticket types by volume. Propose a phase-1 scope (e.g., the top 2 categories, with human handoff) and a realistic metric. Explain the risk of a bad bot. Agree on success criteria and a check-in. Commit to something real in 3 weeks instead of promising everything.

10. **"Why FDE and not a regular SWE role?"**
    *Strong:* Specific and evidence-backed. "In my backend role, the parts I liked most were X and Y (concrete stories). I built [capstone] and found the discovery and eval loop with a real maintainer was the most satisfying part." Mention travel and context-switching as things you accept knowingly.

### Resume, LinkedIn and GitHub

**Resume:**
- One page.
- Headline: "Backend Engineer → AI Forward Deployed Engineer." Use their keywords: LLM applications, RAG, agents, evals, MCP, customer-facing.
- Put a **Projects section at the top**, capstone first. Write each line as outcome + scale + method: *"Built an issue-triage system for [OSS project] (12k issues); backtested 84% duplicate recall; maintainer piloted it for 3 weeks."*
- **Moving from test to FDE:** lead with ownership and building, not test execution. Turn testing work into building and outcome statements:
  - ❌ "Tested NETCONF XPaths for C9400." → ✅ "Built a Python programmability test framework covering N YANG paths; cut regression time from X to Y hrs."
  - ❌ "Led SVL testing." → ✅ "Led a team of N engineers owning release quality for StackWise Virtual on Catalyst 9400; defined the test strategy and sign-off criteria across dev, platform and release teams."
  - "Built MCP servers and a tracker dashboard adopted by N engineers" (get the real numbers).
  - Highlight anything customer-adjacent: escalations you reproduced, field issues, or demos to product managers or customers.
- Keep confidential details out: describe Cisco work by capability and impact, not internal names, data or unreleased features.
- Add a "Writing" line linking your 2–3 best posts.

**LinkedIn:**
- Headline mirrors the resume.
- The About section tells the transition story in 4 sentences.
- Feature the capstone video and write-up.
- Post every 1–2 weeks starting month 1: short, specific build logs with numbers ("tried X, got Y, here's the chart"). Hiring managers at AI startups do notice consistent builders.

**GitHub:**
- Pin 4 repos: capstone, RAG eval harness, MCP agent, best speed build.
- Each needs a README with the problem, a GIF, metrics, one-command setup and limitations.
- Clean commit history, tests, CI badges, and a `make eval` that works.
- Delete or archive tutorial clones.

### Target companies ⚠ Verify; check who is actively hiring FDEs right now

| Tier | Companies | Notes |
|---|---|---|
| Frontier labs | Anthropic, OpenAI, Google DeepMind (applied roles), Cohere (**Toronto HQ**), Mistral | Most competitive; strong signals and referrals needed. Cohere is the obvious local target |
| FDE-native companies | Palantir, Scale AI | Palantir invented the role (FDSE); rigorous, well-known loop |
| AI application startups | Sierra, Decagon, Harvey, Hebbia, Glean, Writer, Distyl, Rogo and similar | Many hire "FDE" or "AI Deployment Engineer"; often value speed builds |
| Data/AI platforms | Databricks, Snowflake, Salesforce (Agentforce), ServiceNow | Big companies, more structured paths, often more remote-friendly |
| Canada-based | Cohere, Ada (Toronto), plus Canadian AI startups via the Vector Institute network | Avoids work-authorization questions |
| Middle East: UAE | G42 and its units (Core42, Inception, Presight), AI71 / TII (the Falcon models), MBZUAI spin-outs, the Stargate UAE build-out (OpenAI + G42), Hub71 startups (Abu Dhabi) | Heavy sovereign-AI investment, and employers sponsor work visas ⚠ Verify who's hiring |
| Middle East: Saudi Arabia | HUMAIN (PIF-backed, launched 2025), SDAIA, NEOM-related tech, Aramco Digital | Fast-growing, with big budgets; on-site in Riyadh is common ⚠ Verify |
| Middle East: global companies' Gulf offices | Microsoft, AWS, Google Cloud, Databricks, Snowflake, Palantir, Salesforce (Dubai/Riyadh/Abu Dhabi) | The easiest entry point: global brand, local pay packages ⚠ Verify roles |
| **Networking and infrastructure AI (your edge)** | Cisco itself (internal AI, Splunk and customer-experience teams; an internal transfer is a real path), Arista, HPE (Juniper Mist AI), Nokia, Kentik, Selector AI, Itential, Forward Networks, ServiceNow (network ops) | Your domain makes you a rare candidate here; look for "AI Solutions Engineer", "FDE" and "Customer Engineer, AI" titles ⚠ Verify |
| **Telecom operators (incl. the Gulf)** | e&, du, stc, Ooredoo, plus Rogers, Bell and Telus in Canada | Big AI-for-network-operations budgets; Option D speaks directly to them ⚠ Verify roles |

Also search for the alternative titles: "Forward Deployed Engineer," "AI Deployment Engineer," "Applied AI Engineer," "Solutions Engineer – AI," "AI Engineer, Customer."

**US work authorization:** if you're a Canadian citizen, TN status is the usual route for US roles. Confirm eligibility and which TN category fits with an immigration source ⚠ Verify; I'm not an immigration advisor. Some US companies hire Canadians as remote contractors or through Canadian entities.

**Middle East specifics:**
- **Pay:** salaries are usually income-tax-free and often include housing, transport and flight allowances plus a 2–3 year contract. Compare the *total package* after tax and cost of living against a US or Canadian offer. Get real numbers from current postings or recruiters, not from memory ⚠ Verify.
- **What sells there:** sovereign and in-country AI. Clients want data residency, on-prem or in-country cloud, open-weight models (for example Falcon, Llama, Qwen) and Arabic-language support. Add one of these to your capstone or a speed build: run the pipeline with an open-weight model through a local server such as vLLM or Ollama, and measure the quality gap versus a hosted model. That one slide speaks directly to these clients.
- **Arabic:** rarely required for engineering roles, but an eval slice in Arabic (even a small one) stands out.
- **Expect** on-site work, government or semi-government clients, and slower procurement. That makes the scoping and stakeholder skills in months 4–5 even more relevant.

### Networking strategy (start in month 4)

- **Weekly cadence:** 3 outreach messages, 1 conversation, 1 public post.
- **Who to contact:** practicing FDEs (search LinkedIn for "Forward Deployed Engineer" at your target companies), FDE managers, and founders of seed/Series A AI-app startups.
- **Message template (short, specific, no ask in the first message):** *"Saw your post on X. I'm building [capstone] and hit [specific problem]; curious how your team handles that with clients. Not asking for a referral, just want to learn how you approach it."* Referral requests come after a genuine conversation.
- **Toronto community:** Toronto Machine Learning Society (TMLS) events, AI Tinkerers Toronto, Vector Institute public events, Cohere community events, local hackathons. ⚠ Verify which are active. Demo your capstone at a meetup: a 5-minute demo is worth 50 cold messages.
- **Middle East:** connect with FDEs, solutions engineers and engineering managers at G42, Core42, HUMAIN and the Gulf offices of global companies. Follow Gulf-based tech recruiters; a lot of hiring there goes through recruiters. Big annual events: GITEX Global (Dubai, around October) and LEAP (Riyadh, around February). Their virtual or online programs and speaker lists are useful for finding people even if you don't attend ⚠ Verify dates.
- **Make your work findable:** a post at each capstone milestone; tag the OSS project you're working with if you choose Option B.
- **Month 5–6 pipeline:** a spreadsheet with columns Company / Role / Contact / Referral? / Stage / Next step / Date. Aim for 20–40 targeted applications, mostly referred, rather than 200 cold ones.

---

## 6. Progress Tracking

### Weekly self-check (copy into a notes file every Sunday, ~15 min)

```
WEEK __ / 26   Date: ____   Hours logged: __ / 15

1. Shipped this week (links):
   -
2. Concept I can now explain without notes (write a 3-sentence explanation):
   -
3. Metric I moved (eval score, latency, cost, etc.):  ___ → ___
4. What confused me / where I got stuck (and what I tried):
   -
5. Customer-skills rep this week (mock call, status update, demo): Y / N  — notes:
6. Public output (post, README, video): Y / N  — link:
7. Networking (months 4–6): messages sent __ / conversations __
8. Am I on track for this month's definition of done?  Green / Yellow / Red
   If Yellow/Red: what am I cutting or moving?
9. Next week's top 3 priorities:
   1.        2.        3.
```

### Monthly milestones

| End of month | Must be true |
|---|---|
| 1 | Extractor deployed + eval'd; can build an agent loop from scratch; 1 public post |
| 2 | RAG with ablation table + calibrated judge; capstone chosen; 2 posts |
| 3 | MCP agent deployed with traces/cost; capstone spec written; mock discovery recorded |
| 4 | Capstone v1 deployed with SSO + PII + connector; 4+ networking conversations |
| 5 | Eval report, CI evals, demo video, deck, write-up; story bank; first referred applications |
| 6 | 2 speed builds; 6+ mocks passed; 20–40 targeted applications; interviews in progress |

### Signals you're ready to apply (aim for 5 of 6)

1. You can build a working RAG or tool-use app from a blank file in under 90 minutes while explaining your reasoning.
2. Your capstone has a deployed URL, an eval report with real numbers, and a 3-minute demo video.
3. In a mock role-play, you consistently find the hidden requirement and propose a phased scope.
4. You can sketch an LLM system design end to end, including evals, security and a back-of-envelope cost estimate, in 45 minutes.
5. At least one practicing FDE or hiring manager has reviewed your capstone and said "this looks like real work."
6. You've failed at least 2 mock interviews and know exactly why.

**Apply early, too:** if you hit signals 1, 2 and 5 by the end of month 4, start sending applications to companies outside your top 5. Their interview loops give you practice for the ones you care about most.

---

## Things to Verify Before You Rely on This Plan

- **Model names, pricing and SDK APIs** (Anthropic, OpenAI, Google), which change every few months. Use whatever is current; the concepts carry over.
- **MCP spec version and agent SDKs** (Claude Agent SDK, OpenAI Agents SDK, LangGraph), which are fast-moving.
- **Cloud free tiers**: AWS changed its free tier in 2025; check GCP Cloud Run's limits too.
- **Course availability and prices** (Anthropic Academy, Maven courses).
- **Which companies are hiring FDEs now**, and their interview formats. Read 10 current job postings and 3–5 recent interview reports (Glassdoor, Blind, Reddit r/cscareerquestions) for your top targets.
- **Work authorization rules** for US roles (TN eligibility).
- **Toronto meetups**: check which are currently active.

---

## Your Answers (December 2026) and Open Items

- **Background:** Senior Software Test Engineer at Cisco. You lead StackWise Virtual testing on the Catalyst 9400, plus programmability, NETCONF, Meraki API and Ixia work. You've built MCP servers and team dashboards. The plan now positions you as an "evals-first FDE with networking depth."
- **Targets:** the US, Canada, remote roles, and well-paid Middle East roles. The target table covers all four, plus networking vendors and telecom operators.
- **Capstone:** Option B, the support triage agent. Run it for a networking-related open-source project, such as NetBox, Nautobot or Netmiko, so your domain knowledge still counts.
- **Time and budget:** confirmed at 15 hrs/week and $50/month.
- **Still to confirm:** whether your employment agreement restricts side projects or open-source contributions in networking. Check that before publishing anything.

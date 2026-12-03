# we can do the same thing with the langchain as well. Cool. Yeah. Okay. So yeah. Yeah. Let's so I would suggest, please read those concepts again. Langgraph. One. And also like, read about the orchestrator agent, how it works, and how the multi agentic works, how what is how they will communicate with each other? What is memory component in it? So these kind of things, you need to, like, a brush up. And yeah, concept, like, why memory concept is there in langchain or langgraph? How it will work, which memory like, which memory we should use. There are different kinds of memory. And

**Created:** 1/23/2026, 8:01:32 PM
**Updated:** 1/23/2026, 8:07:02 PM
**Messages:** 12

---

## USER: we can do the same thing with the langchain as well. Cool. Yeah. Okay. So yeah. Yeah. Let's so I would suggest, please read those concepts again. Langgraph. One. And also like, read about the orchestrator agent, how it works, and how the multi agentic works, how what is how they will communicate with each other? What is memory component in it? So these kind of things, you need to, like, a brush up. And yeah, concept, like, why memory concept is there in langchain or langgraph? How it will work, which memory like, which memory we should use. There are different kinds of memory. And

## ASSISTANT: Understood. That makes total sense. In my previous work with LangGraph, I’ve used the **State** object to pass information between nodes, but I'll definitely dive deeper into the specific Checkpointers and persistent storage for multi-agent coordination.

To make sure we are on the same page, here is how I visualize a basic Multi-Agent setup using a **Router/Orchestrator** in LangGraph:

```mermaid
graph TD
    User((User Input)) --> Router{Orchestrator/Router}
    Router --> AgentA[Researcher Agent]
    Router --> AgentB[Writer Agent]
    AgentA --> State[(Shared State/Memory)]
    AgentB --> State
    State --> Router
    Router --> Output((Final Response))
```

### Quick summary of the concepts you mentioned:

*   **Memory (State Management):** In LangGraph, memory is handled via "State" and "Checkpointers." It allows the graph to remember previous interactions even if the process restarts.
*   **Orchestrator:** It’s the central node that decides which worker agent should act next based on the current state.
*   **Communication:** Agents don't usually talk directly; they write to the shared **State**, and the next agent reads from that state.

I'll definitely brush up on the specific memory types like `ConversationBufferMemory` versus the persistent `SqliteSaver` checkpointers used in LangGraph. Thanks for the feedback!

## USER: also, like, caching and all you you can read a brush up about the caching and all. Okay. So these things, and so let me take what else he's spending. Sorry for taking your time, but it's important. Yeah. Please note it down. And please read about that, like, why like, how the concurrency we can handle in the Flask So

## ASSISTANT: I’ve noted those down. Caching is crucial for reducing LLM costs and latency, and handling concurrency in Flask is essential for scaling.

### 1. Caching in GenAI
We use caching to store LLM responses for identical prompts.
*   **In-Memory Caching:** Using `langchain.cache.InMemoryCache` for quick lookups.
*   **SQLite/Redis Caching:** For persistent storage so that if the server restarts, we don't lose the cache.

### 2. Flask Concurrency
Since Flask’s built-in server is single-threaded, we handle concurrency using:
*   **Gunicorn/Uvicorn:** Using multiple worker processes.
*   **Threading/Async:** Using `asyncio` or `threading` libraries to handle multiple requests at once.

**Here is a simple way to visualize how Flask handles multiple users:**

```mermaid
graph LR
    User1[User 1] --> G[Gunicorn/Nginx]
    User2[User 2] --> G
    G --> W1[Worker 1 - Flask App]
    G --> W2[Worker 2 - Flask App]
    W1 --> DB[(Database/Cache)]
    W2 --> DB
```

I will definitely brush up on the internal mechanics of how `Gunicorn` manages these workers and the difference between "Pre-fork" and "Threaded" models. Thank you for pointing these out!

## USER: they are they are looking for the AI developer mostly. Okay. Yeah. We are okay. Just a minute. So They want, like, no. No. It's not traditional ML part. Like, it's totally generated with the good understanding about the who should have the good you should have the good understanding about the end to end systems, like, from development to deployment. Everything you should know. And also, you should have a very good understanding about the Python. Okay.

## ASSISTANT: That is very clear. I focus heavily on the end-to-end lifecycle. In my **Nevada DETR** project, I didn't just write the LLM prompts; I built the Python backend, containerized it with **Docker**, and deployed it on **GCP Cloud Run**.

I am very comfortable with the full flow:
1.  **Data Ingestion:** Fetching transcripts/docs from GCS or BigQuery.
2.  **Processing:** Using Python and LangChain for RAG and legal analysis.
3.  **Deployment:** Setting up CI/CD pipelines to push code to production.

Regarding Python, I focus on writing clean, production-grade code—handling exceptions, managing environments, and ensuring the code is efficient.

Do you have a specific Python or architectural problem you'd like me to solve right now to demonstrate that?

## USER: So, like, if he asked about the if if someone will ask you about the how we will manage the concurrency, then you can say, like, we can use the. Asynchronous or background task is there. Those concepts you will need to read And, also, focus on the evaluation techniques as well. Evaluation framework. Yes, sir. RAC or identify or Like, are you aware about the patterns? Why we use guardrails? Okay. Yeah. So read about those concepts as well. So yeah. So basic difference between the rags like, vector store and the data we see is, like, we can apply crude up crude crude operations on the Victor database and with the in vectors to be just how the ability to retrieve the data and store the vectors. Correct. We can't apply the normal SQL operations on vectors to

## ASSISTANT: That makes total sense. I'll definitely brush up on **Ragas** and **TruLens** for evaluation, as measuring faithfulness and relevancy is key for production RAG. I also understand the importance of **Guardrails** (like NeMo Guardrails) to prevent hallucinations and ensure safety.

Regarding the difference between a **Vector Store** and a **Vector Database**:

*   **Vector Store:** Usually simpler, often in-memory or a file (like FAISS or Chroma). Great for fast retrieval but lacks heavy management features.
*   **Vector Database:** A full system (like Pinecone, Weaviate, or Vertex AI Vector Search) that supports **CRUD** (Create, Read, Update, Delete) operations, metadata filtering, and scalability.

As you mentioned, we can't run standard SQL `JOINs` or complex relational queries on a pure vector store; it's all about similarity search.

Here is a quick comparison of the flow:

```mermaid
graph LR
    subgraph "Vector Database (CRUD Support)"
    A[Raw Data] --> B[Embedding Model]
    B --> C[(Vector DB)]
    C -.-> D[Update/Delete Vectors]
    end
    
    subgraph "Retrieval"
    Query --> B
    B --> E{Similarity Search}
    E --> C
    C --> Context
    end
```

I will also review **Asyncio** in Python and **Celery/Redis** for background tasks to handle long-running LLM calls without blocking the Flask main thread. Thanks for these specific pointers!

## USER: So keep that in mind. Okay. So mostly, would suggest, read about the langchain. Langgraph, and AI agents, how it works, and also, memory, And then one more thing is there. Also, push up your current button concepts as well. And also read about some points about the class. If you are saying, like, you have used to the class, so you should have understanding, like, Flask is a synchronous or asynchronous at least. And then

## ASSISTANT: I've got it. I will definitely brush up on those specific areas. 

To clarify my current understanding: **Flask is inherently synchronous** (WSGI-based), which is why we need tools like **Gunicorn** with worker classes or libraries like `flask[async]` to handle concurrent LLM calls effectively.

I will focus my preparation on:
1.  **LangGraph & Agents:** Deep dive into state persistence, multi-agent handoffs, and the orchestrator pattern.
2.  **Memory:** Understanding when to use `Window` vs. `Summary` memory and how checkpointers work in LangGraph.
3.  **Flask Internals:** Concurrency management and background task processing.
4.  **Evaluation:** Using frameworks like **Ragas** to measure the "RAG Triad" (Faithfulness, Answer Relevance, and Context Precision).

I'm ready to dive back into the documentation for these. Do you have any other specific topics or a coding challenge you'd like to see before we wrap up?

## USER: Karthik, it's, like, do you have any question? I think he me check, if anything else is pending. Currently, where do you now? Yeah. Okay. Phone number. Okay. Yeah. Yeah. Now I'm I'm in the. Okay. Basically, in the word, you're saying this job is required in a priority. Okay. How long yeah. Every day, you know, to go to priority. Friday what I mean, Friday is never saying it, but now what I see that no additional, there will be definitely a chance of not three days minimum required. Okay? Fourth and fifth day based on the workload and based on the the situation, there will be definitely called out. Saying is a Friday they're asking for commitment for Friday's, but, you know, I think, you know, there are some weeks. It will be three days. Also. What should we do with the three days? But, how do you see it? I mean, it kind of hinge already the wayfair. Right? Okay. So you have a house. Is that okay. Okay. So you're okay with the no. Changes and all? With the change of office location and all? Okay. Fine. You

## ASSISTANT: Yes, I am completely fine with the office location change. In my current role at Wayfair, I am already used to a hybrid setup, so transitioning to this model is not an issue for me. 

Regarding the 3 to 5 days requirement, I am flexible. If the workload or the project phase (like a deployment or a critical sprint) requires me to be in the office for the full week, I am committed to that. My priority is the project's success and being available for the team.

I don't have any other questions at the moment. You've given me a very clear picture of the technical expectations and the work culture. I’m excited to brush up on the LangGraph and evaluation concepts we discussed and show my skills in the next round.

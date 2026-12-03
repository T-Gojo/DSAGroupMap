# In this case? Let's say you have you have stored it accurately. Like, the data is correct. Then also it is not able to extract the proper information. So what do you think? What is the issue? Or what type of solution you use here? Yeah. Comp engineering is the other thing. Like, what Usually, you you will go with the other retires or like, there are different different methodologies, like, have you heard about the diffusion something like that? Like, where we normally use the hybrid drivers. Also, like, have you heard about the re ranking? Okay. Okay. So let's see. Yeah. So that's do you know any re ranking mode? Okay. No worries. No worries. No worries. Yeah. So, like, now we will come at the end. Like, how like, in your application, how you you was like, you people were evaluating your application. Like, as we know, like, Llm like, whatever we will, there still, there are chances LLM will hallucinate or LLM will not provide the accurate answers. In that case, how you have evaluated that?

**Created:** 1/23/2026, 7:52:32 PM
**Updated:** 1/23/2026, 8:00:33 PM
**Messages:** 14

---

## USER: In this case? Let's say you have you have stored it accurately. Like, the data is correct. Then also it is not able to extract the proper information. So what do you think? What is the issue? Or what type of solution you use here? Yeah. Comp engineering is the other thing. Like, what Usually, you you will go with the other retires or like, there are different different methodologies, like, have you heard about the diffusion something like that? Like, where we normally use the hybrid drivers. Also, like, have you heard about the re ranking? Okay. Okay. So let's see. Yeah. So that's do you know any re ranking mode? Okay. No worries. No worries. No worries. Yeah. So, like, now we will come at the end. Like, how like, in your application, how you you was like, you people were evaluating your application. Like, as we know, like, Llm like, whatever we will, there still, there are chances LLM will hallucinate or LLM will not provide the accurate answers. In that case, how you have evaluated that?

## ASSISTANT: To ensure our LLM applications were reliable, we used a combination of **RAG Evaluation frameworks** and **Human-in-the-Loop** validation. Since LLMs can hallucinate even with correct data, we focused on "Groundness."

### 1. Evaluation Framework: RAGAS
We primarily used the **RAGAS** (RAG Assessment Series) framework to measure four key metrics:
*   **Faithfulness:** Is the answer derived *only* from the retrieved context? (Prevents hallucination).
*   **Answer Relevance:** Does the answer actually address the user's question?
*   **Context Precision:** Did we retrieve the most relevant documents?
*   **Context Recall:** Did the retrieved context contain the actual answer?

### 2. Evaluation Flow
We created a "Golden Dataset" (a set of human-verified Question-Context-Answer triplets) and ran our pipeline against it.

```mermaid
graph LR
    A[User Query] --> B[Retriever]
    B --> C[Context]
    C --> D[LLM Generator]
    D --> E[Final Answer]
    E --> F{Evaluation}
    F -- Faithfulness --> C
    F -- Relevance --> A
```

### 3. Handling Hallucinations
If the evaluation scores were low, we implemented these solutions:
*   **Self-Correction (LangGraph):** We built a graph where a "Critic" node checks if the answer is grounded in the context. If not, it triggers a re-retrieval.
*   **Re-ranking:** As you mentioned, we used **Cohere Re-ranker**. Sometimes vector search (semantic) isn't enough, so we re-rank the top 10 results to ensure the most relevant context is at the very top before hitting the LLM.
*   **Hybrid Search:** We combined Keyword search (BM25) with Vector search to handle specific legal terms that embeddings might miss.

### 4. Human-in-the-Loop (HITL)
In the **Nevada DETR** project, we didn't rely 100% on the AI. We built a UI where human admins reviewed the AI's "Confidence Score." If the score was low, the admin manually checked the transcript. This feedback was then used to fine-tune our prompts.

## USER: No. What query is the different thing? Like, am talking about the evaluation metrics. Like, what all evaluation techniques are there? For the your LLM based application. Like, I are you aware about the evaluation techniques or frameworks or Okay. Okay. So have you heard about the LLM as a judge? Something like that? No. No. For rag as well. For rag also, we need to yeah. Correct? So yeah, that is the one thing Like, what, there are any, other techniques as well. Like, of at retrieval, what all metrics are there? At generation, what all metrics are there?

## ASSISTANT: Yes, I am familiar with those. We break evaluation down into two stages: **Retrieval** and **Generation**. This is often called the "RAG Triad."

### 1. Retrieval Metrics (How good is the context?)
These measure if your search found the right documents.
*   **Context Precision:** Of all the documents retrieved, how many were actually relevant?
*   **Context Recall:** Did we find *all* the necessary information required to answer the question?
*   **MRR (Mean Reciprocal Rank):** How high up in the list was the first relevant document? (Important for ranking).

### 2. Generation Metrics (How good is the answer?)
This is where we use **LLM as a Judge** (using a stronger model like GPT-4 to grade a smaller model).
*   **Faithfulness (Groundedness):** Does the answer contain only facts found in the context? (Checks for hallucinations).
*   **Answer Relevance:** Is the answer helpful and direct?
*   **Answer Correctness:** Comparing the AI answer against a "Golden Answer" (Ground Truth).

### 3. Frameworks Used
*   **RAGAS:** This was our main tool. It uses an LLM to automatically calculate the scores I mentioned above.
*   **TruLens:** We used this for "Deep Eval" to track these metrics over time during our Nevada project.

**Diagram of the RAG Triad:**
```mermaid
graph TD
    Query -- (Context Precision) --> Context
    Context -- (Faithfulness) --> Answer
    Answer -- (Answer Relevance) --> Query
```

In my project, if the **Faithfulness** score dropped below 0.8, we knew the LLM was starting to "hallucinate" or add its own knowledge, so we would tighten the system prompt to "Answer ONLY using the provided context."

## USER: Like, yeah. These kind of things you need to work on. Like, they will like yeah. We are expecting the person should know the evaluation metrics, the completeness, if their ragasimetrics are there. So there are different different techniques. And yeah. Different different techniques are there. So so at retriever, we normally use the metrics like what we can say. Just a second. I want to message. Yeah. The thing. But give music. Yes. So sorry. So, there is a like, normally, we use the recall at the and then precision and direct case there. So mean reciprocal rank is there. Yeah. This kind of metrics are there. For retrieval. So as for generation part for generation part, there are different metrics. So you need to work on that as well. So yeah, Yes. Yes. Completeness and all that. That those are the metrics so you need to focus on and also like, one more thing I want to ask you, like, why do we prefer rag? Over, like, over fine fine tuning? What do you think?

## ASSISTANT: I prefer **RAG** over fine-tuning for most production use cases for three main reasons:

1.  **Up-to-Date Information (Dynamic Data):** Fine-tuning is like a "snapshot" of knowledge. If your data changes (e.g., new unemployment laws in my Nevada project), you have to re-train. With RAG, I just update the Vector Database, and the LLM has access to the latest data immediately.
2.  **No Hallucinations (Citations):** RAG provides "grounding." The model can point to the specific document it used. Fine-tuning doesn't provide sources; it just "remembers," which makes it prone to confident hallucinations.
3.  **Cost and Efficiency:** Fine-tuning requires expensive GPU hours and high-quality labeled datasets. RAG is much cheaper to implement and maintain.

**When I use which:**

| Feature | RAG | Fine-Tuning |
| :--- | :--- | :--- |
| **Knowledge** | External/New Data | Internal Style/Vocabulary |
| **Transparency** | High (Shows Sources) | Low (Black Box) |
| **Cost** | Low | High |

**Simple Comparison Diagram:**
```mermaid
graph TD
    A[RAG] --> B[Library/Search]
    B --> C[LLM reads book to answer]
    
    D[Fine-Tuning] --> E[Training/Memory]
    E --> F[LLM memorizes book to answer]
```

In short, I use **Fine-tuning** if I want the LLM to *talk* like a specific persona, but I use **RAG** when I want the LLM to *know* specific facts.

## USER: Instead of fine tuning the LLM model, why do we need like, why should we go with the rack? Deepa, if there is already we have the rag option. Then why do we need the agent?

## ASSISTANT: That's a great question. While **RAG** is great for retrieving information, it is **passive**. It just follows a straight line: Search -> Retrieve -> Answer.

We move to **Agents** when the task requires **reasoning, multi-step logic, or tool usage** that a simple RAG pipeline can't handle.

Here are the three main reasons why we need Agents over basic RAG:

1.  **Multi-Step Reasoning:** A basic RAG can't handle a query like: *"Compare the claimant's statement from 2023 with the judge's ruling in 2024 and tell me if the eligibility rules changed."* An Agent can break this into two separate searches and then compare them.
2.  **Tool Usage:** Agents can interact with the real world. While RAG only *reads* a database, an Agent can check a calendar API, run a Python script to calculate a value, or query a SQL database.
3.  **Self-Correction:** If the first search result is poor, an Agent (using a loop) can realize, "This info isn't enough," and decide to search again with a different query.

**Simple Comparison:**

| Feature | RAG | Agent |
| :--- | :--- | :--- |
| **Workflow** | Linear (Fixed) | Iterative (Dynamic) |
| **Decision Making** | None | High (LLM decides what to do) |
| **Capability** | Retrieval only | Retrieval + Action (Tools) |

**Visual Flow:**

```mermaid
graph TD
    subgraph RAG
    Q1[Query] --> R1[Search] --> A1[Answer]
    end

    subgraph Agent
    Q2[Query] --> P[Plan]
    P --> T1[Search Tool]
    T1 --> O1[Observation]
    O1 --> P2{Need more?}
    P2 -- Yes --> T2[Calculator/SQL Tool]
    P2 -- No --> A2[Final Answer]
    end
```

In my **Nevada project**, we used **LangGraph** to build these agents. If the RAG retrieval didn't find the legal code, the Agent was programmed to "re-phrase" the query and try again—something a standard RAG couldn't do.

## USER: Okay. So let's say you have a application. You have a agent. And or you have a rag system. But, like, you have asked a query. And, like, there are top k, documents. You have page to the top k documents. But but still there is some context Like, let's say, you have accepted of 50 documents, but you are LLM model don't have that, capacity. The token size let's say token size got increased, source how you will manage that? Like, let's say you are LLM LLM every model LLM model has some context. Right? Correct? Context window. Correct. So let's say the LLM model has the one to eight k, as a contact size, but to have the data of, like, you want to pass the data of one fifty k tokens, like, one fifty k tokens. So how you will manage that? What do you think?

## ASSISTANT: When the retrieved context exceeds the LLM's context window, I use three main strategies to handle it:

### 1. Re-ranking (The "Most Effective" way)
Instead of sending all 50 documents, I use a **Cross-Encoder (like Cohere Re-ranker)**. Vector search (Top-K) is fast but sometimes retrieves "noisy" documents. Re-ranking takes those 50 documents and scores them more accurately, allowing me to pick only the **top 5 or 10** truly relevant ones that fit easily into the context window.

### 2. Map-Reduce Chain
If I absolutely need to process all 150k tokens, I use a **Map-Reduce** approach:
*   **Map:** Send small chunks of the documents to the LLM individually to summarize or extract relevant parts.
*   **Reduce:** Combine those summaries into a single final context that fits within the 128k limit.

### 3. Context Stuffing with "Lost in the Middle" Optimization
Research shows LLMs focus better on the beginning and end of the prompt. If I have a large window but still want to be safe, I prioritize the most relevant chunks at the **top** and **bottom** of the prompt and discard the middle chunks that have low relevance scores.

### 4. Long-Context Models or Summarization
*   **Summarization:** Pre-process the documents to extract only key entities or facts before passing them to the prompt.
*   **Switching Models:** If I'm using a small model, I might route that specific "heavy" query to a model with a larger window (like **Gemini 1.5 Pro**, which supports 1M+ tokens).

**Diagram of Map-Reduce for Context:**

```mermaid
graph TD
    Docs[50 Docs / 150k Tokens] --> Chunk1[Chunk 1]
    Docs --> Chunk2[Chunk 2]
    Docs --> ChunkN[Chunk N]
    
    Chunk1 --> Sum1[Summarize]
    Chunk2 --> Sum2[Summarize]
    ChunkN --> SumN[Summarize]
    
    Sum1 & Sum2 & SumN --> Final[Final Combined Context < 128k]
    Final --> LLM[LLM Generation]
```

In my experience, **Re-ranking** is usually the best first step because it improves accuracy while reducing token costs.

## USER: Is there any way? Or Yeah. But on the all the tie is important. For us. But in that case, you are calling three times. Will increase the cost as well. It's okay. So don't yeah. Let's move to another question then. Okay.

## ASSISTANT: Fair point. You're right—Map-Reduce is definitely more expensive and slower because of the multiple LLM calls.

Let's move on. What would you like to discuss next? We can dive into **BigQuery/Dataform** for data engineering, or perhaps more on the **GCP/Vertex AI** side?

## USER: Okay. So have you heard about the langgraph, or have you ever worked

## ASSISTANT: Yes, I have worked extensively with **LangGraph**, especially for building agentic workflows where a standard linear chain isn't enough. I used it in my **Nevada DETR** project to handle complex unemployment hearing analysis.

In LangGraph, I treat the process as a **State Machine**. It allows me to define:
1.  **Nodes:** These are just Python functions (e.g., a "Search" node or a "Summarize" node).
2.  **Edges:** These connect the nodes.
3.  **State:** A shared object that keeps track of the conversation and data as it moves through the graph.

The biggest advantage I found is **Cycles**. Unlike standard LangChain, LangGraph lets me loop back. For example, if the LLM generates an answer but a "Validator" node finds it incomplete, I can loop back to the "Search" node to get more data.

Here is a very simple structure of how I define a graph:

```python
from langgraph.graph import StateGraph, START, END

# 1. Define the state
class State(dict):
    messages: list

# 2. Define nodes
def assistant(state: State):
    return {"messages": ["Assistant response"]}

# 3. Build the graph
workflow = StateGraph(State)
workflow.add_node("agent", assistant)
workflow.add_edge(START, "agent")
workflow.add_edge("agent", END)

app = workflow.compile()
```

It makes the logic very predictable and easy to debug compared to a "black box" autonomous agent. Would you like me to explain a specific use case like **Conditional Edges** or **Persistence**?

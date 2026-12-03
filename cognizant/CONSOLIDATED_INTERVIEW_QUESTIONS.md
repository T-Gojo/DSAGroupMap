# Consolidated Interview Questions

**Date:** January 27, 2026  
**Source:** Multiple interview transcripts from Cognizant interview sessions

---

## Project Understanding & Architecture Questions

### 1. What was the URL/implementation in your project? What was the team structure?

### 2. Is this a RAG application?

### 3. How big was the transcript file size?

### 4. Are you providing the transcript to the LLM and asking it to summarize?

### 5. Have you defined some fields in the prompt itself for JSON format conversion?

### 6. What was the web framework used in your project?

### 7. What was the architecture of your unemployment benefits analysis system?

### 8. How did you handle the data flow from Cloud Storage to the front-end UI?

---

## Technical Implementation Questions

### 9. Which LLM models did you use for summarization and legal analysis?

### 10. How did you design your prompts to ensure structured JSON output and accurate verdicts?

### 11. What was the human-in-the-loop process for validation?

### 12. What security measures did you implement to protect sensitive transcript data in GCP?

### 13. How did you handle Personally Identifiable Information (PII)?

### 14. Which specific LangChain modules or features did you use?

### 15. What was your role in containerizing the application and deploying it to Cloud Run?

### 16. Can you describe the Cloud Functions logic you implemented?

### 17. How did you handle error handling, logging, and scaling?

### 18. What was the JSON structure of your output? What key pieces of information did it contain?

---

## Data Processing Questions

### 19. How did you handle large transcript files (1-2 MB, 300-400 lines)?

### 20. Did you implement any chunking or splitting strategies for large texts?

### 21. What was your chunk size and why did you choose it?

### 22. What was the overlap size between chunks?

### 23. What is the standard percentage for chunk overlap?

### 24. How did you decide on the chunk size - based on embedding model dimension or other factors?

---

## RAG & Vector Database Questions

### 25. What is RAG according to you? Explain all the components.

### 26. Why use cosine similarity? Why not any other similarity metric?

### 27. How does cosine similarity work? How does dot product work?

### 28. Which embedding models have you used?

### 29. What is the vector size/dimension of the embedding model you used?

### 30. How do you decide which embedding model to use?

### 31. Which vector store/vector database did you use?

### 32. What is the difference between a vector store and a vector database?

### 33. Where do you define top-k? In the LLM model or during retrieval?

### 34. Where do you define top-p and temperature?

### 35. What is the use of a retriever? Which retriever did you use?

### 36. Do you pass the query directly to the retriever or is there preprocessing?

### 37. Which embedding model do you use for small user queries vs large document chunks?

### 38. Why can't we store vectors in SQL or NoSQL databases?

### 39. Do SQL databases have a data type to store vectors?

### 40. What metadata did you store with the embeddings?

---

## PDF & Document Processing Questions

### 41. Have you used PDFMiner API? For what purpose?

### 42. How do you handle unstructured data and images in PDFs?

### 43. How do you extract text from tables in PDFs?

### 44. Does PDFMiner create JSON or extract plain text from tables?

### 45. What libraries did you use for PDF extraction (PyPDF2, pdfplumber, Tabula, etc.)?

---

## Flask & Deployment Questions

### 46. Why did you select Flask as the web framework?

### 47. Was your use case small or large-scale?

### 48. How does Flask handle concurrent users?

### 49. How did you deploy Flask on Cloud Run?

### 50. What were your Cloud Run configuration settings (max instances, concurrency per instance)?

---

## Coding Challenge Questions

### 51. Find the length of the longest substring without repeating characters
**Input:** "abcabcbb"  
**Output:** 3  
**Follow-ups:**
- Can you solve it without a for loop? (using while loop)
- Can you solve it without any loop? (using recursion)
- How many variables can you reduce from the code?
- What is the time complexity and why?
- What is the space complexity?

---

## LLM & AI Knowledge Questions

### 52. How do you rate your AI knowledge?

### 53. Which LLM models have you worked with (Gemini, GPT-4, open-source models)?

### 54. Have you worked with any open-source models?

### 55. What is your experience with LangChain?

### 56. Have you worked with LangGraph?

---

## Evaluation & Testing Questions

### 57. How did you evaluate your LLM application?

### 58. What evaluation metrics did you use?

### 59. Have you heard about LLM-as-a-judge?

### 60. What retrieval metrics do you know (Recall@K, Precision@K, MRR)?

### 61. What generation metrics do you know (faithfulness, completeness, relevance)?

### 62. Are you aware of RAGAS metrics?

### 63. How do you handle LLM hallucinations?

---

## Advanced RAG Questions

### 64. Have you heard about RAG Fusion or hybrid retrievers?

### 65. Have you heard about re-ranking? Do you know any re-ranking models?

### 66. Why do we prefer RAG over fine-tuning?

### 67. When would you use fine-tuning vs RAG?

### 68. What is the difference between RAG and agents?

### 69. If you have 50 documents but your LLM context window is only 128k tokens and you need to pass 150k tokens, how would you handle it?

### 70. What techniques would you use: Map-Reduce, re-ranking, summarization, or switching to long-context models?

---

## System Design Questions

### 71. Walk me through all the steps to build a production-grade RAG system for a chatbot

### 72. How would you handle a query like "What is the expense of this month?" in your RAG system?

### 73. Would you preprocess the query before passing it to the retriever?

### 74. How do you handle metadata filtering in queries?

---

## PostgreSQL & Vector Extensions

### 75. Are you aware of PostgreSQL's pgvector extension?

### 76. From which PostgreSQL version can you store vectors?

### 77. Do you need to create an extension first before storing vectors in PostgreSQL?

---

## LangGraph & Multi-Agent Questions

### 78. Have you heard about LangGraph? Have you worked with it?

### 79. How do you define nodes, edges, and state in LangGraph?

### 80. What is the advantage of using cycles in LangGraph?

### 81. Can you explain conditional edges in LangGraph?

### 82. How does persistence work in LangGraph?

### 83. How do you build a multi-agent system with an orchestrator?

### 84. How do agents communicate with each other in a multi-agent system?

### 85. What is the memory component in multi-agent systems?

---

## Additional Advanced Questions

### 86. If data is stored accurately but the system cannot extract proper information, what could be the issue?

### 87. What solutions would you use: prompt engineering, different retrievers, or other methodologies?

### 88. Have you heard about diffusion or hybrid retrievers?

### 89. What is the difference between RAG and agents? When would you use each?

### 90. If you need to process 150k tokens but your LLM only supports 128k context window, what strategies would you use?

### 91. What is the "Lost in the Middle" problem and how do you handle it?

### 92. When would you use Map-Reduce vs Re-ranking vs Summarization?

### 93. What are the trade-offs between cost and accuracy when handling large contexts?

### 94. How do you implement self-correction in LangGraph?

### 95. What is a "Critic" node and how does it work?

### 96. How do you combine keyword search (BM25) with vector search?

### 97. What is Cohere Re-ranker and when would you use it?

### 98. How do you create a "Golden Dataset" for evaluation?

### 99. What is a confidence score and how do you use it in human-in-the-loop systems?

### 100. How do you fine-tune prompts based on human feedback?

---

## Notes

- Questions are organized by topic for easier reference
- Some questions have follow-up sub-questions
- Technical depth varies from basic concepts to advanced implementation details
- Questions cover both theoretical knowledge and practical implementation experience
- Total of 100 interview questions covering RAG, LLMs, system design, and implementation


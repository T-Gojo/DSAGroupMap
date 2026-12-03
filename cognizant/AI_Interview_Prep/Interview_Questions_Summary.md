# Interview Questions Summary

**Compiled from 3 Interview Sessions**

---

## Project Background & Experience Questions

1. Can you introduce yourself and your experience?
2. What was the recent project you worked on?
3. Can you explain the Nevada unemployment bonus project in detail?
4. What was your specific role in the team?
5. How many team members were there and what were their roles?

---

## Technical Implementation Questions

### LLM & Model Selection

6. Which specific LLMs did you use for summarization and legal analysis?
7. Have you worked with any open-source models or only Gemini models?
8. Which LLM models have you used in your projects?
9. What embedding models have you used?
10. What is the vector size/dimension of the embedding model you used?
11. How do you decide which embedding model to use?

### Prompt Engineering

12. How did you design your prompts to ensure structured JSON output?
13. Can you give a specific example of a prompt you created and explain why you structured it that way?
14. How did you handle long input texts within your prompts?
15. How did you define fields in the prompt to get JSON format output?

### Data Processing & Architecture

16. What was the URL/architecture of your application?
17. What web framework did you use? (Flask, etc.)
18. How did you handle the cloud functions and trigger those pipelines?
19. Can you describe the Docker image deployment to Cloud Run?
20. How did you handle error handling, logging, and scaling in Cloud Functions?

---

## RAG (Retrieval-Augmented Generation) Questions

### RAG Fundamentals

21. What is RAG according to you? Explain all the components.
22. Why do we prefer RAG over fine-tuning?
23. What are the advantages of RAG compared to fine-tuning an LLM model?

### Similarity Search & Retrieval

24. Why use cosine similarity only? Why not any other similarity metric?
25. How does cosine similarity work and how does dot product work?
26. What are the differences between cosine similarity and dot product?
27. What is the use of a retriever?
28. Which retriever did you use in your project?
29. How does the retriever fetch the documents?

---

## Data Extraction & Processing Questions

### PDF & Document Handling

30. What tools did you use for PDF extraction? (PDFMiner, etc.)
31. If there is unstructured data and images in the PDF, what would you do?
32. What if the PDF contains tables?
33. How does PDFMiner extract text from tables?
34. Does it create JSON or extract plain text?
35. Have you used PDFMiner and Tabula libraries?

### Chunking Strategy

36. What was your chunk size?
37. Was it in characters or tokens?
38. What was the overlap size?
39. Why did you choose that specific chunk size?
40. What is the standard overlap percentage?
41. How did you decide the chunk size - based on embedding model vector dimension or other factors?
42. Why 2000-3000 characters specifically?

---

## Vector Database & Storage Questions

43. Which vector store/database did you use?
44. What is the difference between a vector store and a vector database?
45. After converting to embeddings, what did you do?
46. Why can't we store vectors in SQL database or normal NoSQL database?
47. Do we have the option to store vectors in SQL database? Is it possible?
48. Do we have a data type to store vectors in SQL database?
49. What about PostgreSQL's pgvector extension?
50. What metadata were you storing with the embeddings?

---

## Model Parameters & Configuration

51. Where do we define top K and where do we define top P?
52. Do we define top K in the LLM model or in the retriever?
53. Where do we define temperature and top P?
54. What are the differences between defining parameters in retriever vs LLM?

---

## Query Processing Questions

55. When a user asks a question like "What is the expense of this one?", do you directly pass the query to the retriever?
56. Is there any step before passing the query to the retriever?
57. Which embedding model do you use for the user query?
58. If the user's query is small but you chunked data into 2000 characters, do you use a different embedding model?
59. Do you use the same embedding model for both queries and documents?

---

## Evaluation & Testing Questions

### Evaluation Metrics

60. How were you evaluating your application?
61. What if the data is accurate but the LLM is not extracting proper information - what approach would you use?
62. What evaluation techniques or frameworks are you aware of for LLM-based applications?
63. Have you heard about LLM-as-a-judge?
64. What evaluation metrics are there for the retrieval part?
65. What evaluation metrics are there for the generation part?
66. Are you aware of RAGAS metrics?
67. What about metrics like completeness, coherence, fluency, helpfulness?
68. Do you know about Recall@K, Precision@K, Mean Reciprocal Rank (MRR)?
69. Have you heard about RAG Fusion?
70. Have you heard about re-ranking?
71. Do you know any re-ranking models?

### Optimization & Improvement

72. If data is accurate but extraction is not proper, what is the issue and what solution would you use?
73. Should you focus on prompt engineering or other retrievers?
74. Would you use hybrid retrievers?
75. How would you handle hallucinations in LLM responses?

---

## Security & Data Handling Questions

76. How did you handle PII (Personally Identifiable Information)?
77. What PII masking techniques did you use?
78. How did you ensure data privacy in your prompts and storage?
79. What security measures did you implement to protect sensitive transcript data in GCP?

---

## Coding Challenge Questions

80. **Longest Substring Without Repeating Characters Problem:**
    - Given input "abcabcbb", find the length of longest substring without repeating characters
    - Can you explain your approach?
    - Can you do it without a for loop?
    - Can you reduce the number of variables in your code?
    - What is your approach/algorithm? (Sliding window)
    - Why is the answer 3?
    - How does the algorithm handle repeated characters?

---

## Production & Deployment Questions

81. What are all the steps you would follow for building a production-grade RAG system?
82. How did you integrate the vector database endpoints with the LLM?
83. How did you adjust parameters like temperature, top P, and top K?
84. What was the whole RAG system architecture you built?

---

## Additional Technical Concepts

85. What is the difference between a RAG application and a non-RAG application?
86. Why was your application not a typical RAG application?
87. How big were the transcript file sizes you worked with?
88. How did you handle large transcripts (300-400 lines)?
89. Did you implement any chunking or splitting strategies for large texts?

---

**Total Questions: 89**

**Interview Focus Areas:**
- RAG Architecture & Implementation (30%)
- Data Processing & Chunking (15%)
- Model Selection & Configuration (15%)
- Evaluation & Optimization (15%)
- Vector Databases & Storage (10%)
- Security & PII Handling (5%)
- Coding Challenges (5%)
- Production Deployment (5%)

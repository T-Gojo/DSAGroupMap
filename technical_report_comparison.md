# Technical Report Comparison

**Comparison Report: DeepSeek V3 vs. Qwen3 Technical Reports**

This report provides a comparative analysis of the technical reports for DeepSeek V3 and Qwen3, highlighting their key differences in architecture, training methodologies, unique features, and performance.

**1. Model Overview and Scale**
*   **DeepSeek V3:** DeepSeek V3 is presented as a Mixture-of-Experts (MoE) language model, featuring a total of 671 billion parameters, with 37 billion activated parameters per token.
*   **Qwen3:** Qwen3 encompasses a series of large language models (LLMs) with both dense and Mixture-of-Expert (MoE) architectures, ranging in parameter scale from 0.6 billion to 235 billion. Its flagship model, Qwen3-235B-A22B, is an MoE model with 235 billion total parameters and 22 billion activated parameters per token.

**Key Difference:** DeepSeek V3's primary model boasts a significantly larger total parameter count (671B vs. 235B) and a higher number of activated parameters (37B vs. 22B) in its flagship MoE configuration compared to Qwen3. Qwen3, however, offers a more diverse family of models, including both dense and MoE architectures across a wider range of scales, catering to various deployment scenarios.

**2. Architecture**
*   **DeepSeek V3:**
    *   **Attention Mechanism:** Adopts Multi-head Latent Attention (MLA), which is designed to reduce Key-Value (KV) cache during inference and activation memory during training, while maintaining performance comparable to standard Multi-Head Attention (MHA).
    *   **MoE Implementation:** Utilizes the DeepSeekMoE architecture, featuring 1 shared expert and 256 routed experts. For each token, 8 experts are activated, and a node-limited routing ensures tokens are sent to a maximum of 4 nodes.
    *   **Load Balancing:** Pioneers an auxiliary-loss-free strategy for load balancing, which minimizes performance degradation by dynamically adjusting a bias term for each expert. A complementary sequence-wise balance loss with an extremely small value is also used to prevent extreme imbalance within single sequences. DeepSeek V3 explicitly states that it does not drop any tokens during training or inference.
*   **Qwen3:**
    *   **Attention Mechanism:** Builds upon the Qwen2.5 architecture, incorporating Grouped Query Attention (GQA), SwiGLU, Rotary Positional Embeddings (RoPE), and RMSNorm with pre-normalization. A key enhancement is the introduction of QK-Norm to the attention mechanism to ensure stable training, and the removal of QKV-bias.
    *   **MoE Implementation:** Qwen3 MoE models consist of 128 total experts, with 8 activated experts per token. Notably, unlike its predecessor Qwen2.5-MoE, the Qwen3 MoE design *excludes* shared experts.
    *   **Load Balancing:** Employs a global-batch load balancing loss to encourage expert specialization.

**Key Differences:** DeepSeek V3's MLA is a distinct attention mechanism focused on memory and inference efficiency, while Qwen3 incorporates QK-Norm for training stability. DeepSeek V3 uses a hybrid shared/routed expert setup and an innovative auxiliary-loss-free load balancing strategy. In contrast, Qwen3's MoE models explicitly omit shared experts and rely on a global-batch load balancing loss.

**3. Training Process**
*   **DeepSeek V3:**
    *   **Pre-training Data:** Pre-trained on 14.8 trillion high-quality and diverse tokens, with an increased proportion of mathematical and programming samples. Its multilingual coverage is expanded beyond English and Chinese. It employs a document packing method and a Fill-in-Middle (FIM) strategy during pre-training.
    *   **Tokenizer:** Uses a Byte-level BPE tokenizer with an extended vocabulary of 128K tokens, optimized for multilingual compression efficiency.
    *   **Context Length Extension:** After the initial pre-training, DeepSeek V3 undergoes a two-stage context length extension using YaRN, expanding its context window progressively from 4K to 32K and then to 128K tokens.
    *   **Low-Precision Training:** A significant focus is on its FP8 mixed precision training framework. This includes fine-grained quantization (tile-wise for activations, block-wise for weights) and increased accumulation precision by promoting to CUDA Cores for FP32 accumulation.
    *   **Training Framework:** Utilizes the HAI-LLM framework, implementing 16-way Pipeline Parallelism (PP), 64-way Expert Parallelism (EP), and ZeRO-1 Data Parallelism (DP). It features the DualPipe algorithm for computation-communication overlap and custom efficient cross-node all-to-all communication kernels. Training is reported as "remarkably stable" without irrecoverable loss spikes or rollbacks.
    *   **Training Costs:** The total training cost for DeepSeek V3 is stated as 2.788 million H800 GPU hours, equating to approximately $5.576 million (at $2 per GPU hour).
    *   **Post-training:** Involves Supervised Fine-Tuning (SFT) and Reinforcement Learning (RL). A key technique is the distillation of reasoning capabilities from DeepSeek-R1, a long-Chain-of-Thought (CoT) model, into DeepSeek V3.
*   **Qwen3:**
    *   **Pre-training Data:** Pre-trained on an extensive dataset of approximately 36 trillion tokens, covering 119 languages and dialects. It employs a multi-modal approach to expand training data, including extracting text from PDFs and generating synthetic data using domain-specific models like Qwen2.5-Math and Qwen2.5-Coder.
    *   **Pre-training Stages:** Follows a three-stage strategy: a general stage, a reasoning stage to enhance STEM and coding abilities, and a long-context stage to increase its maximum context length to 32,768 tokens. It uses the ABF technique for RoPE and introduces YARN and Dual Chunk Attention (DCA) for a four-fold increase in inference sequence length capacity.
    *   **Tokenizer:** Uses Qwen's tokenizer, which is a byte-level BPE with a vocabulary size of 151,669.
    *   **Context Length Extension:** Achieves a maximum context length of 32,768 tokens during its third pre-training stage, with YARN and DCA allowing a four-fold inference capacity increase.
    *   **Low-Precision Training:** Not explicitly detailed as a core innovation with the same emphasis as DeepSeek V3's FP8 training.
    *   **Training Costs:** While not providing a total monetary or GPU-hour cost, the report emphasizes efficiency, particularly for smaller models through distillation, and notes "much cheaper" inference and training costs compared to Qwen2.5-72B-Base.
    *   **Post-training:** Employs a multi-stage approach to empower both "thinking" (reasoning) and "non-thinking" modes. It focuses on developing reasoning through long-CoT cold-start finetuning and reinforcement learning. A notable technique is "Strong-to-Weak Distillation," which leverages knowledge from larger models to build smaller-scale models efficiently.

**Key Differences:** Qwen3 utilizes a considerably larger pre-training dataset (36T vs. 14.8T tokens) and supports a much wider array of languages (119 vs. DeepSeek's expanded multilingual coverage). DeepSeek V3 highlights its FP8 mixed-precision training and a highly optimized distributed training framework (DualPipe) as core efficiency innovations. Qwen3 integrates long-context training directly into its pre-training process to 32K tokens, with further inference-time extrapolation using YARN/DCA, whereas DeepSeek V3 extends context after pre-training to 128K. Both models use distillation in post-training, but DeepSeek V3 focuses on distilling reasoning from a specialized model (DeepSeek-R1), while Qwen3 applies "Strong-to-Weak Distillation" for lightweight models.

**4. Key Innovations / Unique Features**
*   **DeepSeek V3:**
    *   **Auxiliary-Loss-Free Load Balancing:** A novel strategy for MoE models that adjusts expert bias terms dynamically, avoiding performance penalties associated with traditional auxiliary losses for load balancing.
    *   **Multi-Token Prediction (MTP):** A training objective that extends the prediction scope to multiple future tokens at each position, densifying training signals and improving data efficiency. It can also be repurposed for speculative decoding during inference.
    *   **FP8 Mixed Precision Training:** Successfully validated and implemented on an extremely large-scale model, leading to accelerated training and reduced GPU memory usage.
*   **Qwen3:**
    *   **Thinking Mode and Non-Thinking Mode:** A unified framework that integrates two distinct operating modes, allowing dynamic switching between complex, multi-step reasoning and rapid, context-driven responses within a single model.
    *   **Thinking Budget Mechanism:** Provides users with fine-grained control over the level of reasoning effort applied by the model during inference, enabling adaptive allocation of computational resources to balance latency and performance.
    *   **Strong-to-Weak Distillation:** A post-training technique specifically designed to optimize lightweight models by transferring knowledge and capabilities from larger, more advanced teacher models.

**Key Difference:** Qwen3 introduces novel user-controlled modes of operation ("thinking" and "non-thinking") and a "thinking budget" to manage inference-time reasoning depth and resource allocation. DeepSeek V3's innovations are primarily centered on enhancing the core training process itself through improved load balancing, a multi-token prediction objective, and advanced low-precision training techniques.

**5. Performance Highlights**
*   **DeepSeek V3:**
    *   **Overall:** Claims to be the strongest open-source base model, with performance comparable to leading closed-source models such as GPT-4o and Claude-3.5-Sonnet.
    *   **Code & Math:** Achieves state-of-the-art performance among non-long-CoT models, outperforming o1-preview on MATH-500 and ranking as the top-performing model for coding competition benchmarks like LiveCodeBench.
    *   **Multilingual:** Demonstrates superior performance in Chinese factual knowledge (C-SimpleQA) compared to its counterparts.
    *   **Open-Ended:** Achieves a win rate over 86% on Arena-Hard and outperforms both closed-source and open-source models on AlpacaEval 2.0, setting new benchmarks for open-source models.
*   **Qwen3:**
    *   **Overall:** Demonstrates state-of-the-art overall performance among open-source models in both thinking and non-thinking modes, and is highly competitive with closed-source models like OpenAI-o1, Gemini2.5-Pro, and GPT-4o.
    *   **Comparison to DeepSeek V3 (from Qwen3 report):** The Qwen3-235B-A22B flagship model claims to outperform DeepSeek-V3-Base on 14 out of 15 evaluation benchmarks, doing so with approximately 1/3 fewer total parameters and 2/3 fewer activated parameters.
    *   **Code & Math:** Excels in coding, mathematics, and agent-related tasks.
    *   **Multilingual:** Significantly expands multilingual support from 29 to 119 languages and dialects, enhancing global accessibility.

**Key Differences:** Both models assert state-of-the-art performance among open-source models and strong competitiveness with frontier closed-source models. A notable direct claim from the Qwen3 report is its flagship model's superior performance over DeepSeek V3 Base on most benchmarks with a smaller parameter count. DeepSeek V3 highlights its specific strengths in code and math among *non-long-CoT* models. Qwen3's extensive multilingual expansion to 119 languages is a particularly strong point.

**Conclusion**

DeepSeek V3 and Qwen3 both represent major strides in large language model technology. DeepSeek V3 focuses on optimizing foundational architectural components and training efficiencies, such as MLA, auxiliary-loss-free load balancing, Multi-Token Prediction, and a robust FP8 training framework. These innovations contribute to cost-effective training and impressive performance, particularly in code and mathematical reasoning.

In contrast, Qwen3 introduces groundbreaking user-centric features like its unified "thinking mode" and "non-thinking mode" with an adaptive "thinking budget". Its development emphasizes a vast pre-training dataset covering 119 languages and effective "Strong-to-Weak Distillation" for its model family. While DeepSeek V3 highlights its economical training costs, the Qwen3 report makes a direct assertion of its flagship model's superior performance over DeepSeek V3 Base on many benchmarks with a more efficient parameter footprint.

Ultimately, DeepSeek V3 pushes the boundaries of efficient and high-performing open-source LLMs through deep architectural and training optimizations. Qwen3 innovates by offering unprecedented user control over reasoning capabilities and achieving broad multilingual coverage. Both models are significant contributions to the open-source AI landscape.


---

**URL Context Metadata:**

```
url_metadata=[UrlMetadata(
  retrieved_url='https://arxiv.org/pdf/2505.09388',
  url_retrieval_status=<UrlRetrievalStatus.URL_RETRIEVAL_STATUS_SUCCESS: 'URL_RETRIEVAL_STATUS_SUCCESS'>
), UrlMetadata(
  retrieved_url='https://arxiv.org/pdf/2412.19437',
  url_retrieval_status=<UrlRetrievalStatus.URL_RETRIEVAL_STATUS_SUCCESS: 'URL_RETRIEVAL_STATUS_SUCCESS'>
)]
```

#!/usr/bin/env python3
"""
Generate 500 diverse test cases for the classifier benchmark
"""

import json
import random

# Base test cases
questions_short = [
    "What is {}?",
    "How do I {}?",
    "Can you explain {}?",
    "Why does {}?",
    "Where can I find {}?",
    "When should I use {}?",
    "Who invented {}?",
    "Which is better: {} or {}?",
    "Could you help me with {}?",
    "What's the difference between {} and {}?",
]

questions_medium = [
    "I'm trying to understand {}. Can you explain it in simple terms?",
    "What are the best practices for {}? I need some guidance.",
    "How can I implement {} in my project? Any suggestions?",
    "I'm getting an error with {}. How do I fix it?",
    "What tools do you recommend for {}?",
    "Can you walk me through the process of {}?",
    "I need help with {}. Where should I start?",
    "What's the most efficient way to {}?",
    "How do {} and {} compare in terms of performance?",
    "Could you provide examples of {} in real-world applications?",
]

questions_long = [
    "I've been working on a project that involves {} and I'm running into some issues. Specifically, I'm having trouble with {} and I've tried several approaches including {} but nothing seems to work. The error message I'm getting is quite cryptic and doesn't give me much information. I've searched online for solutions but most of the answers I found are outdated or don't apply to my specific situation. Could you help me understand what might be going wrong and suggest some debugging strategies? I would really appreciate any guidance you can provide on this matter.",
    "I'm currently learning about {} and I find it quite fascinating but also challenging. I've read several articles and watched some tutorials, but I still don't fully grasp the concept. The main thing I'm struggling with is understanding how {} relates to {} and when I should use one approach versus another. I've tried implementing some examples on my own, but I keep running into errors and I'm not sure if I'm doing it correctly. Could you explain this in a way that's easier to understand, perhaps with some practical examples that demonstrate the key concepts? I learn best through hands-on practice, so code examples would be particularly helpful.",
    "I need advice on choosing between {} and {} for my upcoming project. The project requirements include {} and I need to make sure I choose the right technology stack. I've done some research and both options seem viable, but they have different strengths and weaknesses. From what I understand, {} is better for {} while {} excels at {}. However, I'm also concerned about factors like community support, documentation quality, learning curve, and long-term maintainability. My team has experience with {} but we're open to learning new technologies if it makes sense for the project. What would you recommend given these considerations? Are there any other alternatives I should consider?",
]

acknowledgements_short = [
    "ok", "okay", "k", "kk", "hmm", "uh-huh", "yeah", "yep", "yup",
    "right", "sure", "got it", "gotcha", "I see", "alright", "cool",
    "nice", "great", "awesome", "perfect", "thanks", "thank you",
    "understood", "makes sense", "sounds good", "fair enough",
]

acknowledgements_medium = [
    "okay, I understand now",
    "that makes sense, thanks",
    "got it, I'll try that",
    "alright, sounds good to me",
    "yeah, I see what you mean",
    "hmm, interesting point",
    "right, I hadn't thought of that",
    "cool, that's helpful",
    "nice, I appreciate it",
    "perfect, exactly what I needed",
]

# Topics for questions
topics_tech = [
    "Python", "JavaScript", "React", "Node.js", "Docker", "Kubernetes",
    "machine learning", "deep learning", "neural networks", "transformers",
    "REST APIs", "GraphQL", "microservices", "serverless", "AWS", "Azure",
    "PostgreSQL", "MongoDB", "Redis", "Elasticsearch", "Kafka", "RabbitMQ",
    "Git", "CI/CD", "DevOps", "Agile", "Scrum", "TDD", "BDD",
    "authentication", "authorization", "JWT", "OAuth", "encryption",
    "async/await", "promises", "callbacks", "event loop", "closures",
    "recursion", "dynamic programming", "algorithms", "data structures",
    "binary trees", "hash tables", "graphs", "sorting", "searching",
]

# Typo variations
def add_typos(text, typo_rate=0.15):
    """Add realistic typos to text"""
    typo_map = {
        'the': 'teh', 'what': 'wht', 'that': 'taht', 'with': 'wiht',
        'this': 'tihs', 'have': 'hav', 'from': 'form', 'they': 'tehy',
        'would': 'wuld', 'there': 'ther', 'their': 'thier', 'about': 'abot',
        'which': 'wich', 'could': 'coud', 'people': 'ppl', 'because': 'bcuz',
        'through': 'thru', 'should': 'shud', 'know': 'no', 'think': 'thnk',
        'machine': 'machne', 'learning': 'lerning', 'explain': 'explan',
        'different': 'diferent', 'understand': 'undrstand', 'error': 'eror',
        'programming': 'programing', 'language': 'languge', 'function': 'funtion',
    }
    
    words = text.split()
    if random.random() < typo_rate:
        for i in range(len(words)):
            word_lower = words[i].lower()
            if word_lower in typo_map and random.random() < 0.3:
                words[i] = typo_map[word_lower]
    
    # Remove some punctuation
    result = ' '.join(words)
    if random.random() < typo_rate:
        result = result.replace('?', '').replace('.', '')
    
    return result

# Generate test cases
test_cases = []

# Add short questions (100 cases)
for _ in range(100):
    template = random.choice(questions_short)
    if '{}' in template:
        if template.count('{}') == 2:
            topic1, topic2 = random.sample(topics_tech, 2)
            question = template.format(topic1, topic2)
        else:
            topic = random.choice(topics_tech)
            question = template.format(topic)
    else:
        question = template
    
    # Add typos to some questions
    if random.random() < 0.2:
        question = add_typos(question)
    
    test_cases.append({"input": question, "expected": "YES"})

# Add medium questions (150 cases)
for _ in range(150):
    template = random.choice(questions_medium)
    topic = random.choice(topics_tech)
    # Count how many placeholders are in the template
    placeholder_count = template.count('{}')
    if placeholder_count > 1:
        topics_needed = random.sample(topics_tech, placeholder_count)
        question = template.format(*topics_needed)
    else:
        question = template.format(topic)
    
    if random.random() < 0.15:
        question = add_typos(question)
    
    test_cases.append({"input": question, "expected": "YES"})

# Add long questions (100 cases)
for _ in range(100):
    template = random.choice(questions_long)
    placeholder_count = template.count('{}')
    topics = random.sample(topics_tech, min(placeholder_count, len(topics_tech)))
    question = template.format(*topics)
    
    if random.random() < 0.1:
        question = add_typos(question, typo_rate=0.1)
    
    test_cases.append({"input": question, "expected": "YES"})

# Add short acknowledgements (100 cases)
for _ in range(100):
    ack = random.choice(acknowledgements_short)
    if random.random() < 0.2:
        ack = add_typos(ack)
    test_cases.append({"input": ack, "expected": "NO"})

# Add medium acknowledgements (50 cases)
for _ in range(50):
    ack = random.choice(acknowledgements_medium)
    if random.random() < 0.15:
        ack = add_typos(ack)
    test_cases.append({"input": ack, "expected": "NO"})

# Shuffle the test cases
random.shuffle(test_cases)

# Save to file
with open('test_cases_500.json', 'w') as f:
    json.dump(test_cases, f, indent=2)

print(f"Generated {len(test_cases)} test cases")
print(f"Questions (YES): {sum(1 for tc in test_cases if tc['expected'] == 'YES')}")
print(f"Acknowledgements (NO): {sum(1 for tc in test_cases if tc['expected'] == 'NO')}")

"""
LangGraph Advanced Demo: Customer Support with Advanced Features

New concepts demonstrated:
1. Cycles/Loops - Retry classification if confidence is low
2. Human-in-the-Loop - Approval before auto-resolving
3. Persistence - Save/resume ticket processing
4. Parallel Execution - Check KB and sentiment simultaneously
5. Memory - Track conversation history
6. Error Handling - Fallback mechanisms
"""

import os
from dotenv import load_dotenv
from typing import TypedDict, Literal, Annotated
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from operator import add

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3,
)

# Enhanced state with more fields
class TicketState(TypedDict):
    ticket: str
    category: str
    confidence: float
    classification_attempts: int  # Count of attempts (not accumulated list)
    solution: str
    sentiment: str
    priority: str
    route_to: str
    status: str
    response: str
    requires_approval: bool
    approved: bool
    error_count: int

KNOWLEDGE_BASE = {
    "technical": {
        "password reset": "Go to Settings > Security > Reset Password. Click 'Forgot Password' and follow email instructions.",
        "login issue": "Clear browser cache and cookies. Try incognito mode. If issue persists, reset your password.",
        "app crash": "Update to latest version. Clear app cache. Restart device. Reinstall if needed.",
    },
    "billing": {
        "refund": "Refunds are processed within 5-7 business days. Check your original payment method.",
        "charge": "Review your subscription plan in Account > Billing. Contact billing@company.com for disputes.",
        "invoice": "Download invoices from Account > Billing > Invoice History.",
    },
}

# Node 1: Classify with confidence score
def classify_ticket(state: TicketState) -> TicketState:
    """Classify ticket and return confidence score"""
    ticket = state["ticket"]
    attempts = state.get("classification_attempts", 0)
    
    prompt = f"""Classify this support ticket and provide confidence score.
    
    Ticket: {ticket}
    
    Respond in format:
    Category: [technical/billing/general]
    Confidence: [0-100]
    """
    
    try:
        response = llm.invoke(prompt)
        content = response.content.strip()
        
        # Parse response
        lines = content.split('\n')
        category = lines[0].split(':')[1].strip().lower()
        confidence = float(lines[1].split(':')[1].strip())
        
        print(f"📋 Attempt {attempts + 1}: Classified as {category} (Confidence: {confidence}%)")
        
        return {
            **state,
            "category": category,
            "confidence": confidence,
            "classification_attempts": attempts + 1,
            "status": "classified",
            "error_count": 0
        }
    except Exception as e:
        print(f"❌ Classification error: {e}")
        return {
            **state,
            "error_count": state.get("error_count", 0) + 1,
            "classification_attempts": attempts + 1
        }

# Node 2: Analyze sentiment (runs in parallel with KB search)
def analyze_sentiment(state: TicketState) -> dict:
    """Analyze customer sentiment for priority routing"""
    ticket = state["ticket"]
    
    prompt = f"""Analyze the sentiment of this support ticket.
    
    Ticket: {ticket}
    
    Respond with ONE word: positive, neutral, negative, or urgent"""
    
    try:
        response = llm.invoke(prompt)
        sentiment = response.content.strip().lower()
        
        # Set priority based on sentiment
        priority_map = {
            "urgent": "P0 - Critical",
            "negative": "P1 - High",
            "neutral": "P2 - Medium",
            "positive": "P3 - Low"
        }
        priority = priority_map.get(sentiment, "P2 - Medium")
        
        print(f"😊 Sentiment: {sentiment} → Priority: {priority}")
        
        # Only return the fields this node updates
        return {
            "sentiment": sentiment,
            "priority": priority
        }
    except Exception as e:
        print(f"⚠️ Sentiment analysis failed, defaulting to neutral")
        return {
            "sentiment": "neutral",
            "priority": "P2 - Medium"
        }

# Node 3: Search KB (runs in parallel with sentiment)
def search_knowledge_base(state: TicketState) -> dict:
    """Search KB for potential solution"""
    ticket = state["ticket"].lower()
    category = state["category"]
    
    if category in KNOWLEDGE_BASE:
        for keyword, solution in KNOWLEDGE_BASE[category].items():
            if keyword in ticket:
                print(f"✅ Solution found in KB: {keyword}")
                # Only return the fields this node updates
                return {
                    "solution": solution,
                    "requires_approval": True,
                    "status": "solution_found"
                }
    
    print(f"❌ No solution found in KB")
    return {
        "solution": "",
        "requires_approval": False,
        "status": "needs_routing"
    }

# Node 4: Human approval (REAL human-in-the-loop)
def request_approval(state: TicketState) -> TicketState:
    """Request human approval for auto-resolution"""
    print(f"\n{'='*70}")
    print(f"🤔 HUMAN APPROVAL REQUIRED")
    print(f"{'='*70}")
    print(f"\n📋 Ticket: {state['ticket']}")
    print(f"📂 Category: {state['category']}")
    print(f"📊 Confidence: {state['confidence']}%")
    print(f"😊 Sentiment: {state.get('sentiment', 'N/A')}")
    print(f"⚡ Priority: {state.get('priority', 'N/A')}")
    print(f"\n💡 Proposed Solution:")
    print(f"{state['solution']}")
    print(f"\n{'='*70}")
    
    # Real human input
    while True:
        decision = input("\n👤 Approve this solution? (yes/no/edit): ").strip().lower()
        
        if decision in ['yes', 'y']:
            print(f"✅ Approved! Auto-resolving ticket...")
            return {
                **state,
                "approved": True,
                "status": "approved"
            }
        elif decision in ['no', 'n']:
            print(f"❌ Rejected! Routing to human team...")
            return {
                **state,
                "approved": False,
                "status": "rejected"
            }
        elif decision == 'edit':
            print(f"\n📝 Enter custom solution (or press Enter to skip):")
            custom_solution = input().strip()
            if custom_solution:
                print(f"✅ Using custom solution!")
                return {
                    **state,
                    "solution": custom_solution,
                    "approved": True,
                    "status": "approved"
                }
            else:
                continue
        else:
            print(f"⚠️  Invalid input. Please enter 'yes', 'no', or 'edit'")

# Node 5: Route to team
def route_to_team(state: TicketState) -> TicketState:
    """Route to appropriate team with priority"""
    category = state["category"]
    priority = state.get("priority", "P2 - Medium")
    
    routing_map = {
        "technical": "Engineering Team",
        "billing": "Finance Team",
        "general": "Customer Success Team"
    }
    
    route_to = routing_map.get(category, "General Support")
    print(f"🎯 Routing to: {route_to} [{priority}]")
    
    return {
        **state,
        "route_to": route_to,
        "status": "routed"
    }

# Node 6: Generate response
def generate_response(state: TicketState) -> TicketState:
    """Generate final response"""
    ticket = state["ticket"]
    status = state["status"]
    
    if status == "approved":
        response = f"""Thank you for contacting support!

We found a solution for you:

{state['solution']}

Priority: {state.get('priority', 'Medium')}
Confidence: {state.get('confidence', 0)}%

If this doesn't resolve your issue, please reply and we'll escalate to our team.

Best regards,
Support Bot"""
    else:
        response = f"""Thank you for contacting support!

Your ticket has been forwarded to our {state['route_to']}.
Priority: {state['priority']}
A team member will respond based on priority level.

Ticket Category: {state['category']}
Sentiment: {state.get('sentiment', 'neutral')}
Reference: #{hash(ticket) % 10000}

Best regards,
Support Bot"""
    
    print(f"\n📧 Response generated")
    
    return {
        **state,
        "response": response,
        "status": "completed"
    }

# Conditional edges
def should_retry_classification(state: TicketState) -> Literal["classify", "parallel_analysis"]:
    """Retry if confidence is low and haven't tried too many times"""
    confidence = state.get("confidence", 0)
    attempts = state.get("classification_attempts", 0)
    errors = state.get("error_count", 0)
    
    # Retry if low confidence and less than 3 attempts
    if confidence < 60 and attempts < 3 and errors == 0:
        print(f"🔄 Low confidence ({confidence}%), retrying classification...")
        return "classify"
    
    print(f"✓ Proceeding with classification (attempts: {attempts}, confidence: {confidence}%)")
    return "parallel_analysis"

def needs_approval(state: TicketState) -> Literal["request_approval", "generate_response", "route_to_team"]:
    """Check if solution needs approval"""
    if state["status"] == "solution_found":
        return "request_approval"
    return "route_to_team"

def is_approved(state: TicketState) -> Literal["generate_response", "route_to_team"]:
    """Check if solution was approved"""
    if state.get("approved", False) and state["status"] == "approved":
        return "generate_response"
    return "route_to_team"

# Parallel node wrapper
def parallel_analysis(state: TicketState) -> TicketState:
    """Dummy node to trigger parallel execution"""
    print(f"\n🔀 Running parallel analysis (KB search + sentiment)...")
    return state

# Build the advanced graph
def create_advanced_support_graph():
    workflow = StateGraph(TicketState)
    
    # Add nodes
    workflow.add_node("classify", classify_ticket)
    workflow.add_node("parallel_analysis", parallel_analysis)
    workflow.add_node("search_kb", search_knowledge_base)
    workflow.add_node("analyze_sentiment", analyze_sentiment)
    workflow.add_node("request_approval", request_approval)
    workflow.add_node("route_to_team", route_to_team)
    workflow.add_node("generate_response", generate_response)
    
    # Entry point
    workflow.set_entry_point("classify")
    
    # Conditional: retry classification if low confidence (CYCLE/LOOP)
    workflow.add_conditional_edges(
        "classify",
        should_retry_classification,
        {
            "classify": "classify",  # Loop back
            "parallel_analysis": "parallel_analysis"
        }
    )
    
    # Parallel execution: KB search AND sentiment analysis
    workflow.add_edge("parallel_analysis", "search_kb")
    workflow.add_edge("parallel_analysis", "analyze_sentiment")
    
    # Both parallel nodes must complete before moving forward
    # Create a merge point after parallel execution
    workflow.add_node("merge_analysis", lambda state: state)
    
    # Both parallel nodes go to merge point
    workflow.add_edge("search_kb", "merge_analysis")
    workflow.add_edge("analyze_sentiment", "merge_analysis")
    
    # After merge, decide next step
    workflow.add_conditional_edges(
        "merge_analysis",
        needs_approval,
        {
            "request_approval": "request_approval",
            "route_to_team": "route_to_team",
            "generate_response": "generate_response"
        }
    )
    
    # Human-in-the-loop approval
    workflow.add_conditional_edges(
        "request_approval",
        is_approved,
        {
            "generate_response": "generate_response",
            "route_to_team": "route_to_team"
        }
    )
    
    workflow.add_edge("route_to_team", "generate_response")
    workflow.add_edge("generate_response", END)
    
    # Add persistence (checkpointing)
    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)

# Test with persistence
if __name__ == "__main__":
    app = create_advanced_support_graph()
    
    test_tickets = [
        "I NEED A REFUND NOW! This is unacceptable!",  # Urgent sentiment - will need approval
        "Can't login, maybe forgot password?",  # Low confidence classification
    ]
    
    for i, ticket in enumerate(test_tickets, 1):
        print(f"\n{'='*70}")
        print(f"🎫 TICKET #{i}: {ticket}")
        print('='*70)
        
        # Use thread_id for persistence - can resume later
        config = {"configurable": {"thread_id": f"ticket_{i}"}}
        
        result = app.invoke({
            "ticket": ticket,
            "category": "",
            "confidence": 0.0,
            "classification_attempts": 0,
            "solution": "",
            "sentiment": "",
            "priority": "",
            "route_to": "",
            "status": "new",
            "response": "",
            "requires_approval": False,
            "approved": False,
            "error_count": 0
        }, config)
        
        print(f"\n📊 FINAL RESULTS:")
        print(f"Status: {result['status']}")
        print(f"Category: {result['category']} (Confidence: {result['confidence']}%)")
        print(f"Sentiment: {result.get('sentiment', 'N/A')}")
        print(f"Priority: {result.get('priority', 'N/A')}")
        print(f"Classification Attempts: {result['classification_attempts']}")
        print(f"\n{result['response']}")
        print(f"\n{'='*70}\n")

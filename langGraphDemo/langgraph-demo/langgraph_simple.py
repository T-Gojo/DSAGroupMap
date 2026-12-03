"""
LangGraph Demo: Customer Support Ticket Router
Real-world use case: Automatically classify, attempt resolution, and route support tickets

Flow:
1. Classify ticket (technical, billing, general)
2. Check knowledge base for solution
3. If found -> Auto-resolve
4. If not found -> Route to appropriate team
5. Generate response
"""

import os
from dotenv import load_dotenv
from typing import TypedDict, Literal
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END

load_dotenv()

# Initialize LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3,
)

# Define the state that flows through the graph
class TicketState(TypedDict):
    ticket: str
    category: str
    solution: str
    route_to: str
    status: str
    response: str

# Simulated knowledge base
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
    "general": {
        "account": "Manage your account at Settings > Account. Update profile, preferences, and notifications.",
        "feature": "Check our feature roadmap at help.company.com/roadmap or submit feature requests.",
    }
}

# Node 1: Classify the ticket
def classify_ticket(state: TicketState) -> TicketState:
    """Classify ticket into technical, billing, or general"""
    ticket = state["ticket"]
    
    prompt = f"""Classify this support ticket into ONE category: technical, billing, or general.
    
    Ticket: {ticket}
    
    Respond with ONLY the category name (technical/billing/general)."""
    
    response = llm.invoke(prompt)
    category = response.content.strip().lower()
    
    print(f"📋 Classified as: {category}")
    
    return {
        **state,
        "category": category,
        "status": "classified"
    }

# Node 2: Search knowledge base
def search_knowledge_base(state: TicketState) -> TicketState:
    """Search KB for potential solution"""
    ticket = state["ticket"].lower()
    category = state["category"]
    
    # Simple keyword matching in KB
    if category in KNOWLEDGE_BASE:
        for keyword, solution in KNOWLEDGE_BASE[category].items():
            if keyword in ticket:
                print(f"✅ Solution found in KB: {keyword}")
                return {
                    **state,
                    "solution": solution,
                    "status": "resolved"
                }
    
    print(f"❌ No solution found in KB")
    return {
        **state,
        "solution": "",
        "status": "needs_routing"
    }

# Node 3: Route to team
def route_to_team(state: TicketState) -> TicketState:
    """Route to appropriate support team"""
    category = state["category"]
    
    routing_map = {
        "technical": "Engineering Team",
        "billing": "Finance Team",
        "general": "Customer Success Team"
    }
    
    route_to = routing_map.get(category, "General Support")
    print(f"🎯 Routing to: {route_to}")
    
    return {
        **state,
        "route_to": route_to,
        "status": "routed"
    }

# Node 4: Generate response
def generate_response(state: TicketState) -> TicketState:
    """Generate final response to customer"""
    ticket = state["ticket"]
    status = state["status"]
    
    if status == "resolved":
        response = f"""Thank you for contacting support!

We found a solution for you:

{state['solution']}

If this doesn't resolve your issue, please reply and we'll escalate to our team.

Best regards,
Support Bot"""
    else:
        response = f"""Thank you for contacting support!

Your ticket has been forwarded to our {state['route_to']}.
A team member will respond within 24 hours.

Ticket Category: {state['category']}
Reference: #{hash(ticket) % 10000}

Best regards,
Support Bot"""
    
    print(f"\n📧 Response generated")
    
    return {
        **state,
        "response": response
    }

# Conditional edge: decide next step after KB search
def should_route(state: TicketState) -> Literal["generate_response", "route_to_team"]:
    """Decide if we need to route or can auto-resolve"""
    if state["status"] == "resolved":
        return "generate_response"
    return "route_to_team"

# Build the graph
def create_support_graph():
    workflow = StateGraph(TicketState)
    
    # Add nodes
    workflow.add_node("classify", classify_ticket)
    workflow.add_node("search_kb", search_knowledge_base)
    workflow.add_node("route_to_team", route_to_team)
    workflow.add_node("generate_response", generate_response)
    
    # Add edges
    workflow.set_entry_point("classify")
    workflow.add_edge("classify", "search_kb")
    
    # Conditional edge based on KB search result
    workflow.add_conditional_edges(
        "search_kb",
        should_route,
        {
            "generate_response": "generate_response",
            "route_to_team": "route_to_team"
        }
    )
    
    workflow.add_edge("route_to_team", "generate_response")
    workflow.add_edge("generate_response", END)
    
    return workflow.compile()

# Test the system
if __name__ == "__main__":
    app = create_support_graph()
    
    # Test cases
    test_tickets = [
        "I can't login to my account, forgot my password",
        "I was charged twice this month, need a refund",
        "How do I change my profile picture?",
        "The mobile app keeps crashing on startup",
    ]
    
    for i, ticket in enumerate(test_tickets, 1):
        print(f"\n{'='*60}")
        print(f"🎫 TICKET #{i}: {ticket}")
        print('='*60)
        
        result = app.invoke({
            "ticket": ticket,
            "category": "",
            "solution": "",
            "route_to": "",
            "status": "new",
            "response": ""
        })
        
        print(f"\n📊 Final Status: {result['status']}")
        print(f"\n{result['response']}")
        print(f"\n{'='*60}\n")

from langgraph.graph import StateGraph, END
from core.agent_state import EngineState
from core.config import config
from agents.market_insight_agent import market_insight_node
from agents.strategy_planner_agent import strategy_planner_node
from agents.multimodal_cluster import multimodal_generation_node
from agents.optimizer_agent import optimization_node

def should_revise(state: EngineState):
    """
    Conditional edge logic: decide whether to revise the strategy or end the graph.
    """
    feedback = state.get("feedback_reflection")
    revisions = state.get("revision_count", 0)
    
    if feedback is not None and revisions < config.MAX_REVISIONS:
        print(f"\n[Condition] CTR is too low. Initiating revision {revisions}/{config.MAX_REVISIONS}. Going back to Strategy Planner...")
        return "revise"
    else:
        if feedback is not None:
            print(f"\n[Condition] Max revisions ({config.MAX_REVISIONS}) reached. Ending process.")
        else:
            print("\n[Condition] CTR is acceptable. Campaign Successful! Ending process.")
        return "end"

def build_engine():
    # 1. Initialize State Graph
    workflow = StateGraph(EngineState)
    
    # 2. Add Nodes
    workflow.add_node("market_insight", market_insight_node)
    workflow.add_node("strategy_planner", strategy_planner_node)
    workflow.add_node("multimodal_generation", multimodal_generation_node)
    workflow.add_node("optimization", optimization_node)
    
    # 3. Add Edges
    workflow.set_entry_point("market_insight")
    workflow.add_edge("market_insight", "strategy_planner")
    workflow.add_edge("strategy_planner", "multimodal_generation")
    workflow.add_edge("multimodal_generation", "optimization")
    
    # 4. Add Conditional Edges
    workflow.add_conditional_edges(
        "optimization",
        should_revise,
        {
            "revise": "strategy_planner",
            "end": END
        }
    )
    
    # 5. Compile Graph
    app = workflow.compile()
    return app

if __name__ == "__main__":
    print("=====================================================")
    print("🚀 Starting Marketing Automation Engine (MVP) 🚀")
    print("=====================================================")
    
    engine = build_engine()
    
    # Initial State for the MVP test
    initial_state = {
        "product_name": "Smart Posture Corrector",
        "target_platform": "TikTok",
        "revision_count": 0
    }
    
    # Run the graph
    for output in engine.stream(initial_state):
        # We can print intermediate state outputs here if needed
        for key, value in output.items():
            print(f"Finished node: {key}")
            
    print("\n=====================================================")
    print("✅ Engine Workflow Completed. ✅")
    print("=====================================================")

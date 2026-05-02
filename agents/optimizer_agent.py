from core.agent_state import EngineState
from tools.ads_metrics_fetcher import fetch_ads_metrics
from core.llm_client import get_llm
from langchain_core.messages import HumanMessage

def optimization_node(state: EngineState):
    print("\n[Node] --- CLOSED-LOOP OPTIMIZER AGENT ---")
    
    ctr = fetch_ads_metrics()
    
    llm = get_llm()
    prompt = f"""
    You are a marketing data analyst. 
    Our recent ad campaign for '{state['product_name']}' on '{state['target_platform']}' 
    using the strategy "{state['strategy_plan']}" resulted in a CTR (Click-Through Rate) of {ctr}%.
    
    If the CTR is below 2.0%, we need to revise the strategy.
    If the CTR is 2.0% or above, the campaign is successful.
    
    Format response as:
    NEEDS_REVISION: True/False
    REFLECTION: <Your detailed reflection and advice for next time>
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    content = response.content
    
    needs_revision = "True" in content.upper()
    reflection = content.split("REFLECTION:")[-1].strip() if "REFLECTION:" in content else content
    
    current_revisions = state.get("revision_count", 0)
    
    return {
        "ctr_metrics": ctr,
        "feedback_reflection": reflection if needs_revision else None,
        "revision_count": current_revisions + 1
    }

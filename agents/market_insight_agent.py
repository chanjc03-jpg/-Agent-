from core.agent_state import EngineState
from core.llm_client import get_llm
from tools.data_scraper import scrape_market_data
from langchain_core.messages import HumanMessage

def market_insight_node(state: EngineState):
    print("\n[Node] --- MARKET INSIGHT AGENT ---")
    product_name = state["product_name"]
    platform = state["target_platform"]
    
    raw_data = scrape_market_data(product_name, platform)
    
    llm = get_llm()
    prompt = f"""
    You are an expert market analyst for e-commerce.
    Analyze the following scraped data for '{product_name}' on '{platform}'.
    Identify the main market insights and specific consumer pain points.
    
    Scraped Data:
    {raw_data}
    
    Format your response exactly as:
    INSIGHTS: <summary of market insights>
    PAIN_POINTS: <comma-separated list of pain points>
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    content = response.content
    
    insights = "Default insights"
    pain_points = ["Price", "Quality"]
    
    if "INSIGHTS:" in content and "PAIN_POINTS:" in content:
        parts = content.split("PAIN_POINTS:")
        insights = parts[0].replace("INSIGHTS:", "").strip()
        pain_points_str = parts[1].strip()
        pain_points = [p.strip() for p in pain_points_str.split(',')]
        
    return {
        "market_insights": insights,
        "consumer_pain_points": pain_points
    }

import json
from core.agent_state import EngineState
from core.llm_client import get_llm
from langchain_core.messages import HumanMessage

def strategy_planner_node(state: EngineState):
    print("\n[Node] --- STRATEGY PLANNER AGENT ---")
    llm = get_llm()
    
    feedback = state.get("feedback_reflection", "")
    feedback_prompt = f"\nPREVIOUS CAMPAIGN FEEDBACK TO FIX: {feedback}\nPlease adjust the strategy and visuals accordingly." if feedback else ""
    
    prompt = f"""
    You are an expert e-commerce marketing strategist.
    Product: {state['product_name']}
    Platform: {state['target_platform']}
    Market Insights: {state['market_insights']}
    Consumer Pain Points: {state['consumer_pain_points']}{feedback_prompt}
    
    Create a marketing strategy and provide prompts for our multimodal generation team (image and video).
    Return your answer in VALID JSON format with exactly these two keys:
    "strategy_plan": "A concise paragraph explaining the script and strategy."
    "prompts_for_generation": {{"image": "Prompt for Midjourney/DALL-E", "video": "Prompt for Runway/Sora"}}
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    try:
        content = response.content.replace("```json", "").replace("```", "").strip()
        result = json.loads(content)
    except Exception as e:
        print(f"[Error] Failed to parse JSON from LLM: {e}")
        print(f"Raw Output: {response.content}")
        result = {
            "strategy_plan": "Highlight product quality and fast shipping based on insights.",
            "prompts_for_generation": {
                "image": f"High quality, aesthetic product photo of {state['product_name']}", 
                "video": f"Cinematic showcase of {state['product_name']}"
            }
        }
        
    return result

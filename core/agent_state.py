from typing import TypedDict, List, Dict, Any, Optional

class EngineState(TypedDict):
    # Input
    product_name: str
    target_platform: str # e.g., TikTok, Instagram, Amazon
    
    # Insights
    market_insights: Optional[str]
    consumer_pain_points: Optional[List[str]]
    
    # Strategy
    strategy_plan: Optional[str]
    prompts_for_generation: Optional[Dict[str, str]] # e.g., {"image": "...", "video": "..."}
    
    # Assets
    generated_assets: Optional[List[Dict[str, Any]]] # e.g., [{"type": "image", "url": "..."}]
    
    # Feedback & Optimization
    ctr_metrics: Optional[float]
    feedback_reflection: Optional[str]
    revision_count: int

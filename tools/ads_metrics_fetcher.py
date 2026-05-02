import random

def fetch_ads_metrics(campaign_id: str = "mock_campaign") -> float:
    """
    Mock function to simulate fetching Click-Through Rate (CTR) from an Ads platform.
    Returns a float representing the CTR percentage.
    """
    print(f"[Tool: AdsMetrics] Fetching CTR metrics for campaign {campaign_id}...")
    
    # Simulate a CTR between 0.5% and 5.0%
    ctr = round(random.uniform(0.5, 5.0), 2)
    print(f"[Tool: AdsMetrics] Returned CTR: {ctr}%")
    return ctr

import json
import random

def scrape_market_data(product_name: str, platform: str) -> str:
    """
    Mock function to simulate scraping trending keywords and comments from a given platform.
    """
    print(f"[Tool: Scraper] Scraping data for {product_name} on {platform}...")
    
    mock_data = {
        "TikTok": {
            "trending_tags": ["#lifehack", f"#{product_name.replace(' ', '')}trend", "#musthaves"],
            "competitor_comments": [
                "This broke after 2 days of use...",
                "Does it come in black? The current color is too bright.",
                "Shipping took forever, but the product is okay."
            ]
        },
        "Instagram": {
            "trending_tags": ["#aesthetic", "#lifestyle", f"#{product_name.replace(' ', '')}"],
            "competitor_comments": [
                "Looks so pretty in my room!",
                "Wish the packaging was more eco-friendly.",
                "A bit pricey but the quality is amazing."
            ]
        },
        "Amazon": {
            "trending_tags": ["best seller", "deal of the day"],
            "competitor_comments": [
                "2 stars. The manual is impossible to understand.",
                "5 stars. Works exactly as described.",
                "3 stars. Good, but the battery life could be better."
            ]
        }
    }
    
    platform_data = mock_data.get(platform, mock_data["TikTok"])
    
    return json.dumps(platform_data, indent=2)

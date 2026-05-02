import time

def generate_video(prompt: str) -> str:
    """
    Mock function to simulate calling a Video Generation API (like Runway or Pika).
    """
    print(f"[Tool: VideoGen] Generating video with prompt: '{prompt}'...")
    time.sleep(1.5) # Simulate API delay
    
    # Return a mock placeholder URL
    return "https://www.w3schools.com/html/mov_bbb.mp4"

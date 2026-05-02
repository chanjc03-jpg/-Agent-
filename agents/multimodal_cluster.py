from core.agent_state import EngineState
from tools.image_generator import generate_image
from tools.video_generator import generate_video

def multimodal_generation_node(state: EngineState):
    print("\n[Node] --- MULTIMODAL GENERATION CLUSTER ---")
    prompts = state.get("prompts_for_generation", {})
    
    assets = []
    if "image" in prompts and prompts["image"]:
        img_url = generate_image(prompts["image"])
        assets.append({"type": "image", "url": img_url, "prompt": prompts["image"]})
        
    if "video" in prompts and prompts["video"]:
        vid_url = generate_video(prompts["video"])
        assets.append({"type": "video", "url": vid_url, "prompt": prompts["video"]})
        
    return {"generated_assets": assets}

import httpx
import os
import json

BASE_URL = "http://localhost:8000/api"

def test_api():
    # 1. Upload
    print("Testing Upload...")
    if not os.path.exists("test_image.png"):
        print("Error: test_image.png not found")
        return
        
    with open("test_image.png", "rb") as f:
        files = {"file": ("test_image.png", f, "image/png")}
        resp = httpx.post(f"{BASE_URL}/upload", files=files)
        
    if resp.status_code != 200:
        print(f"Upload Failed: {resp.text}")
        return
        
    data = resp.json()
    image_id = data["image_id"]
    print(f"Upload Success. ID: {image_id}")
    
    # 2. Analyze
    print("Testing Analysis...")
    payload = {"image_id": image_id, "stress_threshold": 0.5}
    resp = httpx.post(f"{BASE_URL}/analyze", json=payload)
    
    if resp.status_code != 200:
        print(f"Analysis Failed: {resp.text}")
        return
        
    res_data = resp.json()
    print("Analysis Success:")
    print(json.dumps(res_data, indent=2))
    print("\n✓ INTEGRATION TESTS PASSED")

if __name__ == "__main__":
    test_api()

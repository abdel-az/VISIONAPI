import json
import requests

# Run inference on an image
url = "https://predict.ultralytics.com"

headers = {"x-api-key": "3158afb67a3cb169ead2892ac9279b8e947a04f907"}
data = {"model": "https://hub.ultralytics.com/models/QyrmatwtVHDDm4ElziW3", "imgsz": 640, "conf": 0.25, "iou": 0.45}
with open("C:/Users/PC/Downloads/WhatsApp Image 2025-12-30 at 15.19.09.jpeg", "rb") as f:
	response = requests.post(url, headers=headers, data=data, files={"file": f})

# Check for successful response
response.raise_for_status()

# Print inference results
print(json.dumps(response.json(), indent=2))
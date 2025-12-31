


import os
import json
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response


def classify_code(Image_path):

    url = "https://predict.ultralytics.com"

    headers = {"x-api-key": "3158afb67a3cb169ead2892ac9279b8e947a04f907"}
    data = {"model": "https://hub.ultralytics.com/models/QyrmatwtVHDDm4ElziW3", "imgsz": 640, "conf": 0.25, "iou": 0.45}
    with open(Image_path, "rb") as f:
        response = requests.post(url, headers=headers, data=data, files={"file": f})

    # Check for successful response
    response.raise_for_status()

    # Print inference results
    return response.json()

# ✅ Proper DRF view
@api_view(["POST"])
def apicodebert(request):
    code = request.data.get("path", "")
    label = classify_code(code)
    return Response({"label": label})

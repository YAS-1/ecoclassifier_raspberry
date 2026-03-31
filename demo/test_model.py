import requests
from camera import capture_image
from motors import initialize_servo, execute_action

MODEL_URL = "http://192.168.178.221:5001/predict"
BACKEND_URL = "http://192.168.178.221:5000/api/events"

initialize_servo()

# Step 1: Capture image
image_path = capture_image()

# Step 2: Send to model
with open(image_path, "rb") as f:
    response = requests.post(
        MODEL_URL,
        files={"file": f}
    )

result = response.json()

print("Model Response:")
print(result)

category = result["category"]
confidence = result["confidence"]

# Step 3: Execute motor action
execute_action(category)

# Step 4: Send to backend 🔥
try:
    backend_response = requests.post(
        BACKEND_URL,
        json={
            "category": category,
            "confidence": confidence
        }
    )
    print("→ Sent to backend:", backend_response.status_code)
except Exception as e:
    print("→ Backend error:", e)
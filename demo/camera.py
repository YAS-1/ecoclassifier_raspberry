# print("🚀 test_camera.py started")

# from picamera2 import Picamera2
# import time

# print("📸 Initializing camera...")
# cam = Picamera2()

# cam.configure(cam.create_still_configuration())

# print("▶ Starting...")
# cam.start()

# time.sleep(2)

# print("📷 Capturing...")
# cam.capture_file("capture.jpg")

# cam.stop()

# print("✅ Saved capture.jpg")

from picamera2 import Picamera2
import time

def capture_image(path="capture.jpg"):
    picam2 = Picamera2()

    # Use full sensor resolution
    picam2.configure(picam2.create_still_configuration(
        main={"size": (3280, 2464)}
    ))

    picam2.start()
    time.sleep(2)

    picam2.capture_file(path)
    picam2.stop()

    print(f"Image saved: {path}")
    return path
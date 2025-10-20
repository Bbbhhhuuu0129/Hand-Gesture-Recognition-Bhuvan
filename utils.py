import numpy as np

def get_gesture_name(landmarks):
    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    middle_tip = landmarks[12]
    ring_tip = landmarks[16]
    pinky_tip = landmarks[20]
    wrist = landmarks[0]

    dist_index = np.linalg.norm(index_tip - wrist)
    dist_pinky = np.linalg.norm(pinky_tip - wrist)
    dist_thumb = np.linalg.norm(thumb_tip - wrist)

    if dist_index < 0.1 and dist_pinky < 0.1:
        return "Fist ✊"
    elif dist_thumb > dist_index and dist_thumb > dist_pinky:
        return "Thumbs Up 👍"
    elif dist_thumb < dist_index / 2:
        return "Thumbs Down 👎"
    elif dist_index > 0.2 and dist_pinky > 0.2:
        return "Open Palm ✋"
    else:
        return "Unknown 🤚"

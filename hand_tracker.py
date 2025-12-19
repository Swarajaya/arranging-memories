import cv2
import mediapipe as mp
import math

class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

    def process(self, frame):
        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)

        data = {
            "pinch": None,
            "spread": False,
            "fist": False,
            "move_x": 0
        }

        if result.multi_hand_landmarks:
            hand = result.multi_hand_landmarks[0]
            lm = hand.landmark

            thumb = (int(lm[4].x * w), int(lm[4].y * h))
            index = (int(lm[8].x * w), int(lm[8].y * h))
            middle = (int(lm[12].x * w), int(lm[12].y * h))
            wrist = (int(lm[0].x * w), int(lm[0].y * h))

            # Pinch distance
            pinch_dist = math.hypot(index[0]-thumb[0], index[1]-thumb[1])
            data["pinch"] = pinch_dist

            # Spread detection (open hand)
            spread_dist = math.hypot(index[0]-middle[0], index[1]-middle[1])
            if spread_dist > 80:
                data["spread"] = True

            # Fist detection
            fist_dist = math.hypot(index[0]-wrist[0], index[1]-wrist[1])
            if fist_dist < 120:
                data["fist"] = True

            # Horizontal movement
            data["move_x"] = lm[9].x - 0.5

            # Visuals
            cv2.circle(frame, thumb, 6, (255,255,255), -1)
            cv2.circle(frame, index, 6, (255,255,255), -1)
            cv2.line(frame, thumb, index, (200,200,200), 2)

        return data, frame

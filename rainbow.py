from piwars_bot import Robot
from piwars_bot_controller import PiWarsController
from piwars_bot_display import RobotDisplay
import cv2
import numpy as np

def npcol(r, g, b):
    return np.array([r,g,b], np.uint8)

def compute_contours(cnts):
    """Centroid stuff"""
    # find the largest contour in the mask, then use
    # it to compute the minimum enclosing circle and
    # centroid
    c = max(cnts, key=cv2.contourArea)
    ((x, y), radius) = cv2.minEnclosingCircle(c)
    M = cv2.moments(c)
    center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))
    return center, radius, (x, y)

def setup_camera():
    camera = PiCamera()
    camera.resolution = (320, 240)
    time.sleep(2)
    camera.shutter_speed = camera.exposure_speed
    camera.exposure_mode = "off"
    gain = camera.awb_gains
    camera.awb_mode = "off"
    camera.awb_gains = gain

    camera.vflip = True
    stream = PiRGBArray(camera, size=(320, 240))
    return camera, stream

def get_contours(frame, mask):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    inrange = mask(hsv)
    kernel = np.ones((5,5),np.uint8)
    mask = cv2.morphologyEx(inrange, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    # find contours in the mask and initialize the current
    # (x, y) center of the object
    cnts = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[-2]
    center = None

    if len(cnts) > 0:
        center, radius, (x, y) = compute_contours(cnts)
        return x, y
    return None

def get_red_mask(hsv_image):
    mask1 = cv2.inRange(hsv_image, npcol(165, 30, 80), npcol(180, 230, 255))
    mask2 = cv2.inRange(hsv_image, npcol(0, 30, 80), npcol(15, 230, 255))
    return cv2.bitwise_or(mask1, mask2)

def get_green_mask(hsv_image):
    # hue range green - 45 - 75
    return cv2.inRange(hsv_image, npcol(45, 30, 80), npcol(75, 240, 255))

def get_blue_mask(hsv_image):
    # hue range blue  - 80 - 145
    return cv2.inRange(hsv_image, npcol(80, 30, 80), npcol(145, 240, 255))

def get_yellow_mask(hsv_image):
    # hue range yellow - 20 - 40
    return cv2.inRange(hsv_image, npcol(20, 30, 80), npcol(40, 240, 255))

# fiddles
SPEED = 100


class Rainbow:
    def __init__(self):
        self.mode_sequence = [
            'seeking_red',
            'guage_distance',
            'driving_at_red',
            'return_distance',
            'seeking_blue',
            'driving_at_blue',
            'return_distance',
            'seeking_yellow',
            'driving_at_yellow',
            'return_distance',
            'seeking_green',
            'driving_at_green',
            'return_distance',
        ]
        self.current_mode = 0
        self.return_distance = 0
        self.robot = None
        self.hw = 160  # This is the horizontal middle

    def seeking_red(self, frame):
        mask = get_red_mask
        position = get_contours(frame, mask)
        # If we got nothing - start turning - left
        if not position:
            print("Nothing found. Driving left")
            self.robot.set_left(-100)
            self.robot.set_right(100)
        elif position[0] < hw - 45:
            print("To the right - driving right")
            self.robot.set_left(100)
            self.robot.set_right(-100)
        elif position[0] > hw + 45:

    def run(self):
        # setup the robot
        camera, stream = setup_camera()
        with Robot() as robot:
            self.robot = robot
            camera_frames = camera.capture_continuous(stream, format='bgr', use_video_port=True):
            # while we can run
            for _c in camera_frames:
                frame = stream.array
                x, y =  self.process_frame(frame)


if __name__ == "__main__":
    main()
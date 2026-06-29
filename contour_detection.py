import base64
import cv2
import numpy as np

from numpy import pi, array


class Stack:
    def __init__(self):
        self._list = []

    def __iter__(self):
        return iter(self._list)

    def peek(self) -> tuple[int, int]:
        return self._list[-1]

    def append(self, item: tuple[int, int]) -> None:
        if not len(self._list):
            self._list.append(item)
        else:
            peek_item = self.peek()
            if abs(peek_item[0] - item[0]) + abs(peek_item[1] - item[1]) > 4:
                self._list.append(item)


def finding_cars_on_screen(base64_str: base64) -> list[tuple[int, int]]:
    image = base64.b64decode(base64_str)
    np_arr = np.frombuffer(image, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    blurred = cv2.GaussianBlur(hsv, (3, 3), 0)

    lower_blue = array([115, 0, 75])
    upper_blue = array([135, 255, 255])

    mask = cv2.inRange(blurred, lower_blue, upper_blue)

    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_TC89_KCOS)

    circles = Stack()

    for cnt in contours:
        area = cv2.contourArea(cnt)
        perimeter = cv2.arcLength(cnt, closed=True)

        if perimeter == 0:
            continue

        circ_coef = (4 * pi * area) / (perimeter * perimeter)

        if 0.95 < circ_coef <= 1:
            _M = cv2.moments(cnt)

            if _M["m00"] != 0:
                cx = int(_M["m10"] / _M["m00"])
                cy = int(_M["m01"] / _M["m00"])

                if cy > 50:
                    circles.append((cx, cy))

    image_copy = image.copy()

    circles = list(circles)

    for x, y in circles:
        cv2.drawMarker(image_copy, (x, y), (0, 0, 255))

    cv2.imwrite(f'images/tested.png', image_copy)

    return circles

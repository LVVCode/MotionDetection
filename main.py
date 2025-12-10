import cv2
import numpy as np

import constants


def open_camera(index=constants.CAMERA_INDEX):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera")
    return cap

def create_background_subtractor():
    return cv2.createBackgroundSubtractorMOG2(
        history=constants.HISTORY,
        varThreshold=constants.VAR_THRESHOLD
    )

def clean_mask(mask, kernel_size):
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel)
    return mask

def detect_moving_objects(frame, subtractor):
    mask = subtractor.apply(frame)
    mask = clean_mask(mask, constants.KERNEL_SIZE)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return contours

def draw_objects(frame, contours):
    color_index = 0
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < constants.MIN_CONTOUR_AREA:
            continue


        x, y, w, h = cv2.boundingRect(contour)
        color = constants.COLORS[color_index % len(constants.COLORS)]
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 3)
        color_index += 1


    return frame


def main():
    camera = open_camera()
    subtractor = create_background_subtractor()


    while True:
        success, frame = camera.read()
        if not success:
            break

        contours = detect_moving_objects(frame, subtractor)
        frame = draw_objects(frame, contours)

        cv2.imshow("Camera. To exit push ESC", frame)

        if cv2.waitKey(1) == 27: # ESC
             break


    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()



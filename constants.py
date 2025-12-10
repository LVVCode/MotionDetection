CAMERA_INDEX = 0         # constant function number of camera
MIN_CONTOUR_AREA = 1500  # function OpenCV is used to calculate the area of a given contour
HISTORY = 300            # parameter determines the number of previous frames used to build the background model
VAR_THRESHOLD = 40       # the threshold on the squared Mahalanobis distance between a pixel and the background model
KERNEL_SIZE = 5          # the width and height of this kernel matrix


# Colors for bounding boxes
COLORS = [
(0, 255, 0),     # green
(0, 0, 255),     # red
(255, 0, 0),     # blue
(0, 255, 255),   # yellow
(255, 0, 255),   # purple
(255, 255, 0),   # cyan
(150, 150, 255), # pink
]
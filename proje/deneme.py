import cv2
import numpy as np
from PIL import ImageGrab
from yolov8 import YOLOv8

# Define screen dimensions (optional, adjust if needed)
screen_width = 1024
screen_height = 768

# Load YOLOv8 object detector model
model_path = "models/son.onnx"  # Assuming your model is in a 'models' folder
yolov8_detector = YOLOv8(model_path, conf_thres=0.3, iou_thres=0.3)

# Initialize window name
window_name = "Object Detection with Selection"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

# Function to draw object bounding boxes and track points
def draw_objects(frame, center_x, center_y, object_centers, selected_idx=-1):
    """
    Draws object bounding boxes, track points, and highlights the selected object.

    Args:
        frame: The image frame to draw on.
        center_x: X-coordinate of the frame center.
        center_y: Y-coordinate of the frame center.
        object_centers: List of tuples containing (x, y) coordinates for detected objects.
        selected_idx: Index of the selected object in the object_centers list (defaults to -1 for no selection).

    Returns:
        The image frame with drawn objects and track points.
    """

    for i, (obj_x, obj_y) in enumerate(object_centers):
        color = (0, 0, 255)  # Blue for detected objects
        if i == selected_idx:
            color = (0, 255, 255)  # Yellow for selected object

        # Draw lines and labels for object centers and track points
        cv2.line(frame, (center_x, center_y), (obj_x, obj_y), color, 1)
        cv2.putText(frame, f"({obj_x}, {obj_y})", (obj_x, obj_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

    # Draw center point with label
    cv2.putText(frame, f"({center_x}, {center_y})", (center_x, center_y - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    return frame

# Function for object selection via mouse click
def select_object(event, x, y, flags, param):
    """
    Handles mouse click events for object selection.

    Args:
        event: OpenCV mouse event type.
        x: X-coordinate of the mouse click.
        y: Y-coordinate of the mouse click.
        flags: OpenCV mouse event flags.
        param: Additional parameters passed to the callback function.
    """

    global selected_object_idx, object_centers  # Access global variables

    if event == cv2.EVENT_LBUTTONDOWN:
        for i, (box_x1, box_y1, box_x2, box_y2) in enumerate(boxes):
            if class_ids[i] == 5 and box_x1 < x < box_x2 and box_y1 < y < box_y2:
                selected_object_idx = i
                object_centers[i] = (int((box_x1 + box_x2) / 2), int((box_y1 + box_y2) / 2))
                break

# Initialize global variables
selected_object_idx = -1  # Index of selected object (initially none)
object_centers = []  # List to store detected object centers

# Set mouse callback function
cv2.setMouseCallback(window_name, select_object)

while True:
    # Capture screen image
    window_image = np.array(ImageGrab.grab(bbox=(0, 0, screen_width, screen_height)))
    window_image = cv2.cvtColor(window_image, cv2.COLOR_BGR2RGB)  # Convert for OpenCV

    # Calculate frame center
    center_x = int(screen_width / 2)
    center_y = int(screen_height / 2)

    # Draw center point marker

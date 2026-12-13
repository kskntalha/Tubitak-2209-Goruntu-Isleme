import cv2
import numpy as np
from PIL import ImageGrab
from yolov8 import YOLOv8
import serial
import time

class_names = ['person', 'bicycle', 'car', 'motorcycle', 'airplane', 'bus', 'train', 'truck', 'boat', 'traffic light',
               'fire hydrant', 'stop sign', 'parking meter', 'bench', 'bird', 'cat', 'dog', 'horse', 'sheep', 'cow',
               'elephant', 'bear', 'zebra', 'giraffe', 'backpack', 'umbrella', 'handbag', 'tie', 'suitcase', 'frisbee',
               'skis', 'snowboard', 'sports ball', 'kite', 'baseball bat', 'baseball glove', 'skateboard', 'surfboard',
               'tennis racket', 'bottle', 'wine glass', 'cup', 'fork', 'knife', 'spoon', 'bowl', 'banana', 'apple',
               'sandwich', 'orange', 'broccoli', 'carrot', 'hot dog', 'pizza', 'donut', 'cake', 'chair', 'couch',
               'potted plant', 'bed', 'dining table', 'toilet', 'tv', 'laptop', 'mouse', 'remote', 'keyboard',
               'cell phone', 'microwave', 'oven', 'toaster', 'sink', 'refrigerator', 'book', 'clock', 'vase',
               'scissors', 'teddy bear', 'hair drier', 'toothbrush']

# Create a list of colors for each class where each color is a tuple of 3 integer values
rng = np.random.default_rng(3)
colors = rng.uniform(0, 255, size=(len(class_names), 3))

ser = serial.Serial('COM4', 9600)

def draw_detections(image, boxes, scores, class_ids, mask_alpha=0.3, target_ids=[]):
    det_img = image.copy()

    img_height, img_width = image.shape[:2]
    font_size = min([img_height, img_width]) * 0.0006
    text_thickness = int(min([img_height, img_width]) * 0.001)

    det_img = draw_masks(det_img, boxes, class_ids, mask_alpha)

    # Draw bounding boxes and labels of detections
    for idx, (class_id, box, score) in enumerate(zip(class_ids, boxes, scores)):
        if idx in target_ids and class_id == 0:  # If this box is a target person containing backpack or knife
            color = (0, 255, 255)  # Yellow color for target persons
        else:
            color = colors[class_id]

        draw_box(det_img, box, color)

        label = class_names[class_id]
        caption = f'{label} {int(score * 100)}%'
        draw_text(det_img, caption, box, color, font_size, text_thickness)

    return det_img

def draw_box(image, box, color=(0, 0, 255), thickness=2):
    x1, y1, x2, y2 = box.astype(int)
    return cv2.rectangle(image, (x1, y1), (x2, y2), color, thickness)

def draw_text(image, text, box, color=(0, 0, 255), font_size=0.001, text_thickness=2):
    x1, y1, x2, y2 = box.astype(int)
    (tw, th), _ = cv2.getTextSize(text=text, fontFace=cv2.FONT_HERSHEY_SIMPLEX,
                                  fontScale=font_size, thickness=text_thickness)
    th = int(th * 1.2)

    cv2.rectangle(image, (x1, y1),
                  (x1 + tw, y1 - th), color, -1)

    return cv2.putText(image, text, (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, font_size, (255, 255, 255), text_thickness, cv2.LINE_AA)

def draw_masks(image, boxes, classes, mask_alpha=0.3):
    mask_img = image.copy()

    # Draw bounding boxes and labels of detections
    for box, class_id in zip(boxes, classes):
        color = colors[class_id]

        x1, y1, x2, y2 = box.astype(int)

        # Draw fill rectangle in mask image
        cv2.rectangle(mask_img, (x1, y1), (x2, y2), color, -1)

    return cv2.addWeighted(mask_img, mask_alpha, image, 1 - mask_alpha, 0)

# Ekran boyutlarını (isteğe bağlı) veya ekran kaydının boyutlarını ayarlayın
screen_width = 1920
screen_height = 1080

ed_x1 = 481
ed_y1 = 289
ed_x2 = 1438
ed_y2 = 828

x_merkez = 478
y_merkez = 269
x_max = 800
x_min = 278
y_max = 169
y_min = 369
loc=x_max

region_width = ed_x2 - ed_x1
region_height = ed_y2 - ed_y1

# YOLOv8 modeli için yol
model_path = "models\\yolov8m.onnx"
yolov8_detector = YOLOv8(model_path, conf_thres=0.3, iou_thres=0.3)

# Servo motor kontrolü için seri port ayarı
#ser = serial.Serial('COM8', 9600)  # Arduino'nun bağlı olduğu port ve baudrate'i ayarlayın

cv2.namedWindow("Tespit Edilen Nesneler", cv2.WINDOW_NORMAL)

def draw_objects(frame, center_x, center_y, object_center_x_list, object_center_y_list):
    # Koordinatları çiz
    for i in range(len(object_center_x_list)):
        cv2.line(frame, (center_x, center_y), (object_center_x_list[i], object_center_y_list[i]), (0, 0, 255), 1)
        cv2.putText(frame, f"({object_center_x_list[i]}, {object_center_y_list[i]})", (object_center_x_list[i], object_center_y_list[i] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

    # Orta noktanın koordinatlarını da göster
    cv2.putText(frame, f"({center_x}, {center_y})", (center_x, center_y - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    return frame
"""
def control_servo(target_x, target_y, screen_center_x, screen_center_y):
    # Hedef ile ekranın merkezi arasındaki farkı hesapla
    error_x = target_x - screen_center_x
    error_y = target_y - screen_center_y
    
    # Servo motor için komut oluştur
    command = f"{error_x},{error_y}\n"
    ser.write(command.encode())
"""
# Koordinatları saklamak için değişkenler
object_center_x_list = []
object_center_y_list = []

def map_val( x,  in_min,  in_max,  out_min,  out_max):
  return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min


while True:
    # Ekran görüntüsünü al
    window_image = np.array(ImageGrab.grab(bbox=(ed_x1, ed_y1, ed_x2, ed_y2)))
    window_image = cv2.cvtColor(window_image, cv2.COLOR_BGR2RGB)  # OpenCV için dönüştür
    
    # Çerçevenin merkezini bul
    center_x = int(region_width / 2)
    center_y = int(region_height / 2)

    # Çerçevenin ortasına bir '+' imleci çiz
    cv2.line(window_image, (center_x, center_y - 5), (center_x, center_y + 5), (0, 255, 0), 2)
    cv2.line(window_image, (center_x - 5, center_y), (center_x + 5, center_y), (0, 255, 0), 2)


    # Nesne yerelleştiricisini güncelle
    boxes, scores, class_ids = yolov8_detector(window_image)

    object_center_x_list.clear()
    object_center_y_list.clear()
    target_found = False
    target_ids = []
    distances = []

    for idx, (box, score, class_id) in enumerate(zip(boxes, scores, class_ids)):
        if class_id == 0:  # "person" sınıfı için 0 id'si kullanılır
            # Sınırlayıcı kutunun merkezini al
            x1, y1, x2, y2 = box
            person_width = x2 - x1
            person_height = y2 - y1
            object_center_x = int((x1 + x2) / 2)
            object_center_y = int((y1 + y2) / 2)
            person_box = (x1, y1, x2, y2)

        # person çerçevesinin içine backpack veya knife var mı kontrol et
            backpack_knife_area = 0
            for sub_box, sub_class_id in zip(boxes, class_ids):
                if sub_class_id in [67, 28]:  # "backpack" ve "knife" sınıfları için 24 ve 43 id'leri kullanılır
                    sub_x1, sub_y1, sub_x2, sub_y2 = sub_box

                # Intersection area calculation (assuming rectangles)
                    intersection_x1 = max(x1, sub_x1)
                    intersection_y1 = max(y1, sub_y1)
                    intersection_x2 = min(x2, sub_x2)
                    intersection_y2 = min(y2, sub_y2)

                # Check for any intersection between person and backpack/knife
                    if intersection_x1 < intersection_x2 and intersection_y1 < intersection_y2:
                        intersection_area = (intersection_x2 - intersection_x1) * (intersection_y2 - intersection_y1)
                        backpack_knife_area += intersection_area

        # Calculate the intersection ratio (instead of area ratio)
            person_area = person_width * person_height
            intersection_ratio = backpack_knife_area / person_area

            if intersection_ratio > 0:  # Any intersection is enough (you can adjust the threshold here)
                target_found = True
                target_ids.append(idx)  # Bu 'person' nesnesini hedef olarak işaretle
                distances.append((object_center_x, object_center_y))  # Merkezden uzaklığı kaydet
            object_center_x_list.append(object_center_x)
            object_center_y_list.append(object_center_y)

    if target_found:
        # En yakın hedefi bul
        distances = np.array(distances)
        center_point = np.array([center_x, center_y])
        dist = np.linalg.norm(distances - center_point, axis=1)
        nearest_idx = np.argmin(dist)
        nearest_target_x = distances[nearest_idx][0]
        nearest_target_y = distances[nearest_idx][1]

        # Servo motorları kontrol et
        #control_servo(nearest_target_x, nearest_target_y, center_x, center_y)
        ser.write(f"{(int)(nearest_target_x)},{(int)(nearest_target_y)}\n".encode())

    # Koordinatları çiz ve listeleri güncelle
    frame = draw_objects(window_image, center_x, center_y, object_center_x_list, object_center_y_list)

    combined_img = draw_detections(frame, boxes, scores, class_ids, target_ids=target_ids)
    cv2.imshow("Tespit Edilen Nesneler", combined_img)

    # Durdurmak için q tuşuna basın
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
ser.close()
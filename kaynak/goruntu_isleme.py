import cv2
import numpy as np
from PIL import ImageGrab
from yolov8 import YOLOv8

# Ekran boyutlarını (isteğe bağlı) veya ekran kaydının boyutlarını ayarlayın
screen_width = 1024
screen_height = 768

# YOLOv8 modeli için yol
model_path = "models\\son.onnx"
yolov8_detector = YOLOv8(model_path, conf_thres=0.3, iou_thres=0.3)

cv2.namedWindow("Tespit Edilen Nesneler", cv2.WINDOW_NORMAL)

def draw_objects(frame, center_x, center_y, object_center_x_list, object_center_y_list):

    # Koordinatları çiz
    for i in range(len(object_center_x_list)):
        cv2.line(frame, (center_x, center_y), (object_center_x_list[i], object_center_y_list[i]), (0, 0, 255), 1)
        cv2.putText(frame, f"({object_center_x_list[i]}, {object_center_y_list[i]})", (object_center_x_list[i], object_center_y_list[i] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

    # Orta noktanın koordinatlarını da göster
    cv2.putText(frame, f"({center_x}, {center_y})", (center_x, center_y - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    # Her yeni görüntüde önceki koordinatları temizle
    object_center_x_list = []
    object_center_y_list = []

    return frame, object_center_x_list, object_center_y_list

# Koordinatları saklamak için değişkenler
object_center_x_list = []
object_center_y_list = []

while True:
    # Ekran görüntüsünü al
    window_image = np.array(ImageGrab.grab(bbox=(0, 0, screen_width, screen_height)))
    window_image = cv2.cvtColor(window_image, cv2.COLOR_BGR2RGB)  # OpenCV için dönüştür
    

    # Çerçevenin merkezini bul
    center_x = int(screen_width / 2)
    center_y = int(screen_height / 2)

    # Çerçevenin ortasına bir '+' imleci çiz
    cv2.line(window_image, (center_x - 5, center_y), (center_x + 5, center_y), (0, 255, 0), 1)
    cv2.line(window_image, (center_x, center_y - 5), (center_x, center_y + 5), (0, 255, 0), 1)

     # Nesne yerelleştiricisini güncelle
    boxes, scores, class_ids = yolov8_detector(window_image)

    for box, score, class_id in zip(boxes, scores, class_ids):
        if class_id == 5:  # "person" sınıfı için 5 id'si kullanılır
            # Sınırlayıcı kutunun merkezini al
            x1, y1, x2, y2 = box
            object_center_x = int((x1 + x2) / 2)
            object_center_y = int((y1 + y2) / 2)

            # Nesne ile merkez arasındaki mesafeyi hesaplayın
            distance = ((object_center_x - center_x)**2 + (object_center_y - center_y)**2)**0.5

            # Koordinatları listeye ekle
            object_center_x_list.append(object_center_x)
            object_center_y_list.append(object_center_y)

    # Koordinatları çiz ve listeleri güncelle
    frame, object_center_x_list, object_center_y_list = draw_objects(window_image, center_x, center_y, object_center_x_list, object_center_y_list)

    combined_img = yolov8_detector.draw_detections(window_image)
    cv2.imshow("Tespit Edilen Nesneler", combined_img)


    # Durdurmak için q tuşuna basın
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()

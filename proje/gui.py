from PyQt5 import QtGui
from PyQt5.QtWidgets import QWidget, QApplication, QLabel, QVBoxLayout
from PyQt5.QtGui import QPixmap
import sys
import cv2
from PyQt5.QtCore import pyqtSignal, pyqtSlot, Qt, QThread
import numpy as np
from PIL import ImageGrab
from PyQt5 import QtWidgets,QtGui
from yolov8 import YOLOv8
import serial
import time

screen_width = 1024
screen_height = 768

ed_x1 = 481
ed_y1 = 289
ed_x2 = 1438
ed_y2 = 828

xsize = 956
ysize = 539

class VideoThread(QThread):
  change_pixmap_signal = pyqtSignal(np.ndarray)

  def __init__(self):
    super().__init__()
    self._run_flag = True

  def run(self):
    while self._run_flag:
      window_image = np.array(ImageGrab.grab(bbox=(ed_x1, ed_y1, ed_x2, ed_y2)))
      window_image = cv2.cvtColor(window_image, cv2.COLOR_BGR2RGB)  # OpenCV formatına dönüştür
      self.change_pixmap_signal.emit(window_image)
      # Add a small delay to avoid overwhelming CPU
      # Adjust the delay value as needed (in milliseconds)
      cv2.waitKey(1)

  def stop(self):
    """Sets run flag to False and waits for thread to finish"""
    self._run_flag = False
    self.wait()



class App(QWidget):
  def __init__(self):
    super().__init__()
    self.setWindowTitle("Qt live label demo")
    self.setGeometry(xsize, ysize, screen_width, screen_height)
    self.setMinimumSize(screen_width, screen_height)
    self.disply_width = screen_width
    self.display_height = screen_height
    # create the label that holds the image
    self.image_label = QLabel(self)
    self.image_label.resize(956, 539)
    # create a text label
    self.textLabel = QLabel('Kamera Görüntüsü')

    # create a vertical box layout and add the two labels
    vbox = QVBoxLayout()
    vbox.addWidget(self.image_label)
    vbox.addSpacing(-200)
    vbox.addWidget(self.textLabel)
    # set the vbox layout as the widgets layout
    self.setLayout(vbox)

    # create the video capture thread
    self.thread = VideoThread()
    # connect its signal to the update_image slot
    self.thread.change_pixmap_signal.connect(self.update_image)
    # start the thread
    self.thread.start()

  def closeEvent(self, event):
    self.thread.stop()
    event.accept()

  @pyqtSlot(np.ndarray)
  def update_image(self, cv_img):
    """Updates the image_label with a new opencv image"""
    qt_img = self.convert_cv_qt(cv_img)
    self.image_label.setPixmap(qt_img)

  def convert_cv_qt(self, cv_img):
    """Convert from an opencv image to QPixmap"""
    rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    h, w, ch = rgb_image.shape
    bytes_per_line = ch * w
    convert_to_Qt_format = QtGui.QImage(rgb_image.data, w, h, bytes_per_line, QtGui.QImage.Format_RGB888)
    p = convert_to_Qt_format.scaled(1024, 720, Qt.KeepAspectRatio)
    return QPixmap.fromImage(p)


if __name__ == "__main__":
  app = QApplication(sys.argv)
  a = App()
  a.show()
  sys.exit(app.exec_())

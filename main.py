import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QFrame, QLabel, QLineEdit, QPushButton, QFileDialog, QComboBox, QInputDialog
from PyQt5.QtCore import Qt
import PIL
from PIL import Image

class App(QMainWindow):

    def __init__(self):
        super().__init__()
        stylesheet = ""
        with open("style.css", "r") as f:
            stylesheet = f.read()
        self.title = 'JAK Image Compressor'
        self.left = 50
        self.top = 50
        self.compress_width = 0
        self.width = 400
        self.image_width = 0
        self.height = 600
        self.statusBar().showMessage("")
        self.statusBar().setObjectName('status')
        self.setFixedSize(self.width, self.height)
        self.setObjectName("main_window")
        self.setStyleSheet(stylesheet)
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
# ----------------------------- Main Window Start ----------------------------- #
        # Single Bubble #
        self.single_bubble = QFrame(self)
        self.single_bubble.setObjectName("bubble")
        self.single_bubble.move(50, 150)
        self.single_bubble.mousePressEvent = self.single_bubble_clicked
        
        self.single_bubble_heading = QLabel(self.single_bubble)
        self.single_bubble_heading.setObjectName("heading")
        self.single_bubble_heading.setText("Compress Single Image")
        self.single_bubble_heading.move(55, 8)

        self.single_bubble_para = QLabel(self.single_bubble)
        self.single_bubble_para.setObjectName("para")
        self.single_bubble_para.setText("Click here to Compress Single Image!")
        self.single_bubble_para.move(45, 37)

        # Directory Bubble #
        self.dir_bubble = QFrame(self)
        self.dir_bubble.setObjectName("bubble")
        self.dir_bubble.move(50, 325)
        self.dir_bubble.mousePressEvent = self.dir_bubble_clicked
        self.dir_bubble_heading = QLabel(self.dir_bubble)
        
        self.dir_bubble_heading = QLabel(self.dir_bubble)
        self.dir_bubble_heading.setObjectName("heading")
        self.dir_bubble_heading.setText("Compress Multiple Images")
        self.dir_bubble_heading.move(55, 8)

        self.dir_bubble_para = QLabel(self.dir_bubble)
        self.dir_bubble_para.setObjectName("para")
        self.dir_bubble_para.setText("Click here to Compress Multiple Images!")
        self.dir_bubble_para.move(45, 37)

        # Single Bubble Expand
        self.single_bubble_expand = QFrame(self)
        self.single_bubble_expand.setObjectName("bubble_expand")
        self.single_bubble_expand.move(50, 150)
        self.single_bubble_expand.setVisible(False)

        self.single_bubble_expand_back_arrow = QLabel(self.single_bubble_expand)
        self.single_bubble_expand_back_arrow.setObjectName("back_arrow")
        self.single_bubble_expand_back_arrow.move(5, 0)
        self.single_bubble_expand_back_arrow.setTextFormat(Qt.RichText)
        self.single_bubble_expand_back_arrow.setText('&#8592;')
        self.single_bubble_expand_back_arrow.mousePressEvent = self.back_arrow_click

        self.single_bubble_heading = QLabel(self.single_bubble_expand)
        self.single_bubble_heading.setObjectName("heading")
        self.single_bubble_heading.setText("Compress Single Image")
        self.single_bubble_heading.move(55, 20)

        self.select_image_Label = QLabel(self.single_bubble_expand)
        self.select_image_Label.setObjectName("para")
        self.select_image_Label.setText("Choose Image: ")
        self.select_image_Label.move(30, 60)

        self.browse_Button = QPushButton(self.single_bubble_expand)
        self.browse_Button.setObjectName("browse_button")
        self.browse_Button.setText("...")
        self.browse_Button.clicked.connect(self.select_file)
        self.browse_Button.move(240, 85)

        self.image_path = QLineEdit(self.single_bubble_expand)
        self.image_path.setObjectName('path_text')
        self.image_path.move(60, 85)

        self.select_image_Quality = QLabel(self.single_bubble_expand)
        self.select_image_Quality.setObjectName("para")
        self.select_image_Quality.setText("Choose Quality: ")
        self.select_image_Quality.move(30, 130)

        self.quality_path = QLineEdit(self.single_bubble_expand)
        self.quality_path.setObjectName('quality_path_text')
        self.quality_path.move(60, 160)

        self.quality_path_combo = QComboBox(self.single_bubble_expand)
        self.quality_path_combo.addItem("High")
        self.quality_path_combo.addItem("Medium")
        self.quality_path_combo.addItem("Low")
        self.quality_path_combo.move(170, 160)
        self.quality_path_combo.currentIndexChanged.connect(self.combo_with_path_connect_single)
        self.quality_path_combo.setObjectName("quality_combo")
        self.quality_path_combo.resize(96, 20)

        self.compress_image = QPushButton(self.single_bubble_expand)
        self.compress_image.setObjectName("compress_button")
        self.compress_image.setText("Compress")
        self.compress_image.clicked.connect(self.resize_pic)
        self.compress_image.move(120, 260)

        # Directory Bubble Expand
        self.dir_bubble_expand = QFrame(self)
        self.dir_bubble_expand.setObjectName("bubble_expand")
        self.dir_bubble_expand.move(50, 150)
        self.dir_bubble_expand.setVisible(False)

        self.dir_bubble_expand_back_arrow = QLabel(self.dir_bubble_expand)
        self.dir_bubble_expand_back_arrow.setObjectName("back_arrow")
        self.dir_bubble_expand_back_arrow.move(5, 0)
        self.dir_bubble_expand_back_arrow.setTextFormat(Qt.RichText)
        self.dir_bubble_expand_back_arrow.setText('&#8592;')
        self.dir_bubble_expand_back_arrow.mousePressEvent = self.back_arrow_click

        self.dir_bubble_heading = QLabel(self.dir_bubble_expand)
        self.dir_bubble_heading.setObjectName("heading")
        self.dir_bubble_heading.setText("Compress Multiple Images")
        self.dir_bubble_heading.move(55, 20)

        self.select_dir_Label = QLabel(self.dir_bubble_expand)
        self.select_dir_Label.setObjectName("para")
        self.select_dir_Label.setText("Choose Directory: ")
        self.select_dir_Label.move(30, 60)

        self.source_path = QLineEdit(self.dir_bubble_expand)
        self.source_path.setObjectName('path_text')
        self.source_path.move(60, 85)

        self.browse_Button = QPushButton(self.dir_bubble_expand)
        self.browse_Button.setObjectName("browse_button")
        self.browse_Button.setText("...")
        self.browse_Button.clicked.connect(self.select_folder)
        self.browse_Button.move(240, 85)

        self.select_dest_Label = QLabel(self.dir_bubble_expand)
        self.select_dest_Label.setObjectName("para")
        self.select_dest_Label.setText("Choose Destination Directory: ")
        self.select_dest_Label.move(30, 130)

        self.dest_path = QLineEdit(self.dir_bubble_expand)
        self.dest_path.setObjectName('path_text')
        self.dest_path.move(60, 160)

        self.browse_dest_Button = QPushButton(self.dir_bubble_expand)
        self.browse_dest_Button.setObjectName("browse_button")
        self.browse_dest_Button.setText("...")
        self.browse_dest_Button.clicked.connect(self.select_dest)
        self.browse_dest_Button.move(240, 160)

        self.select_quality_dir_Label = QLabel(self.dir_bubble_expand)
        self.select_quality_dir_Label.setObjectName("para")
        self.select_quality_dir_Label.setText("Choose Quality: ")
        self.select_quality_dir_Label.move(30, 205)

        self.quality_path_dir = QLineEdit(self.dir_bubble_expand)
        self.quality_path_dir.setObjectName('quality_path_text')
        self.quality_path_dir.move(60, 235)

        self.quality_path_combo_dir = QComboBox(self.dir_bubble_expand)
        self.quality_path_combo_dir.addItem("High")
        self.quality_path_combo_dir.addItem("Medium")
        self.quality_path_combo_dir.addItem("Low")
        self.quality_path_combo_dir.currentIndexChanged.connect(self.combo_with_path_connect_double)
        self.quality_path_combo_dir.setObjectName("quality_combo")
        self.quality_path_combo_dir.resize(96, 20)
        self.quality_path_combo_dir.move(170, 235)

        self.compress_dir = QPushButton(self.dir_bubble_expand)
        self.compress_dir.setObjectName("compress_button")
        self.compress_dir.setText("Compress")
        self.compress_dir.clicked.connect(self.resize_dir)
        self.compress_dir.move(120, 290)
# ----------------------------- Main Window End ----------------------------- #
        self.show()

    # Functions #
    def back_arrow_click(self, event):
        self.single_bubble.setVisible(True)
        self.dir_bubble.setVisible(True)
        self.single_bubble_expand.setVisible(False)
        self.dir_bubble_expand.setVisible(False)

    def single_bubble_clicked(self, event):
        self.single_bubble.setVisible(False)
        self.dir_bubble.setVisible(False)
        self.single_bubble_expand.setVisible(True)
        self.dir_bubble_expand.setVisible(False)

    def dir_bubble_clicked(self, event):
        self.single_bubble.setVisible(False)
        self.dir_bubble.setVisible(False)
        self.single_bubble_expand.setVisible(False)
        self.dir_bubble_expand.setVisible(True)

    def select_file(self):
        fileName, _ = QFileDialog.getOpenFileName(self,"Select File/Files", "", "All Files (*);;PNG (*.png);;JPEG (*.jpeg);;JPG (*.jpg)")
        if fileName:
            self.image_path.setText(fileName)
            img = Image.open(fileName)
            self.image_width = img.width
            self.compress_width = self.image_width
            self.quality_path.setText(str(self.image_width))

    def select_folder(self):
        folder1 = QFileDialog.getExistingDirectory(self, "Select Source Directory")
        self.source_path.setText(folder1)
        files = os.listdir(folder1)
        first_pic = folder1 + "/" + files[0]
        img = Image.open(first_pic)
        self.image_width = img.width
        self.compress_width = self.image_width
        self.quality_path_dir.setText(str(self.image_width))

    def select_dest(self):
        folder2 = QFileDialog.getExistingDirectory(self, "Select Destination Directory")
        if folder2:
            self.dest_path.setText(folder2)

    def combo_with_path_connect_double(self):
        if self.quality_path_combo_dir.currentText() == "High":
            self.quality_path_dir.setText(str(self.image_width))
            self.compress_width = self.image_width
        if self.quality_path_combo_dir.currentText() == "Medium":
            self.quality_path_dir.setText(str(int(self.image_width/2)))
            self.compress_width = int(self.image_width/2)
        if self.quality_path_combo_dir.currentText() == "Low":
            self.quality_path_dir.setText(str(int(self.image_width/4)))
            self.compress_width = int(self.image_width/4)

    def combo_with_path_connect_single(self):
        if self.quality_path_combo.currentText() == "High":
            self.quality_path.setText(str(self.image_width))
            self.compress_width = self.image_width
        if self.quality_path_combo.currentText() == "Medium":
            self.quality_path.setText(str(int(self.image_width/2)))
            self.compress_width = int(self.image_width/2)
        if self.quality_path_combo.currentText() == "Low":
            self.quality_path.setText(str(int(self.image_width/4)))
            self.compress_width = int(self.image_width/4)

    def resize_pic(self):
        old_pic = self.image_path.text()
        if old_pic == "":
            self.statusBar().showMessage("Please choose an image!")
            return
        directories = self.image_path.text().split('/')
        new_pic_name, okPressed = QInputDialog.getText(self, "Save Image as","Image Name: ", QLineEdit.Normal, "")
        new_pic = ''
        if okPressed and new_pic_name != '':
            if old_pic[-3:] == '.jpg':
                new_pic_name += '.jpg'
            if old_pic[-3:] == '.png':
                new_pic_name += '.png'
            if old_pic[-4:] == '.jpeg':
                new_pic_name += '.jpeg'
            else:
                new_pic_name += '.jpg'
            for directory in directories[:-1]:
                new_pic  = new_pic + directory + '/'
            new_pic += new_pic_name
        self.compression_code(old_pic, new_pic, self.compress_width)
        self.statusBar().showMessage('File is Compressed as ' + new_pic_name)

    def resize_dir(self):
        i = 0
        source_directory = self.source_path.text()
        files = os.listdir(source_directory)
        dest_directory = self.dest_path.text()
        if dest_directory == "" or source_directory == "":
            self.statusBar().showMessage("Please select a directory!")
            return
        for file in files:
            i += 1
            if file[-4:] == ".jpg" or file[-4:] == ".png" or file[-5:] == ".jpeg" or file[-4:] == ".JPG" or file[-4:] == ".PNG" or file[-5:] == ".JPEG":
                old_pic = source_directory + "/" + file
                new_pic = dest_directory + "/" + file
                img = Image.open(old_pic)
                self.image_width = img.width
                self.quality_path_dir.setText(str(self.image_width))
                self.compression_code(old_pic, new_pic, self.image_width)
                total_image = len(files)
                images_done = i
                percentage = int(images_done/total_image*100)
                self.statusBar().showMessage('Files Compressed: ' + str(int(images_done/total_image*100)) + "%")
            else:
                continue
        self.statusBar().showMessage('Files Compressed: 100%')

    def compression_code(self, old_pic, new_pic, mywidth):
        try:
            img = Image.open(old_pic)
            wpercent = (mywidth/float(img.size[0]))
            hsize = int((float(img.size[1])*float(wpercent)))
            img = img.resize((mywidth,hsize), PIL.Image.ANTIALIAS)
            img.save(new_pic)
        except Exception as e:
            self.statusBar().showMessage("Error: " + e)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())

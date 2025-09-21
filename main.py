import sys
import os
import shutil
from PySide6 import QtCore as Qt, QtWidgets
from PySide6.QtWidgets import QFileDialog, QVBoxLayout, QComboBox, QSplitter, QHBoxLayout, QSizePolicy
from PySide6.QtCore import QDir

EXTENSIONS = [".key", ".d2s"]
APPDATA = os.getenv('APPDATA')
MYPATH = os.path.join(APPDATA, 'PD2_Scum\\')
os.makedirs(MYPATH, exist_ok=True)

class MyWidget(QtWidgets.QWidget):    
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("PD2 Save Scumming")
        
        self.setWindowFlags(
            Qt.Qt.WindowStaysOnTopHint |
            #Qt.Qt.FramelessWindowHint |
            Qt.Qt.X11BypassWindowManagerHint
        )
        
        self.resize(400, 300)
        self.setFixedSize(420, 300)
        
        # Main vertical layout
        layout = QVBoxLayout()
        
        self.counter = 0
        self.folderpath = ""
        self.name = ""
        self.filepath = ""
        self.lockBool = False
        
        self.counterText = QtWidgets.QLabel(f"# of Resets: {self.counter}")
        self.fileText = QtWidgets.QLabel(f"Character Name: {self.name}")
        self.leftText = QtWidgets.QLabel("CHARACTER SCUM")
        self.rightText = QtWidgets.QLabel("STASH SCUM")
        
        for lbl in [self.counterText, self.fileText]:
            lbl.setAlignment(Qt.Qt.AlignmentFlag.AlignCenter)
            lbl.setStyleSheet("font-size: 14pt;")
        
        # --- Top Row: Folder Select and Scroll Down ---
        toplayout = QHBoxLayout()
        self.fileButton = QtWidgets.QPushButton("Select Folder")
        self.scrollDown = QComboBox()
        self.scrollDown.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        
        toplayout.addWidget(self.fileButton)
        toplayout.addWidget(self.scrollDown)
        
        layout.addLayout(toplayout)
        
        # --- Middle Row ---
        middlelayout = QHBoxLayout()
        
        # Left Panel
        self.saveButton = QtWidgets.QPushButton("Backup Character Data")
        self.replace = QtWidgets.QPushButton("SCUM\nCharacter Data")
        self.replace.setFixedWidth(200)
        self.replace.setMinimumHeight(80)
        font = self.replace.font()
        font.setPointSize(14)
        self.replace.setFont(font)
        
        leftpanel = QVBoxLayout()
        leftpanel.addWidget(self.replace)
        leftpanel.addWidget(self.saveButton, alignment=Qt.Qt.AlignmentFlag.AlignCenter)
        
        # Right Panel
        self.stashBackup = QtWidgets.QPushButton("Backup Stash Data")
        self.stashRestore = QtWidgets.QPushButton("SCUM\nStash Data")
        self.stashRestore.setFixedWidth(200)
        self.stashRestore.setMinimumHeight(80)
        font = self.stashRestore.font()
        font.setPointSize(14)
        self.stashRestore.setFont(font)
        
        rightpanel = QVBoxLayout()
        rightpanel.addWidget(self.stashRestore)
        rightpanel.addWidget(self.stashBackup, alignment=Qt.Qt.AlignmentFlag.AlignCenter)
        
        self.mapButton = QtWidgets.QPushButton("Backup Map Data")
        self.resetButton = QtWidgets.QPushButton("Reset")
        self.exitButton = QtWidgets.QPushButton("Exit")
        
        middlelayout.addLayout(leftpanel)
        middlelayout.addLayout(rightpanel)
        
        layout.addLayout(middlelayout)
        
        # --- Bottom Row ---
        bottomlayout = QVBoxLayout()
        
        bottomlayout.addStretch()
        
        bottomlayout.addWidget(self.fileText, alignment=Qt.Qt.AlignmentFlag.AlignHCenter)
        bottomlayout.addWidget(self.counterText, alignment=Qt.Qt.AlignmentFlag.AlignHCenter)
        
        layout.addLayout(bottomlayout)
        
        # --- Extra Layer: Additional Buttons ---
        extralayout = QHBoxLayout()
        
        extralayout.addStretch()
        extralayout.addWidget(self.resetButton)
        extralayout.addWidget(self.exitButton, alignment=Qt.Qt.AlignmentFlag.AlignHCenter)
        
        extralayout.addStretch()
        
        self.lockBtn = QtWidgets.QPushButton("LOCK")
        
        self.lockBtn.setStyleSheet("""
                                   QPushButton {
                                       background-color: #4CAF50;
                                   }
                                   """)
        
        extralayout.addWidget(self.lockBtn)
        
        layout.addLayout(extralayout)
        
        # Button Functionality
        self.fileButton.clicked.connect(self.setFilepath)
        self.saveButton.clicked.connect(self.saveCharData)
        self.replace.clicked.connect(self.restoreCharData)
        self.stashBackup.clicked.connect(self.saveStash)
        self.stashRestore.clicked.connect(self.restoreStash)
        self.exitButton.clicked.connect(self.exit)
        self.resetButton.clicked.connect(self.reset)
        self.lockBtn.clicked.connect(self.lock)
        
        self.scrollDown.currentIndexChanged.connect(self.selectionChanged)
        
        self.setLayout(layout)
    
    @Qt.Slot()
    def selectionChanged(self):
        selected_text = self.scrollDown.currentText()
        self.filepath = self.folderpath + "/" + selected_text
        self.name = selected_text
        self.fileText.setText(f"Character Name: {self.name}")
    
    @Qt.Slot()
    def setFilepath(self):
        dialog = QFileDialog(self)
        dialog.setFileMode(QFileDialog.FileMode.ExistingFile)
        folderpath =  QFileDialog.getExistingDirectory(self, "Select Folder")
        if folderpath:
            self.folderpath = folderpath
            self.populate_dropdown(self.folderpath, ".d2s")

    @Qt.Slot()
    def saveCharData(self):
        for ext in EXTENSIONS:
            file = self.filepath + ext
            loc = MYPATH + f"{self.name}/"
            os.makedirs(loc, exist_ok=True)
            shutil.copy(file, loc)
        
    @Qt.Slot()
    def restoreCharData(self):
        for ext in EXTENSIONS:
            file = MYPATH + f"{self.name}/{self.name}" + ext
            loc = self.filepath + ext
            shutil.copy(file, loc)
        self.add()
    
    @Qt.Slot()
    def populate_dropdown(self, folder_path, extension):
        dir_obj = QDir(folder_path)
        file_names = dir_obj.entryList(filters=QDir.Files)

        for file_name in file_names:
            if file_name.endswith(extension):
                file_name, _ = os.path.splitext(file_name)
                self.scrollDown.addItem(file_name)
    
    @Qt.Slot()
    def saveStash(self):
        file = os.path.dirname(self.filepath) + "/pd2_shared.stash"
        loc = MYPATH + f"{self.name}/"
        os.makedirs(loc, exist_ok=True)
        shutil.copy(file, loc)
    
    @Qt.Slot()
    def restoreStash(self):
        file = MYPATH + f"{self.name}/" + "pd2_shared.stash"
        loc = os.path.dirname(self.filepath)
        shutil.copy(file, loc)
    
    @Qt.Slot()
    def add(self):
        self.counter += 1
        self.counterText.setText(f"# of Resets: {self.counter}")
        
    @Qt.Slot()
    def reset(self):
        self.counter = 0
        self.counterText.setText(f"# of Resets: {self.counter}")
    
    @Qt.Slot()
    def exit(self):
        sys.exit()
        
    @Qt.Slot()
    def lock(self):
        if self.lockBool:
            self.lockBool = False
            self.fileButton.setEnabled(True)
            self.saveButton.setEnabled(True)
            self.stashBackup.setEnabled(True)
            self.exitButton.setEnabled(True)
            self.scrollDown.setEnabled(True)
            
            self.lockBtn.setStyleSheet("""
                                   QPushButton {
                                       background-color: #4CAF50;
                                   }
                                   """)
        else:
            self.lockBool = True
            self.fileButton.setEnabled(False)
            self.saveButton.setEnabled(False)
            self.stashBackup.setEnabled(False)
            self.exitButton.setEnabled(False)
            self.scrollDown.setEnabled(False)
            
            self.lockBtn.setStyleSheet("""
                                   QPushButton {
                                       background-color: #FF0000;
                                   }
                                   """)
            
if __name__ == "__main__":    
    app = QtWidgets.QApplication()
    
    widget = MyWidget()
    widget.resize(200, 300)
    widget.show()
    
    sys.exit(app.exec())
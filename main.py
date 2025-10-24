"""
PDF Splitter GUI Application
Main application window and user interface
"""

import sys
import os
from pathlib import Path
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QLabel, QPushButton, QFileDialog, 
                            QRadioButton, QLineEdit, QGroupBox, QMessageBox,
                            QProgressBar, QTextEdit, QFrame, QButtonGroup)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QDragEnterEvent, QDropEvent, QIcon
from pdf_splitter import PDFSplitter


class SplitWorker(QThread):
    """Worker thread for PDF splitting operations"""
    progress = pyqtSignal(int)
    finished = pyqtSignal(list, str)  # output_files, message
    error = pyqtSignal(str)
    
    def __init__(self, splitter, split_type, input_path, output_dir, **kwargs):
        super().__init__()
        self.splitter = splitter
        self.split_type = split_type
        self.input_path = input_path
        self.output_dir = output_dir
        self.kwargs = kwargs
    
    def run(self):
        try:
            if self.split_type == "all_pages":
                output_files = self.splitter.split_all_pages(self.input_path, self.output_dir)
                message = f"Successfully split PDF into {len(output_files)} individual pages"
            
            elif self.split_type == "split_half":
                output_files = self.splitter.split_in_half(self.input_path, self.output_dir)
                message = f"Successfully split PDF into 2 parts"
            
            elif self.split_type == "from_page":
                split_page = self.kwargs.get('split_page', 1)
                before = self.kwargs.get('before', True)
                output_files = self.splitter.split_from_page(self.input_path, self.output_dir, split_page, before)
                message = f"Successfully split PDF from page {split_page}"
            
            elif self.split_type == "custom_ranges":
                ranges = self.kwargs.get('ranges', [])
                output_files = self.splitter.split_custom_ranges(self.input_path, self.output_dir, ranges)
                message = f"Successfully split PDF into {len(output_files)} custom ranges"
            
            else:
                raise ValueError("Invalid split type")
            
            self.finished.emit(output_files, message)
            
        except Exception as e:
            self.error.emit(str(e))


class PDFSplitterApp(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.splitter = PDFSplitter()
        self.current_file = None
        self.output_dir = None
        self.init_ui()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("PDF Splitter")
        self.setGeometry(100, 100, 600, 500)
        self.setMinimumSize(500, 400)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("PDF Splitter")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # File selection section
        file_group = QGroupBox("Select PDF File")
        file_layout = QVBoxLayout(file_group)
        
        # File path display
        self.file_label = QLabel("No file selected")
        self.file_label.setStyleSheet("QLabel { border: 1px solid #ccc; padding: 8px; background-color: #f9f9f9; }")
        self.file_label.setWordWrap(True)
        file_layout.addWidget(self.file_label)
        
        # File selection button
        file_button_layout = QHBoxLayout()
        self.select_file_btn = QPushButton("Browse PDF File")
        self.select_file_btn.clicked.connect(self.select_file)
        file_button_layout.addWidget(self.select_file_btn)
        file_button_layout.addStretch()
        file_layout.addLayout(file_button_layout)
        
        layout.addWidget(file_group)
        
        # PDF info section
        self.info_group = QGroupBox("PDF Information")
        info_layout = QVBoxLayout(self.info_group)
        self.info_label = QLabel("Select a PDF file to see information")
        info_layout.addWidget(self.info_label)
        layout.addWidget(self.info_group)
        self.info_group.setVisible(False)
        
        # Split options section
        options_group = QGroupBox("Split Options")
        options_layout = QVBoxLayout(options_group)
        
        # Radio buttons for split types
        self.split_button_group = QButtonGroup()
        
        self.split_all_radio = QRadioButton("Split all pages (each page becomes separate PDF)")
        self.split_half_radio = QRadioButton("Split in half (two equal parts)")
        self.split_from_radio = QRadioButton("Split from specific page")
        self.split_custom_radio = QRadioButton("Custom page ranges")
        
        self.split_button_group.addButton(self.split_all_radio, 0)
        self.split_button_group.addButton(self.split_half_radio, 1)
        self.split_button_group.addButton(self.split_from_radio, 2)
        self.split_button_group.addButton(self.split_custom_radio, 3)
        
        options_layout.addWidget(self.split_all_radio)
        options_layout.addWidget(self.split_half_radio)
        options_layout.addWidget(self.split_from_radio)
        options_layout.addWidget(self.split_custom_radio)
        
        # Connect radio button changes
        self.split_button_group.buttonClicked.connect(self.on_split_type_changed)
        
        layout.addWidget(options_group)
        
        # Dynamic options section
        self.options_group = QGroupBox("Split Settings")
        self.options_layout = QVBoxLayout(self.options_group)
        layout.addWidget(self.options_group)
        self.options_group.setVisible(False)
        
        # Output directory section
        output_group = QGroupBox("Output Directory")
        output_layout = QVBoxLayout(output_group)
        
        self.output_label = QLabel("Output directory not selected")
        self.output_label.setStyleSheet("QLabel { border: 1px solid #ccc; padding: 8px; background-color: #f9f9f9; }")
        self.output_label.setWordWrap(True)
        output_layout.addWidget(self.output_label)
        
        output_button_layout = QHBoxLayout()
        self.select_output_btn = QPushButton("Select Output Directory")
        self.select_output_btn.clicked.connect(self.select_output_dir)
        output_button_layout.addWidget(self.select_output_btn)
        output_button_layout.addStretch()
        output_layout.addLayout(output_button_layout)
        
        layout.addWidget(output_group)
        
        # Progress section
        self.progress_group = QGroupBox("Progress")
        progress_layout = QVBoxLayout(self.progress_group)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        progress_layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("")
        progress_layout.addWidget(self.status_label)
        
        layout.addWidget(self.progress_group)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        self.split_btn = QPushButton("Split PDF")
        self.split_btn.clicked.connect(self.split_pdf)
        self.split_btn.setEnabled(False)
        self.split_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 10px; font-weight: bold; }")
        
        self.open_output_btn = QPushButton("Open Output Folder")
        self.open_output_btn.clicked.connect(self.open_output_folder)
        self.open_output_btn.setEnabled(False)
        
        button_layout.addWidget(self.split_btn)
        button_layout.addWidget(self.open_output_btn)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        
        # Enable drag and drop
        self.setAcceptDrops(True)
        
        # Set default split type
        self.split_all_radio.setChecked(True)
        self.on_split_type_changed()
    
    def dragEnterEvent(self, event: QDragEnterEvent):
        """Handle drag enter events"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1 and urls[0].toLocalFile().lower().endswith('.pdf'):
                event.acceptProposedAction()
    
    def dropEvent(self, event: QDropEvent):
        """Handle drop events"""
        urls = event.mimeData().urls()
        if urls:
            file_path = urls[0].toLocalFile()
            if file_path.lower().endswith('.pdf'):
                self.load_file(file_path)
    
    def select_file(self):
        """Open file dialog to select PDF"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select PDF File", "", "PDF Files (*.pdf)"
        )
        if file_path:
            self.load_file(file_path)
    
    def load_file(self, file_path):
        """Load PDF file and update UI"""
        if self.splitter.load_pdf(file_path):
            self.current_file = file_path
            self.file_label.setText(f"Selected: {Path(file_path).name}")
            self.file_label.setStyleSheet("QLabel { border: 1px solid #4CAF50; padding: 8px; background-color: #e8f5e8; }")
            
            # Update info
            page_count = self.splitter.get_page_count()
            self.info_label.setText(f"Total pages: {page_count}")
            self.info_group.setVisible(True)
            
            # Set default output directory
            if not self.output_dir:
                self.output_dir = str(Path(file_path).parent)
                self.output_label.setText(f"Output: {self.output_dir}")
                self.output_label.setStyleSheet("QLabel { border: 1px solid #4CAF50; padding: 8px; background-color: #e8f5e8; }")
            
            self.update_split_button_state()
        else:
            QMessageBox.critical(self, "Error", "Failed to load PDF file. Please check if the file is valid.")
    
    def select_output_dir(self):
        """Open directory dialog to select output directory"""
        dir_path = QFileDialog.getExistingDirectory(self, "Select Output Directory")
        if dir_path:
            self.output_dir = dir_path
            self.output_label.setText(f"Output: {dir_path}")
            self.output_label.setStyleSheet("QLabel { border: 1px solid #4CAF50; padding: 8px; background-color: #e8f5e8; }")
            self.update_split_button_state()
    
    def on_split_type_changed(self):
        """Handle split type radio button changes"""
        # Clear previous options
        for i in reversed(range(self.options_layout.count())):
            self.options_layout.itemAt(i).widget().setParent(None)
        
        checked_button = self.split_button_group.checkedButton()
        
        if checked_button == self.split_from_radio:
            # Split from page options
            page_layout = QHBoxLayout()
            page_layout.addWidget(QLabel("Split at page:"))
            
            self.page_input = QLineEdit()
            self.page_input.setPlaceholderText("Enter page number")
            page_layout.addWidget(self.page_input)
            
            self.before_radio = QRadioButton("Before this page")
            self.after_radio = QRadioButton("After this page")
            self.before_radio.setChecked(True)
            
            page_layout.addWidget(self.before_radio)
            page_layout.addWidget(self.after_radio)
            
            self.options_layout.addLayout(page_layout)
            self.options_group.setVisible(True)
            
        elif checked_button == self.split_custom_radio:
            # Custom ranges options
            ranges_layout = QVBoxLayout()
            ranges_layout.addWidget(QLabel("Enter page ranges (e.g., 1-5,6-10,11-end):"))
            
            self.ranges_input = QLineEdit()
            self.ranges_input.setPlaceholderText("1-5,6-10,11-end")
            ranges_layout.addWidget(self.ranges_input)
            
            ranges_layout.addWidget(QLabel("Examples: '1-3,4-6' or '1,3,5-7' or '1-5,6-end'"))
            
            self.options_layout.addLayout(ranges_layout)
            self.options_group.setVisible(True)
        
        else:
            self.options_group.setVisible(False)
    
    def update_split_button_state(self):
        """Update split button enabled state"""
        can_split = (self.current_file is not None and 
                    self.output_dir is not None and 
                    self.split_button_group.checkedButton() is not None)
        self.split_btn.setEnabled(can_split)
    
    def split_pdf(self):
        """Execute PDF splitting"""
        if not self.current_file or not self.output_dir:
            return
        
        checked_button = self.split_button_group.checkedButton()
        
        # Prepare split parameters
        split_type = None
        kwargs = {}
        
        if checked_button == self.split_all_radio:
            split_type = "all_pages"
        elif checked_button == self.split_half_radio:
            split_type = "split_half"
        elif checked_button == self.split_from_radio:
            split_type = "from_page"
            try:
                split_page = int(self.page_input.text())
                kwargs['split_page'] = split_page
                kwargs['before'] = self.before_radio.isChecked()
            except ValueError:
                QMessageBox.warning(self, "Error", "Please enter a valid page number")
                return
        elif checked_button == self.split_custom_radio:
            split_type = "custom_ranges"
            try:
                ranges_text = self.ranges_input.text().strip()
                if not ranges_text:
                    QMessageBox.warning(self, "Error", "Please enter page ranges")
                    return
                ranges = self.splitter.parse_custom_ranges(ranges_text)
                kwargs['ranges'] = ranges
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Invalid page ranges format: {str(e)}")
                return
        
        # Start splitting in worker thread
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.status_label.setText("Splitting PDF...")
        self.split_btn.setEnabled(False)
        
        self.worker = SplitWorker(self.splitter, split_type, self.current_file, self.output_dir, **kwargs)
        self.worker.finished.connect(self.on_split_finished)
        self.worker.error.connect(self.on_split_error)
        self.worker.start()
    
    def on_split_finished(self, output_files, message):
        """Handle successful split completion"""
        self.progress_bar.setVisible(False)
        self.status_label.setText(message)
        self.split_btn.setEnabled(True)
        self.open_output_btn.setEnabled(True)
        
        QMessageBox.information(self, "Success", f"{message}\n\nFiles created: {len(output_files)}")
    
    def on_split_error(self, error_message):
        """Handle split error"""
        self.progress_bar.setVisible(False)
        self.status_label.setText("Error occurred during splitting")
        self.split_btn.setEnabled(True)
        
        QMessageBox.critical(self, "Error", f"Failed to split PDF:\n{error_message}")
    
    def open_output_folder(self):
        """Open output folder in file explorer"""
        if self.output_dir:
            if sys.platform == "win32":
                os.startfile(self.output_dir)
            elif sys.platform == "darwin":
                os.system(f"open '{self.output_dir}'")
            else:
                os.system(f"xdg-open '{self.output_dir}'")


def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    app.setApplicationName("PDF Splitter")
    app.setApplicationVersion("1.0")
    
    window = PDFSplitterApp()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

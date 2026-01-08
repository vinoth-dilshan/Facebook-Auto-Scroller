import sys
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QGroupBox,
    QSpinBox, QFormLayout, QMessageBox, QDialog,
    QProgressBar
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from src.auto_scroller import AutoScroller

class LoginDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Login Required")
        self.setModal(True)
        self.setFixedSize(450, 280)
        
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1e1e;
                border-radius: 12px;
            }
            QLabel {
                color: #ffffff;
            }
            QPushButton {
                background-color: #0078d4;
                color: white;
                font-weight: bold;
                padding: 12px;
                border-radius: 6px;
                border: none;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QProgressBar {
                border: 1px solid #444;
                border-radius: 6px;
                text-align: center;
                color: white;
                height: 20px;
            }
            QProgressBar::chunk {
                background-color: #0078d4;
                border-radius: 6px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        title = QLabel("LOGIN REQUIRED")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setWeight(QFont.Bold)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        
        instructions = QLabel(
            "1. Chrome browser window has opened\n"
            "2. Please login to Facebook\n"
            "3. Wait for login completion\n"
            "4. Auto-scroll will begin automatically\n"
            "\nTime remaining: 5 minutes"
        )
        instructions.setAlignment(Qt.AlignCenter)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 300)
        
        ok_button = QPushButton("CONTINUE")
        ok_button.clicked.connect(self.accept)
        
        layout.addWidget(title)
        layout.addWidget(instructions)
        layout.addWidget(self.progress_bar)
        layout.addWidget(ok_button)
        
        self.setLayout(layout)

    def update_progress(self, seconds):
        self.progress_bar.setValue(seconds)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.scroller = AutoScroller()
        self.login_dialog = None
        self.login_timer = QTimer()
        self.login_seconds = 0
        self.init_ui()
        self.setup_connections()
        
    def init_ui(self):
        self.setWindowTitle("Facebook Auto Scroller")
        self.setGeometry(100, 100, 850, 700)
        
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0f172a;
            }
            QGroupBox {
                color: #94a3b8;
                font-weight: bold;
                border: 1px solid #334155;
                border-radius: 8px;
                margin-top: 15px;
                padding-top: 15px;
                background-color: #1e293b;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 8px 0 8px;
            }
            QPushButton {
                border: none;
                border-radius: 6px;
                font-weight: 600;
                padding: 12px 24px;
                font-size: 13px;
            }
            QSpinBox {
                padding: 8px;
                border: 1px solid #334155;
                border-radius: 6px;
                background-color: #1e293b;
                color: #e2e8f0;
                selection-background-color: #3b82f6;
            }
            QSpinBox::up-button, QSpinBox::down-button {
                background-color: #334155;
                border: 1px solid #475569;
                border-radius: 3px;
                width: 20px;
            }
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {
                background-color: #475569;
            }
            QSpinBox::up-arrow, QSpinBox::down-arrow {
                width: 8px;
                height: 8px;
            }
            QLabel {
                color: #e2e8f0;
            }
            QScrollBar:vertical {
                background: #1e293b;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background: #475569;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #64748b;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(25, 25, 25, 25)

        title_label = QLabel("FACEBOOK AUTO SCROLLER")
        title_font = QFont()
        title_font.setPointSize(20)
        title_font.setWeight(QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #ffffff; margin-bottom: 10px;")
        main_layout.addWidget(title_label)

        status_group = QGroupBox("STATUS")
        status_layout = QVBoxLayout()
        
        self.status_label = QLabel("READY")
        status_font = QFont()
        status_font.setPointSize(18)
        status_font.setWeight(QFont.Bold)
        self.status_label.setFont(status_font)
        self.status_label.setStyleSheet("color: #10b981; padding: 10px;")
        self.status_label.setAlignment(Qt.AlignCenter)
        
        self.scroll_counter = QLabel("SCROLL COUNT: 0")
        self.scroll_counter.setAlignment(Qt.AlignCenter)
        self.scroll_counter.setStyleSheet("color: #94a3b8; font-size: 14px; padding: 5px;")
        
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.scroll_counter)
        status_group.setLayout(status_layout)
        main_layout.addWidget(status_group)

        settings_group = QGroupBox("SETTINGS")
        settings_layout = QFormLayout()
        
        self.delay_spin = QSpinBox()
        self.delay_spin.setRange(1, 10)
        self.delay_spin.setValue(2)
        self.delay_spin.setSuffix(" seconds")
        self.delay_spin.setStyleSheet("padding: 8px;")
        settings_layout.addRow("Scroll delay:", self.delay_spin)
        
        settings_group.setLayout(settings_layout)
        main_layout.addWidget(settings_group)

        button_layout = QHBoxLayout()
        
        self.start_button = QPushButton("START")
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #10b981;
                color: white;
                font-weight: bold;
                padding: 14px 32px;
                border-radius: 6px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
            QPushButton:disabled {
                background-color: #334155;
                color: #94a3b8;
            }
        """)
        
        self.stop_button = QPushButton("STOP")
        self.stop_button.setStyleSheet("""
            QPushButton {
                background-color: #ef4444;
                color: white;
                font-weight: bold;
                padding: 14px 32px;
                border-radius: 6px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #dc2626;
            }
            QPushButton:disabled {
                background-color: #334155;
                color: #94a3b8;
            }
        """)
        self.stop_button.setEnabled(False)
        
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        
        main_layout.addLayout(button_layout)

        activity_group = QGroupBox("ACTIVITY LOG")
        activity_layout = QVBoxLayout()
        
        self.activity_log = QTextEdit()
        self.activity_log.setReadOnly(True)
        self.activity_log.setMaximumHeight(200)
        self.activity_log.setStyleSheet("""
            QTextEdit {
                background-color: #1e293b;
                color: #e2e8f0;
                font-family: 'Consolas', monospace;
                font-size: 11px;
                border: 1px solid #334155;
                border-radius: 6px;
                padding: 10px;
            }
        """)
        activity_layout.addWidget(self.activity_log)
        
        self.clear_button = QPushButton("CLEAR LOG")
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #334155;
                color: #e2e8f0;
                padding: 8px 16px;
                border-radius: 4px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #475569;
            }
        """)
        activity_layout.addWidget(self.clear_button)
        
        activity_group.setLayout(activity_layout)
        main_layout.addWidget(activity_group)

        info_label = QLabel(
            "Note: Chrome browser will open. Please login to Facebook in the browser window."
        )
        info_label.setWordWrap(True)
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("""
            QLabel {
                padding: 12px;
                background-color: #1e293b;
                border: 1px solid #334155;
                border-radius: 6px;
                color: #94a3b8;
                font-size: 12px;
            }
        """)
        main_layout.addWidget(info_label)
        
    def setup_connections(self):
        self.start_button.clicked.connect(self.start_scrolling)
        self.stop_button.clicked.connect(self.stop_scrolling)
        self.clear_button.clicked.connect(self.clear_activity_log)
        
        self.scroller.status_changed.connect(self.update_status)
        self.scroller.scrolled.connect(self.update_scroll_count)
        self.scroller.error_occurred.connect(self.log_error)
        self.scroller.activity_updated.connect(self.log_activity)
        self.scroller.login_required.connect(self.show_login_dialog)
        
        self.delay_spin.valueChanged.connect(self.update_scroll_delay)
        self.login_timer.timeout.connect(self.update_login_timer)
        
    def start_scrolling(self):
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.delay_spin.setEnabled(False)
        self.update_scroll_delay()
        self.scroller.start_scrolling()
        
    def stop_scrolling(self):
        self.scroller.stop_scrolling()
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.delay_spin.setEnabled(True)
        
        if self.login_dialog:
            self.login_dialog.reject()
            self.login_dialog = None
            
    def show_login_dialog(self):
        self.login_dialog = LoginDialog(self)
        self.login_seconds = 0
        self.login_timer.start(1000)
        self.login_dialog.exec_()
        self.login_timer.stop()
        
    def update_login_timer(self):
        self.login_seconds += 1
        if self.login_dialog:
            self.login_dialog.update_progress(self.login_seconds)
            
        if self.login_seconds >= 300:
            self.login_timer.stop()
            if self.login_dialog:
                self.login_dialog.reject()
            self.log_error("Login timeout expired")
            self.stop_scrolling()
        
    def update_status(self, status):
        status_upper = status.upper()
        self.status_label.setText(status_upper)
        
        if "READY" in status_upper:
            color = "#10b981"
        elif "STARTING" in status_upper or "SCROLLING" in status_upper:
            color = "#3b82f6"
        elif "WAITING" in status_upper or "SETUP" in status_upper:
            color = "#f59e0b"
        elif "STOPPING" in status_upper or "STOPPED" in status_upper:
            color = "#ef4444"
        else:
            color = "#94a3b8"
            
        self.status_label.setStyleSheet(f"color: {color}; padding: 10px; font-size: 18px; font-weight: bold;")
        
    def update_scroll_count(self, count):
        self.scroll_counter.setText(f"SCROLL COUNT: {count}")
        
    def log_activity(self, message):
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if "error" in message.lower() or "failed" in message.lower():
            color = "#ef4444"
            prefix = "ERROR"
        elif "login" in message.lower():
            color = "#f59e0b"
            prefix = "LOGIN"
        elif "scrolled" in message.lower():
            color = "#10b981"
            prefix = "SCROLL"
        else:
            color = "#94a3b8"
            prefix = "INFO"
            
        html_message = f'<span style="color: {color}">[{timestamp}] {prefix}: {message}</span><br>'
        
        QTimer.singleShot(0, lambda: self._add_activity_log(html_message))
        
    def _add_activity_log(self, html_message):
        self.activity_log.append(html_message)
        scrollbar = self.activity_log.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
    def log_error(self, error_message):
        self.log_activity(error_message)
        if "timeout" not in error_message.lower():
            QMessageBox.warning(self, "Error", error_message)
        
    def clear_activity_log(self):
        self.activity_log.clear()
        
    def update_scroll_delay(self):
        self.scroller.set_scroll_delay(self.delay_spin.value())
        
    def closeEvent(self, event):
        if self.scroller.is_running:
            reply = QMessageBox.question(
                self, 'Confirm Exit',
                'Auto-scroller is still running. Are you sure you want to exit?',
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                self.scroller.stop_scrolling()
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
"""
Auto-scroller module for Facebook
"""
import threading
import time
import random
from PyQt5.QtCore import QObject, pyqtSignal
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import sys

class AutoScroller(QObject):
    """Facebook auto-scroller with Selenium"""
    
    
    status_changed = pyqtSignal(str)
    scrolled = pyqtSignal(int)
    error_occurred = pyqtSignal(str)
    activity_updated = pyqtSignal(str)
    login_required = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.is_running = False
        self.thread = None
        self.driver = None
        self.scroll_count = 0
        self.scroll_delay = 2 
        self.wait_for_login = True
        
    def start_scrolling(self, url="https://www.facebook.com"):
        """Start the auto-scrolling process"""
        if self.is_running:
            return
            
        self.is_running = True
        self.scroll_count = 0
        self.thread = threading.Thread(target=self._scroll_worker, args=(url,))
        self.thread.daemon = True
        self.thread.start()
        
    def stop_scrolling(self):
        """Stop the auto-scrolling process"""
        self.is_running = False
        self.status_changed.emit("Stopping...")
        
    def _scroll_worker(self, url):
        """Worker thread for scrolling"""
        try:
            self._setup_driver()
            self._open_facebook(url)
            self._wait_for_login()
            self._perform_scrolling()
        except Exception as e:
            self.error_occurred.emit(f"Error: {str(e)}")
        finally:
            self._cleanup()
            
    def _setup_driver(self):
        """Setup Chrome WebDriver"""
        self.status_changed.emit("Setting up browser...")
        self.activity_updated.emit("Initializing Chrome browser")
        
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1200,800")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        
        chrome_paths = [
            "C:/Program Files/Google/Chrome/Application/chrome.exe",
            "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
            "/usr/bin/google-chrome",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ]
        
        for path in chrome_paths:
            if os.path.exists(path):
                chrome_options.binary_location = path
                break
                
        
        try:
            from selenium.webdriver.chrome.service import Service as ChromeService
            from webdriver_manager.chrome import ChromeDriverManager
            
            
            service = ChromeService(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
        except:
           
            driver_path = self._find_chromedriver()
            if driver_path:
                service = Service(driver_path)
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
            else:
                
                self.driver = webdriver.Chrome(options=chrome_options)
            
        self.driver.implicitly_wait(10)
        
    def _find_chromedriver(self):
        """Find ChromeDriver in the system"""
        
        import shutil
        chromedriver = shutil.which("chromedriver")
        if chromedriver:
            return chromedriver
            
       
        common_paths = [
            "chromedriver.exe",
            "chromedriver",
            "./chromedriver",
            "./chromedriver.exe",
            "C:/chromedriver/chromedriver.exe",
            "/usr/local/bin/chromedriver"
        ]
        
        for path in common_paths:
            if os.path.exists(path):
                return path
        return None
        
    def _open_facebook(self, url):
        """Open Facebook and wait for page to load"""
        self.status_changed.emit("Opening Facebook...")
        self.activity_updated.emit(f"Loading {url}")
        
        self.driver.get(url)
        
       
        try:
            WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            self.activity_updated.emit("Facebook page loaded successfully")
            time.sleep(3) 
        except Exception as e:
            self.error_occurred.emit(f"Failed to load Facebook: {str(e)}")
            raise
            
    def _wait_for_login(self):
        """Wait for user to log in manually"""
        self.status_changed.emit("Waiting for login...")
        self.activity_updated.emit("Please log in to Facebook in the browser window")
        self.login_required.emit()
        
        
        max_wait_time = 300  # 5 minutes
        check_interval = 5  # seconds
        waited_time = 0
        
        while self.is_running and waited_time < max_wait_time:
            try:
               
                feed_indicators = [
                    (By.CSS_SELECTOR, '[aria-label="Create a post"]'),
                    (By.CSS_SELECTOR, '[aria-label="Write something..."]'),
                    (By.CSS_SELECTOR, '[data-pagelet="LeftRail"]'),
                    (By.CSS_SELECTOR, '[role="feed"]')
                ]
                
                for selector in feed_indicators:
                    elements = self.driver.find_elements(*selector)
                    if elements:
                        self.activity_updated.emit("Login detected! Starting auto-scroll...")
                        time.sleep(2)  
                        return
                
               
                if "What's on your mind" in self.driver.page_source:
                    self.activity_updated.emit("Login detected! Starting auto-scroll...")
                    time.sleep(2)
                    return
                    
                
                login_page_indicators = [
                    (By.ID, "email"),
                    (By.ID, "pass"),
                    (By.NAME, "login")
                ]
                
                if any(self.driver.find_elements(*indicator) for indicator in login_page_indicators):
                    self.activity_updated.emit(f"Please log in... ({waited_time}s/{max_wait_time}s)")
                else:
                    self.activity_updated.emit("Checking login status...")
                    
            except Exception:
                pass
                
            time.sleep(check_interval)
            waited_time += check_interval
            
        if waited_time >= max_wait_time:
            self.error_occurred.emit("Login timeout. Please log in and try again.")
            self.stop_scrolling()
            
    def _perform_scrolling(self):
        """Main scrolling loop"""
        self.status_changed.emit("Scrolling started...")
        self.activity_updated.emit("Auto-scrolling active")
        
        scroll_attempts = 0
        max_attempts_without_scroll = 10
        
        while self.is_running:
            try:
                
                current_position = self.driver.execute_script("return window.pageYOffset")
                
                
                self.driver.execute_script("window.scrollBy(0, window.innerHeight * 0.8);")
                
                
                new_position = self.driver.execute_script("return window.pageYOffset")
                
                if new_position > current_position:
                    self.scroll_count += 1
                    self.scrolled.emit(self.scroll_count)
                    scroll_attempts = 0
                    
                    
                    self.activity_updated.emit(f"Scrolled {self.scroll_count} times")
                else:
                    scroll_attempts += 1
                    self.activity_updated.emit(f"Could not scroll (attempt {scroll_attempts})")
                    
                    
                    if scroll_attempts >= max_attempts_without_scroll:
                        self.activity_updated.emit("Trying alternative scroll method...")
                        self.driver.execute_script("""
                            document.body.scrollTop += window.innerHeight;
                            document.documentElement.scrollTop += window.innerHeight;
                        """)
                
                
                delay = self.scroll_delay + random.uniform(-0.5, 0.5)
                for _ in range(int(delay * 10)):
                    if not self.is_running:
                        break
                    time.sleep(0.1)
                
                
                scroll_height = self.driver.execute_script("return document.body.scrollHeight")
                scroll_top = self.driver.execute_script("return window.pageYOffset")
                window_height = self.driver.execute_script("return window.innerHeight")
                
                if scroll_top + window_height >= scroll_height - 100:
                    self.activity_updated.emit("Near end of page, scrolling back to top")
                    self.driver.execute_script("window.scrollTo(0, 0);")
                    for _ in range(20): 
                        if not self.is_running:
                            break
                        time.sleep(0.1)
                    
            except Exception as e:
                self.error_occurred.emit(f"Scrolling error: {str(e)}")
                break
                
    def _cleanup(self):
        """Clean up resources"""
        self.is_running = False
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            self.driver = None
            
        self.status_changed.emit("Stopped")
        self.activity_updated.emit("Auto-scroller stopped")
        
    def set_scroll_delay(self, delay):
        """Set delay between scrolls"""
        self.scroll_delay = delay
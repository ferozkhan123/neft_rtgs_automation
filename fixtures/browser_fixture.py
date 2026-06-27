from playwright.sync_api import sync_playwright
from utils.config_reader import ConfigReader
from utils.logger import Logger

class BrowserFixture:
    def __init__(self):
        self.logger = Logger.get_logger()
        self.config = ConfigReader.get_config()
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self._setup()
    
    def _setup(self):
        """Setup browser"""
        browser_type = self.config.get('DEFAULT', 'browser', fallback='chromium')
        headless = self.config.getboolean('DEFAULT', 'headless', fallback=False)
        timeout = self.config.getint('DEFAULT', 'timeout', fallback=30000)
        
        self.logger.info(f"Starting browser: {browser_type}")
        self.playwright = sync_playwright().start()
        
        if browser_type == 'chromium':
            self.browser = self.playwright.chromium.launch(
                headless=headless,
                args=['--start-maximized']
            )
        elif browser_type == 'firefox':
            self.browser = self.playwright.firefox.launch(headless=headless)
        elif browser_type == 'webkit':
            self.browser = self.playwright.webkit.launch(headless=headless)
        
        self.context = self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            ignore_https_errors=True
        )
        self.page = self.context.new_page()
        self.page.set_default_timeout(timeout)
        
    def get_page(self):
        return self.page
    
    def get_context(self):
        return self.context
    
    def close(self):
        """Close browser"""
        self.logger.info("Closing browser")
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
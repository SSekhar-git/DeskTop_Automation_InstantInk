from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import *
from utils import log_step
import time, re

#Uses Selenium to open Mailsac website,
#fetch_otp_from_mailsac() → Enters mailbox, clicks "Check Mail", 
# waits for email, extracts OTP via regex

def _driver():
    opts = webdriver.ChromeOptions()
    if CHROME_HEADLESS:
        opts.add_argument('--headless=new')
    for a in CHROME_BINARY_ARGS:
        opts.add_argument(a)
    return webdriver.Chrome(options=opts)

def fetch_otp_from_mailsac(local_part, max_wait=OTP_MAX_WAIT, poll=POLL_INTERVAL):
    otp = None
    driver = None
    try:
        driver = _driver()
        wait = WebDriverWait(driver, 10)
        driver.get(MAILSAC_URL)
        log_step("Opened Mailsac.")

        field = wait.until(EC.presence_of_element_located((By.XPATH, MAILBOX_PLACEHOLDER_XPATH)))
        field.send_keys(local_part)

        wait.until(EC.element_to_be_clickable((By.XPATH, CHECK_MAIL_BTN_XPATH))).click()
        log_step("Opened inbox.")

        start = time.time()
        while time.time() - start < max_wait:
            try:
                row = WebDriverWait(driver, poll).until(
                    EC.presence_of_element_located((By.XPATH, INBOX_ROW_XPATH)))
                row.click()
                time.sleep(1)  # Wait for email body to load
                break
            except:
                try: driver.find_element(By.XPATH, CHECK_MAIL_BTN_XPATH).click()
                except: pass

        body = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, EMAIL_BODY_CSS))).text
        m = re.search(OTP_REGEX, body)
        if m:
            otp = m.group(1)
            log_step(f"OTP: {otp}")
            return otp, driver  # Keep driver open for OTP verification
        return None, driver
    except Exception as e:
        log_step(f"OTP fetch error: {str(e)[:100]}", "FAIL")
        if driver: driver.quit()
        return None, None

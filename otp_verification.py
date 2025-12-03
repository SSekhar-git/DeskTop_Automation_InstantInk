from pywinauto import Desktop
import time, pyperclip
from config import *
from utils import log_step

def complete_web_verification_in_app(otp, timeout=DEFAULT_TIMEOUT):
    try:
        desktop = Desktop(backend="uia")
        win = desktop.window(title_re=HP_ACCOUNT_WINDOW_RE)
        win.wait('exists visible enabled ready', timeout=timeout)
        win.set_focus()

        box = win.child_window(**OTP_INPUT)
        box.click_input()
        pyperclip.copy(otp)
        box.type_keys("^v")

        log_step("OTP pasted.")

        win.child_window(**OTP_SUBMIT_BUTTON).click_input()
        log_step("Clicked verify.")
        time.sleep(2)
    except Exception as e:
        log_step(f"OTP submit error: {e}", "FAIL")

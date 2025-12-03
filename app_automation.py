from pywinauto import Desktop, keyboard
from config import *
from utils import log_step
import time

#launch_hp_smart() → Opens HP Smart, navigates to Create Account
#fill_account_form() → Types email, name, password into form fields
#Uses pywinauto to interact with HP Smart app,
def launch_hp_smart(timeout=DEFAULT_TIMEOUT):
    try:
        keyboard.send_keys(APP_LAUNCH_COMMAND)
        log_step("Sent keys to launch HP Smart app.")

        desktop = Desktop(backend="uia")
        win = desktop.window(title_re=HP_SMART_WINDOW_RE)
        win.wait('exists visible enabled ready', timeout=timeout)
        win.set_focus()

        log_step("Focused HP Smart main window.")
        win.child_window(**MANAGE_ACCOUNT_BTN).click_input()
        log_step("Clicked Manage HP Account.")

        win.child_window(**CREATE_ACCOUNT_BTN).click_input()
        log_step("Clicked Create Account.")
        return desktop
    except Exception as e:
        log_step(f"Launch error: {e}", "FAIL")
        return None

def fill_account_form(desktop, email, first, last, password=DEFAULT_PASSWORD):
    try:
        win = desktop.window(title_re=HP_ACCOUNT_WINDOW_RE)
        win.wait('exists visible enabled ready', timeout=DEFAULT_TIMEOUT)
        win.set_focus()

        win.child_window(**FIRSTNAME_FIELD).type_keys(first)
        win.child_window(**LASTNAME_FIELD).type_keys(last)
        win.child_window(**EMAIL_FIELD).type_keys(email)
        win.child_window(**PASSWORD_FIELD).type_keys(password)

        win.child_window(**SIGNUP_BUTTON).click_input()
        log_step("Filled signup form.")
        time.sleep(3)
    except Exception as e:
        log_step(f"Form fill error: {e}", "FAIL")

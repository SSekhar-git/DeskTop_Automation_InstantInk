from app_automation import launch_hp_smart, fill_account_form
from otp_reader import fetch_otp_from_mailsac
from otp_verification import complete_web_verification_in_app
from utils import generate_random_mailbox, generate_random_name, log_step
from report import generate_report
from selenium.webdriver.common.alert import Alert

#Generates random mailbox and name,Launches HP Smart desktop app,
# Fetches OTP from email,verify OTP,Generate HTML report

def main():
    driver = None
    try:
        mailbox_full = generate_random_mailbox()
        mailbox_local = mailbox_full.split("@")[0]
        log_step(f"Generated mailbox: {mailbox_full}")

        first, last = generate_random_name()
        log_step(f"Generated name: {first} {last}")

        desktop = launch_hp_smart()
        if desktop:
            fill_account_form(desktop, mailbox_full, first, last)

        otp, driver = fetch_otp_from_mailsac(mailbox_local)
        if otp:
            complete_web_verification_in_app(otp)

        if driver:
            try:
                alert = Alert(driver)
                log_step(f"Alert present with text: {alert.text}")
                alert.accept()
                log_step("Accepted browser alert.")
            except:
                pass

    finally:
        if driver:
            try: driver.quit()
            except: pass
        generate_report()

if __name__ == "__main__":
    main()

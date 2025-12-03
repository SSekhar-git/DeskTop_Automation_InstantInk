APP_LAUNCH_COMMAND = "{VK_LWIN}HP Smart{ENTER}"
HP_SMART_WINDOW_RE = r".*HP Smart.*"
HP_ACCOUNT_WINDOW_RE = r".*HP account.*"

MANAGE_ACCOUNT_BTN = dict(title="Manage HP Account", auto_id="HpcSignedOutIcon", control_type="Button")
CREATE_ACCOUNT_BTN = dict(auto_id="HpcSignOutFlyout_CreateBtn", control_type="Button")
FIRSTNAME_FIELD = dict(auto_id="firstName", control_type="Edit")
LASTNAME_FIELD = dict(auto_id="lastName", control_type="Edit")
EMAIL_FIELD = dict(auto_id="email", control_type="Edit")
PASSWORD_FIELD = dict(auto_id="password", control_type="Edit")
SIGNUP_BUTTON = dict(auto_id="sign-up-submit", control_type="Button")

OTP_INPUT = dict(auto_id="code", control_type="Edit")
OTP_SUBMIT_BUTTON = dict(auto_id="submit-code", control_type="Button")

MAILSAC_URL = "https://mailsac.com"
MAILBOX_PLACEHOLDER_XPATH = "//input[@placeholder='mailbox']"
CHECK_MAIL_BTN_XPATH = "//button[normalize-space()='Check the mail!']"
INBOX_ROW_XPATH = "//table[contains(@class,'inbox-table')]/tbody/tr[contains(@class,'clickable')][1]"
EMAIL_BODY_CSS = "#emailBody"
OTP_REGEX = r"\b(\d{4,8})\b"

DEFAULT_TIMEOUT = 60
SHORT_TIMEOUT = 10
POLL_INTERVAL = 3
OTP_MAX_WAIT = 60

FIRSTNAME_LEN = 12
LASTNAME_LEN = 12
MAIL_DOMAIN = "mailsac.com"
DEFAULT_PASSWORD = "SecurePassword123"

CHROME_HEADLESS = False
CHROME_BINARY_ARGS = []

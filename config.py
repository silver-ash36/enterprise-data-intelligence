# ==========================================
# Enterprise Data Intelligence PRO - CONFIG
# ==========================================
# این فایل محل تنظیمات مرکزی پروژه است
# All project global settings are defined here

# Output folder path
OUTPUT_FOLDER = "./output"

# Smart Finder Settings
FILE_IDENTIFIERS = ["Order_id", "Laptop"]
MAX_FILE_SIZE_MB = 50
ENABLE_SYSTEM_SCAN = False
CACHE_ENABLED = True
MAX_WORKERS = 6

# Validation Rules
AGE_MIN = 18
AGE_MAX = 65

# Email validation regex
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'

# Scoring Weights (Total must equal 1)
WEIGHT_REMOVAL = 0.4
WEIGHT_EMAIL = 0.3
WEIGHT_AGE = 0.3
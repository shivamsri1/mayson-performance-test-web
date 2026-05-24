# import logging
# import os
# from datetime import datetime

# # Create date-wise logs directory
# date_str = datetime.now().strftime("%Y-%m-%d")
# logs_base_dir = os.path.join("reports", date_str, "logs")
# os.makedirs(logs_base_dir, exist_ok=True)

# # Configure logging to date-wise location
# log_file = os.path.join(logs_base_dir, "test_execution.log")
# logging.basicConfig(
#     filename=log_file,
#     level=logging.INFO,
#     format='%(asctime)s - %(levelname)s - %(message)s'
# )

# logger = logging.getLogger(__name__)

# # Also output to console
# console_handler = logging.StreamHandler()
# console_handler.setLevel(logging.INFO)
# formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
# console_handler.setFormatter(formatter)
# logger.addHandler(console_handler)


import logging
import os
from datetime import datetime

# Create date-wise logs directory
date_str = datetime.now().strftime("%Y-%m-%d")
logs_base_dir = os.path.join("reports", date_str, "logs")

os.makedirs(logs_base_dir, exist_ok=True)

# Log file path
log_file = os.path.join(logs_base_dir, "test_execution.log")

# Create logger
logger = logging.getLogger("performance_logger")
logger.setLevel(logging.INFO)

# Prevent duplicate logs
logger.propagate = False

# Formatter
formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

# File Handler
file_handler = logging.FileHandler(log_file)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# Console Handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

# Add handlers only once
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
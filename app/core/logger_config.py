import logging
import sys
import random


# Mã ANSI không gạch dưới

COLOR_LIST = [
    "\x1b[32m",   # xanh lá
    "\x1b[92m",   # xanh lá nhạt
    "\x1b[2;32m", # xanh lá mờ

    "\x1b[33m",   # vàng
    "\x1b[93m",   # vàng sáng
    "\x1b[2;33m", # vàng mờ

    "\x1b[34m",   # xanh dương
    "\x1b[94m",   # xanh dương nhạt
    "\x1b[2;34m", # xanh dương mờ

    "\x1b[35m",   # tím
    "\x1b[95m",   # tím nhạt
    "\x1b[2;35m", # tím mờ

    "\x1b[36m",   # cyan
    "\x1b[96m",   # cyan nhạt
    "\x1b[2;36m", # cyan mờ
    #
    # "\x1b[90m",   # xám đậm
    # "\x1b[37m",   # trắng xám
    # "\x1b[97m",   # trắng sáng
]

RED = "\x1b[31m"
BOLD_RED = "\x1b[1;31m"
RESET = "\x1b[0m"


class CustomFormatter(logging.Formatter):
    def __init__(self, base_color):
        super().__init__()
        self.base_color = base_color
        self.base_format = "[%(asctime)s] - [%(levelname)s] in [%(name)s]: %(message)s"
        self.date_format = "%Y-%m-%d %H:%M:%S"

    def format(self, record):
        if record.levelno >= logging.ERROR:
            color = BOLD_RED
        else:
            color = self.base_color
        fmt = color + self.base_format + RESET
        formatter = logging.Formatter(fmt, self.date_format)
        return formatter.format(record)


def get_logger(name: str = "default") -> logging.Logger:
    logger = logging.getLogger(name)
    log_level = logging.INFO
    logger.setLevel(log_level)

    if not logger.handlers:
        # Random màu, nhưng bỏ đỏ để dành riêng cho ERROR
        base_color = random.choice(COLOR_LIST)
        formatter = CustomFormatter(base_color)

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.propagate = False

    return logger

logger = get_logger("default")
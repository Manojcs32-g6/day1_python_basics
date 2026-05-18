import logging

logging.basicConfig(level=logging.INFO)

logging.info("Program started")

a = 10
b = 5

result = a + b

logging.info(f"Addition Result = {result}")

logging.warning("This is warning message")

logging.error("This is error message example")
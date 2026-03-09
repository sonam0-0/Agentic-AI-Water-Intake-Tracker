import logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_message(meassage):
    logging.info(meassage)

def log_error(error):
    logging.error(error)
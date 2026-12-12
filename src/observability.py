import logging

logger = logging.getLogger("VerifyMyStats")
logger.setLevel(logging.INFO)

handler = logging.FileHandler("evaluation/system.log")

handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
)

logger.addHandler(handler)
logger.propagate = False
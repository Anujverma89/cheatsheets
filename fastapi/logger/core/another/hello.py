import logging 

logger = logging.getLogger("core.config.hello") # child of core.config

def one():
    logger.warning("Fatal")
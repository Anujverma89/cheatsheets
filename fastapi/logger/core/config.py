import logging

logger = logging.getLogger("core.config")
# logger.setLevel(logging.INFO)
# logger.parent()
# logger.addFilter()
# logger.disabled = True
# logger.addHandler()

def config():
    logger.info("This is from core.config file")
    logger.warning("Fatal")
    
    


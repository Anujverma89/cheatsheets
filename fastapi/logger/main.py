import logging
from core.config import config
import core.another.hello as he
import json


class JsonFormatter(logging.Formatter):

    def format(self, record):
        log_record = {
            "time": self.formatTime(record, self.datefmt),
            "message": record.getMessage(),
            "logger":record.name,
            "file_name":record.filename,
            "line_number":record.lineno,
        }
        return json.dumps(log_record)


handler = logging.FileHandler("log.log")
handler = logging.StreamHandler() # output to standard stream
handler.setFormatter(JsonFormatter())


logging.basicConfig(
    handlers=[handler], level=logging.DEBUG, force=True
)  # global and root level setting

logger = logging.getLogger(__name__)
# logger.setLevel(logging.DEBUG) # file level setting

logger.debug("this is debug")
config()
he.one()

try:
    10/0
except Exception as e:
    print(e)
    logger.exception(e)
    


# logging : 
    # Logger : the one which logs the event
    # Log record : The instance of a log
    # Handler : Where to send the event
    # Formatter : How the log record should look like
    
    # event 
    # log goes to formatter
    # then goes to stream
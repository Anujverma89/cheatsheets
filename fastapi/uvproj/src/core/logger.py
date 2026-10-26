import logging
import json


class Formatter(logging.Formatter):
    def format(self, record):
        return json.dumps(
            {
                "timestamp": self.formatTime(record,self.datefmt),
                "message": record.getMessage(),
                "logger":record.name,
                "file_name": record.filename,
                "execution_time":getattr(record,"exec_time",None),
                "request_url":getattr(record,"url",None)
            }
        )


# hanlder = logging.FileHandler("app.log")
handler = logging.FileHandler("app.log")
handler.setFormatter(Formatter())

logging.basicConfig(handlers=[handler], level=logging.DEBUG)

logger = logging.getLogger("jivem")

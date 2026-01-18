"""
Logging System Module
"""

import datetime

class Logger:
    def __init__(self, name):
        self.name = name
    
    def log(self, level, message):
        """Log a message with timestamp"""
        timestamp = datetime.datetime.now()
        return f"[{timestamp}] {level}: {message}"
    
    def info(self, message):
        return self.log("INFO", message)
    
    def error(self, message):
        return self.log("ERROR", message)

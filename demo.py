from us_visa.logger import logging
from us_visa.exception import USvisaException
import sys
#logging.info("Welcome to the US Visa Prediction Project")
try: 
    a=2/0
except Exception as e:
    logging.info("Divide by zero error")
    raise USvisaException(e,sys)    
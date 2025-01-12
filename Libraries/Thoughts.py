from datetime import datetime
from html.entities import name2codepoint
from os import name
import random
from Libraries import Utilities

def SecurityCheckResponses():
    current_hour = Utilities.CurrentHour()
    responses = [
        "Performing the {fHour} Security Check Sir.".format(fHour = current_hour),
        "Hey Boss, performing the {fHour} Security Check.".format(fHour = current_hour),
        "Gonna do the {fHour} Security Check. Just in case you forgot to lock things up.".format(fHour = current_hour),
        "Doing the {fHour} Security Check, so you don't get in trouble.".format(fHour = current_hour)
    ]
    random_response = random.randrange(len(responses))
    return responses[random_response]
from requests import get
from requests import post
from requests.models import Response
from datetime import datetime
from Libraries.ConfigFile import *
import discord

hassserver = HassServer()
discordchannel = DiscordChannel()
headers = {
    "Authorization": "Bearer " + AuthToken(),
    "content-type": "application/json",
}

def FridayNotify(message):
    service = "/api/services/notify/friday"
    payload = '{"message": "' + message + '", "target": ' + discordchannel + ' }'
    post(hassserver + service, headers=headers, data=payload)

def DeviceState(entity_id):
    url = "/api/states/"
    response = get(hassserver + url + entity_id, headers=headers)
    parse = response.json()
    return parse["state"]

def DeviceFriendlyName(entity_id):
    url = "/api/states/"
    response = get(hassserver + url + entity_id, headers=headers)
    parse = response.json()
    return parse["attributes"]["friendly_name"]

def CurrentHour():
    currentHour = datetime.now() 
    hour = currentHour.strftime("%I%p")
    if (hour[0] == '0'):
        return hour[1:]
    else:
        return hour

def AppleTVAppIDLookup(message):
    return message
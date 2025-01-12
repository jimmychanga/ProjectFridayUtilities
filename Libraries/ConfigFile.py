import json
import sys

def ConfigFile():
    #if (sys.platform == 'win32'):
    #    return "SupportFiles/ProjectFridayUtilities.json"
    #elif (sys.platform == 'linux'):
    return "SupportFiles/ProjectFridayUtilities.json"

def HassServer():
    with open(ConfigFile(), "r") as jsonfile:
        data = json.load(jsonfile)
    return data["Hass_Server"]

def AuthToken():
    with open(ConfigFile(), "r") as jsonfile:
        data = json.load(jsonfile)
    return data["Friday_Authorization"]

def DiscordChannel():
    with open(ConfigFile(), "r") as jsonfile:
        data = json.load(jsonfile)
    return data["Discord_Channel"]

def DiscordServer():
    with open(ConfigFile(), "r") as jsonfile:
        data = json.load(jsonfile)
    return data["Discord_Server"]

def DiscordToken():
    with open(ConfigFile(), "r") as jsonfile:
        data = json.load(jsonfile)
    return data["Discord_Token"]
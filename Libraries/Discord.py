import requests
import json
from Libraries import ConfigFile

channelID = ConfigFile.DiscordChannel()
botToken = ConfigFile.DiscordToken()
fridayBaseUrl = "https://projectfriday.bodiddely.com:48234"
baseURL = "https://discordapp.com/api/channels/{}/messages".format(channelID)

headers = { 
    "Authorization":"Bot {}".format(botToken),        
    "User-Agent":"ProjectFriday http://projectfriday.bodiddely.com, v2.0)",
    "Content-Type":"application/json"
    }

def PrepMessage(message, title, color, image):
    obj = {
        "embeds":[{
            "title": title,
            "description":message,
            "color": color,
            "thumbnail":{
                "url": fridayBaseUrl + image
            },         
            "footer":{
                "text":"Friday Notification v2.1",
                "icon_url":"https://i0.wp.com/bodiddely.com/wp-content/uploads/2023/08/favicon-32x32-1.png"
            }
        }]
    }
    print(obj)     
    return obj

def SendMessage(message):
    requests.post(baseURL, headers = headers, data = message)
    
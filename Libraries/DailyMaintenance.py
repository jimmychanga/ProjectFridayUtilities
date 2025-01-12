import Libraries.Utilities
import Libraries.Discord
import json
from requests import get
from requests import post
from requests.models import Response

hass_server = "https://projectfriday.bodiddely.com:48234"
discord_channel = "726767553938063380"
cleanup_report = ""
    
headers = {
    "Authorization": "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI3NGE2ODlmZTlkNWM0NmY2OGMyZDY1NDMxMDU0NGU5MSIsImlhdCI6MTYzOTQyNDYzOSwiZXhwIjoxOTU0Nzg0NjM5fQ.ONYM1IY2hU4cJ6xTVvT5bnoawDjjzgAu0OczlKNPDuo",
    "content-type": "application/json",
}

"""Functions"""
""" Turn of the Deck Lights (Ceiling Fan) """
def TurnOffDeckLights():
    global cleanup_report
    service = "/api/services/light/turn_off"
    device = '{"entity_id": "light.deck_lights"}'
    if DeviceState("light.deck_lights") == "on":
        post(hass_server + service, headers=headers, data=device)
        cleanup_report = cleanup_report + "**Deck Lights:** On -> Off\n"
    else:
        cleanup_report = cleanup_report + "**Deck Lights:** Off\n"
        
""" Updates a couple variables to reenable automatic lights. """
def ResetOfficeScene():
    global cleanup_report
    service_inputbool = "/api/services/input_boolean/turn_off"
    device_inputbool = '{"entity_id": "input_boolean.disable_office_motion"}'
    service_inputselect = "/api/services/input_select/select_option"
    device_inputselect = '{"entity_id": "input_select.office_current_scene", "option": "Auto"}'
    current_state = DeviceState("input_select.office_current_scene")
    if current_state != "Auto":
        """Turns off the Disable Motion bool"""
        post(hass_server + service_inputbool, headers=headers, data=device_inputbool)
        """Set the input select back to Auto """
        post(hass_server + service_inputselect, headers=headers, data=device_inputselect)
        cleanup_report = cleanup_report + "**Office Scene:** " + current_state + " -> Auto\n"
    else:
        cleanup_report = cleanup_report + "**Office Scene:** " + current_state + "\n"
        
""" Updates a couple of variables  to reenable adaptive light automation """
def ResetLivingRoomScene():
    global cleanup_report
    service_inputbool = "/api/services/input_boolean/turn_off"
    device_inputbool = '{"entity_id": "input_boolean.disable_living_room_lights_automation"}'
    service_inputselect = "/api/services/input_select/select_option"
    device_inputselect = '{"entity_id": "input_select.livingroom_current_scene", "option": "Auto"}'
    current_state = DeviceState("input_select.livingroom_current_scene")
    lights_service = "/api/services/light/turn_off"
    device = '{"entity_id": "light.deck_lights"}'
    if current_state != "Auto":
        """Turns off the Light Automation Motion bool"""
        post(hass_server + service_inputbool, headers=headers, data=device_inputbool)
        """Set the input select back to Auto """
        post(hass_server + service_inputselect, headers=headers, data=device_inputselect)
        cleanup_report = cleanup_report + "**Living Room Scene:** " + current_state + " -> Auto\n"
    else:
        cleanup_report = cleanup_report + "**Living Room Scene:** " + current_state + "\n"

""" Update a couple of variables to reset basement scene """
def ResetBasementScene():
    global cleanup_report
    service_inputbool = "/api/services/input_boolean/turn_off"
    device_inputbool = '{"entity_id": "input_boolean.disable_basement_motion"}'
    service_inputselect = "/api/services/input_select/select_option"
    device_inputselect = '{"entity_id": "input_select.basement_current_scene", "option": "Auto"}'
    current_state = DeviceState("input_select.basement_current_scene")
    if current_state != "Auto":
        """Turns off the Light Automation Motion bool"""
        post(hass_server + service_inputbool, headers=headers, data=device_inputbool)
        """Set the input select back to Auto """
        post(hass_server + service_inputselect, headers=headers, data=device_inputselect)
        cleanup_report = cleanup_report + "**Basement Scene:** " + current_state + " -> Auto\n"
    else:
        cleanup_report = cleanup_report + "**Basement Scene:** " + current_state + "\n"

def FridayNotify(message):
    global cleanup_report
    obj = {
        "embeds":[{
            "title" : "Daily Maintenance Report:",
            "description":message,
            "color": 65280,
            "footer":{
                "text":"Friday Notification v2.0",
                "icon_url":"https://i0.wp.com/bodiddely.com/wp-content/uploads/2023/08/favicon-32x32-1.png"
            }
        }]
    }
    print(obj)
    Libraries.Discord.SendMessage(json.dumps(obj))
    cleanup_report = ""

def DeviceState(entity_id):
    url = "/api/states/"
    response = get(hass_server + url + entity_id, headers=headers)
    parse = response.json()
    return parse["state"]

def DailyCleanup():
    TurnOffDeckLights()
    ResetOfficeScene()
    ResetLivingRoomScene()
    ResetBasementScene()
    FridayNotify(cleanup_report)

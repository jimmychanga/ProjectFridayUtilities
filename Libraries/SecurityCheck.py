import glob
from Libraries import Thoughts
from Libraries import Discord
from Libraries import Utilities
import time
import json
from datetime import datetime
from requests import get
from requests import post
from requests.models import Response

current_hour = ""
security_report_title = ""
security_report = ""

locks = [
    "lock.interior_garage_door_lock",
    "lock.basement_door_lock",
    "lock.deck_door_lock",
    "lock.front_door_lock"
    ]

alarm_panels = [
    "alarm_control_panel.covington_alarm_panel"
]
ford_locks = [
    "lock.fordexplorer_doorlock"
    ]

tesla_locks = [
    "lock.kitt_doors"
]

primary_vehicle = "device_tracker.fordexplorer_tracker"
secondary_vehicle = "device_tracker.kitt_location_tracker" 

def FridayNotify(title, message):
    obj = {
        "embeds":[{
            "title":title,
            "description":message,
            "color": 65280,
            "footer":{
                "text":"Friday Notification v2.0",
                "icon_url":"https://i0.wp.com/bodiddely.com/wp-content/uploads/2023/08/favicon-32x32-1.png"
            }
        }]
    }
    Discord.SendMessage(json.dumps(obj))

def LockDoor(entity_id):
    global security_report
    lock_name = Utilities.DeviceFriendlyName(entity_id)
    current_state = Utilities.DeviceState(entity_id)
    lock_service =  "/api/services/lock/lock"
    lock_entity_id = '{"entity_id": "' + entity_id + '"}'
    if current_state != "locked":
        """Call lock service to lock the specified lock"""
        post(Utilities.hassserver + lock_service, headers=Utilities.headers, data=lock_entity_id)
        security_report = security_report + "**" + lock_name + "**: " + current_state.capitalize() + " -> Locking -> "
        time.sleep(10)
        security_report = security_report + Utilities.DeviceState(entity_id).capitalize() + "\n"
    else:
        security_report = security_report + "**" + lock_name + "**: " + current_state.capitalize() + "\n"

def LockitDown():
    global security_report
    global security_report_title
    global current_hour

    security_report_title = current_hour + " Security Status Report:\n\n"
    current_hour = Utilities.CurrentHour()
    FridayNotify("", Thoughts.SecurityCheckResponses())
    
    """Loop thru all the doors and lock them"""
    for lock in locks:
        LockDoor(lock)
    """Check to see if the car is home, if so lock it."""
    if Utilities.DeviceState(primary_vehicle) == "Home":
        for lock in ford_locks:
            if Utilities.DeviceState(lock)!= "locked":
                LockDoor(lock)
            else:
                security_report = security_report + "**"+ Utilities.DeviceFriendlyName(primary_vehicle) + "**: " + Utilities.DeviceState(lock).capitalize() + "\n"
    else: 
        security_report = security_report + "**" + Utilities.DeviceFriendlyName(primary_vehicle) + "**: " + "Not Home -> Skipping\n"
    if Utilities.DeviceState(secondary_vehicle) == "Home":
        for lock in tesla_locks:
            if Utilities.DeviceState(lock)!= "locked":
                LockDoor(lock)
            else:
                security_report = security_report + "**" + Utilities.DeviceFriendlyName(secondary_vehicle) + "**: " + Utilities.DeviceState(lock).capitalize() + "\n"
    else: 
        security_report = security_report + "**" + Utilities.DeviceFriendlyName(secondary_vehicle) + "** : " + "Not Home -> Skipping\n"
 
    AlarmPanelStatus()
    FridayNotify(security_report_title, security_report)
    security_report = ""
    security_report_title = ""
    current_hour = ""

def AlarmPanelStatus():
    global security_report
    for panel in alarm_panels:
        if Utilities.DeviceState(panel) == "armed_home":
            security_report = security_report + "**" + Utilities.DeviceFriendlyName(panel) + "**: Armed - Home\n"
        elif Utilities.DeviceState(panel) == "armed_away":
            security_report = security_report + "**" + Utilities.DeviceFriendlyName(panel) + "**: Armed - Away\n"
        elif Utilities.DeviceState(panel) == "disarmed":
            security_report = security_report + "**" + Utilities.DeviceFriendlyName(panel) + "**: Not Armed\n"
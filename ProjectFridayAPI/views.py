from datetime import datetime
from flask import render_template, Flask, make_response, request
from Libraries.DailyMaintenance import DailyCleanup
from Libraries.SecurityCheck import LockitDown  
import Libraries.Discord
from ProjectFridayAPI import app
import json

@app.route('/')
@app.route('/home')
def home():
    """Renders the home page."""
    return render_template(
        'index.html',
        title='Project Friday',
        year=datetime.now().year,
    )

@app.route('/<path:path>', methods = ['POST', 'GET'])
def catch_all(path):
    return 'NOT IMPLEMENTED: %s' %path, 500

@app.post('/dailymaintenance')
def dailyMaintenance():
    DailyCleanup()
    return "SUCCESS", 200

@app.post('/securitycheck')
def securityCheck():
    LockitDown()
    return "SUCCESS", 200

@app.post('/test')
def testDiscord():
    Libraries.Discord.PrepMessage("Hello World!\nThis is Friday and I'm testing out my **new** notification format.", "Test", 65280)
    return "SUCCESS", 200

@app.route('/notify', methods=['POST'])
def fridayNotifications():
    data = request.json
    notificationType = str(data.get('type'))
    message = str(data.get('message'))
    title = str(data.get('title'))
    color = int(data.get('color'))
    image = str(data.get('image'))
  
    print("Image: " + image)
    match notificationType:
        case 'default':
            obj = Libraries.Discord.PrepMessage(message, title, color, image)      
            Libraries.Discord.SendMessage(json.dumps(obj))
        case 'AppleTV':
            obj = Libraries.Discord.PrepMessage(Libraries.Utilities.AppleTVAppIDLookup(message), title, color)
            Libraries.Discord.SendMessage(json.dumps(obj))
        case _:
            print('Invalid notification type: ' + notificationType)

    return data


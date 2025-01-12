"""
This script runs the ProjectFridayAPI application using a development server.
"""
import os
import platform
from os import environ
from ProjectFridayAPI import app
import Libraries.ConfigFile

if __name__ == '__main__':
    if (platform.system == 'Windows'):
        HOST = environ.get('SERVER_HOST', 'localhost')
    else:
        HOST = environ.get('SERVER_HOST', '192.168.100.66')
    try:
        PORT = int(environ.get('SERVER_PORT', '48526'))
    except ValueError:
        PORT = 5555
    app.run(HOST, PORT, debug=False)
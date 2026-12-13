#================================
# libraries
#================================

import os
import json
import discord
from discord.ext import commands
from dotenv import load_dotenv
#================================
# loading the token and the rcon password if ever setup
#================================
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
RCON_PASSWORD = os.getenv("RCON_PASSWORD")
#================================
# global variables will go here
#================================

DATA_FILE = "data.json"
# rcon stuff goes here




#================================
# loading and saving data to json
#================================

def save_data(serverRecords):
    with open(DATA_FILE, "w", encoding = "utf-8") as recordsFile:
        json.dump(serverRecords, recordsFile, indent = 4)

def load_data():
    defaultRecords = {
        "whitelist": {},
        "banned": [],
        "coords": [],
        "chat_scores": {}
    }

    #returns loaded file and adds the categories if they are missing (wont handle corruption tho)
    if (os.path.exists(DATA_FILE)) and (os.path.getsize(DATA_FILE) > 0):
        with open(DATA_FILE, "r", encoding = "utf-8") as recordsFile:
            recordsFromFile = json.load(recordsFile)

        if "whitelist" not in recordsFromFile:
            recordsFromFile["whitelist"] = {}
        if "banned" not in recordsFromFile:
            recordsFromFile["banned"] = []
        if "coords" not in recordsFromFile:
            recordsFromFile["coords"] = []
        if "chat_scores" not in recordsFromFile:
            recordsFromFile["chat_scores"] = {}

        return recordsFromFile

    save_data(defaultRecords)
    return defaultRecords


#================================
# checking roles as needed
#================================





#================================
# message counting 
#================================





#================================
# whitelisting stuff
#================================







#================================
# coordinate marker management incl anti spam
#================================






#================================
# making tickets 
#================================
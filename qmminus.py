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
# keeping roles in .env just in case.
# env only returns as string, helper function attatched to return number if detected. 
#================================

#converts string from .env to integer, sets default value to 0 as fallback if missing
def load_id_from_env(envVariableName):
    rawValue = os.getenv(envVariableName)
    if (rawValue != None) and (rawValue.isdigit() == True):
        return int(rawValue)
    return 0

DATA_FILE = "data.json"
ADMIN_ROLE_ID = load_id_from_env("ADMIN_ROLE_ID")
MOD_ROLE_ID = load_id_from_env("MOD_ROLE_ID")
SERVER_ID = os.getenv("SERVER_ID")


# rcon stuff goes here
RCON_ENABLED = False



#================================
# loading and saving data to json
#================================

#puts updated data back into data.json
def save_data(serverRecords):
    with open(DATA_FILE, "w", encoding = "utf-8") as recordsFile:
        json.dump(serverRecords, recordsFile, indent = 4)

#loads data from json. Fills in missing fields if they are absent as default values.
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

#Given a UUID and roleID it can checkc whether a given user has a role or not
def has_role(discordMember, roleIdToCheck):
    if (discordMember == None) or (roleIdToCheck == 0):
        return False

    for memberRole in discordMember.roles:
        if memberRole.id == roleIdToCheck:
            return True

    return False


#ik u can bundle functionality of the is_admin to is_staff but just for the sake of readability i separated them.
#checks if a given UUID is admin for certain commands that require it. (above staff)
def is_admin(discordMember):
    return has_role(discordMember, ADMIN_ROLE_ID)

#checks if a given UUID is staff for certain commands that require it.
def is_staff(discordMember):
    if (is_admin(discordMember) == True):
        return True
    if (has_role(discordMember, MOD_ROLE_ID) == True):
        return True
    
    return False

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

#================================
# bot startup
#================================

#below block creates bot and sets perms, initializes data asw.
requiredIntents = discord.Intents.default()
requiredIntents.members = True
requiredIntents.message_content = True
bot = commands.Bot(command_prefix= "/", intents = requiredIntents)
serverRecords = load_data()

#bot starts, confirms it.
@bot.event
async def on_ready():
    if SERVER_ID == 0:
        print("server ID missing")
    else:
        #Sends / commands to server.
        targetServer = discord.Object(id = SERVER_ID)
        bot.tree.copy_global_to(guild=targetServer)
        await bot.tree.sync(guild=targetServer)

    print("QMMinus online. RCON Enabled = " + str(RCON_ENABLED))

#================================
# TEMPORARY CODE FOR TESTING
#================================


#================================
# Starting the program
#================================
if BOT_TOKEN == None:
    print("Error no bot token")
else:
    bot.run(BOT_TOKEN)
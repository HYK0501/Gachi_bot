import discord
from discord.ext import commands
import asyncio
import sys
import random
import os.path
from dotenv import load_dotenv
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--number", help="ex: the number present a voice actress like 217 57 557 201")
args = parser.parse_args()
bot_role = args.number

# Initialize the bot with intents
intents = discord.Intents.default()
intents.guilds = True  # Enable guild-related intents to access servers and channels
bot = commands.Bot(command_prefix='!', intents=intents)


def get_random_file_path(folder_path):
    # Get list of all files in the folder
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

    # Return None if folder is empty
    if not files:
        return None

    # Select random file
    random_file = random.choice(files)

    # Return full path
    return os.path.join(folder_path, random_file)


# Event: Bot is ready
@bot.event
async def on_ready():
    load_dotenv()
    print(f'Logged in as {bot.user.name}')
    try:
        server_id = int(os.getenv("server_id"))
        channel_id = int(os.getenv("channel_id"))
        numbers = str(os.getenv("number_lists"))
        names = str(os.getenv("name_lists"))
        msgs = str(os.getenv("msgs"))
        number_list = numbers.split(",")
        name_list = names.split(",")
        msgs_list = msgs.split(",")
        now_name = ""
        now_msg = ""

        for index in range(len(number_list)):
            if bot_role == number_list[index]:
                now_name = name_list[index]
                now_msg = msgs_list[index]
                break;
        if now_name == "":
            sys.exit(1)

        # Get the server (guild) by ID
        guild = bot.get_guild(server_id)
        if guild is None:
            print(f'Error: Server with ID {server_id} not found. Ensure the bot is in the server.')
            await bot.close()
            sys.exit(1)

        # Get the channel by ID
        channel = guild.get_channel(channel_id)
        if channel is None:
            print(f'Error: Channel with ID {channel_id} not found in server {guild.name}.')
            await bot.close()
            sys.exit(1)

        # Path to the image file (replace with your image path)
        root = os.getenv("image_path_root")
        image_path_root = os.path.join(root, now_name)
        image_path = get_random_file_path(image_path_root)
        #if os.path.isfile(image_path + ".png"):
        #    image_path = image_path + ".png"
        #else:
        #    image_path = image_path + ".jpg"

        try:
            # Create a File object for the image
            file = discord.File(image_path, filename='image.png')

            # Send the message with the image
            await channel.send(content=now_msg, file=file)
            print(f'Message with image sent successfully to {channel.name} in {guild.name}!')
        except FileNotFoundError:
            print(f'Error: Image file "{image_path}" not found.')
        except discord.errors.Forbidden:
            print(f'Error: Bot lacks permission to send messages in channel {channel.name}.')
        except Exception as e:
            print(f'Error: {e}')

        # Close the bot after sending the message
        await bot.close()
        print('Bot disconnected.')
        sys.exit(0)

    except Exception as e:
        print(f'Error: {e}')
        await bot.close()
        sys.exit(1)


# Replace 'YOUR_BOT_TOKEN' with your actual bot token
async def main():
    load_dotenv()
    try:
        tokens = str(os.getenv("token"))
        token_list = tokens.split(",")
        if bot_role == "57":
            await bot.start(token_list[0])
        elif bot_role == "201":
            await bot.start(token_list[1])
    except discord.errors.LoginFailure:
        print('Error Invalid bot token.')
        sys.exit(1)
    except Exception as e:
        print(f'Error {e}')
        sys.exit(1)

# Run the bot
if __name__ == '__main__':
    asyncio.run(main())
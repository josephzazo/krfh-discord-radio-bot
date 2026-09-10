import os

import discord
from discord import app_commands
from dotenv import load_dotenv

KRFH_STREAM_URL = "https://krfh.streamguys1.com/"

load_dotenv()

token = os.getenv("DISCORD_TOKEN")

if token is None:
    raise RuntimeError("DISCORD_TOKEN is missing")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
commands = app_commands.CommandTree(client)

@commands.command(name="play", description="Play KRFH live in your voice channel")
async def play(interaction: discord.Interaction):
    voice_state = interaction.user.voice

    if voice_state is None or voice_state.channel is None:
        await interaction.response.send_message(
                "Join a voice channel first.",
                ephemeral=True,
        )
        return

    await interaction.response.defer()

    channel = voice_state.channel
    voice_client = interaction.guild.voice_client

    if voice_client is None:
        voice_client = await channel.connect()
    elif voice_client.channel != channel:
        await voice_client.move_to(channel)

    if voice_client.is_playing() or voice_client.is_paused():
        voice_client.stop()

    audio_source = discord.FFmpegPCMAudio(
            source=KRFH_STREAM_URL,
            before_options="-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
            options="-vn",
    )

    voice_client.play(audio_source)

    await interaction.edit_original_response(
            content=f"Playing KRFH in {channel.name}."
    )

@commands.command(name="stop", description="Stop KRFH and disconnect")
async def stop(interaction: discord.Interaction):
    voice_client = interaction.guild.voice_client

    if voice_client is None:
        await interaction.response.send_message(
                "I am not connected to a voice channel.",
                ephemeral=True,
        )
        return

    if voice_client.is_playing() or voice_client.is_paused():
        voice_client.stop()

    await voice_client.disconnect()
    await interaction.response.send_message(
            "Stopped KRFH and disconnected."
    )

@commands.command(name="ping", description="Check whether the bot is running")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("KRFH Radio is online!")

@commands.command(name="join", description="Join your current voice channel")
async def join(interaction: discord.Interaction):
    voice_state = interaction.user.voice

    if voice_state is None or voice_state.channel is None:
        await interaction.response.send_message(
                "Join a voice channel first.",
                ephemeral=True,
        )
        return

    channel = voice_state.channel
    current_connection = interaction.guild.voice_client
    
    if current_connection is None:
        await channel.connect()
    else:
        await current_connection.move_to(channel)

    await interaction.response.send_message(f"Joined {channel.name}.")

@client.event
async def on_ready():
    synced_commands = await commands.sync()

    print(f"Logged in as {client.user}")
    print(f"Synced {len(synced_commands)} command(s)")

client.run(token)

import random
import discord
from discord import app_commands

TOKEN = "MTQzNDEwODM4NzkwOTY5NzYxMA.G7jrvr.48ZyepcbhVY4qdaIB4a31xY67KiYcobVr_ntSg"

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@tree.command(name="ba", description="ทำนายสี 3 ครั้ง แล้วสุ่มผล")
@app_commands.describe(
    color1="สีแรก (แดง/น้ำเงิน)",
    color2="สีที่สอง (แดง/น้ำเงิน)",
    color3="สีที่สาม (แดง/น้ำเงิน)"
)
async def ba(interaction: discord.Interaction, color1: str, color2: str, color3: str):

    valid = ["แดง", "น้ำเงิน"]
    picks = [color1, color2, color3]

    for c in picks:
        if c not in valid:
            await interaction.response.send_message("⚠️ ใส่เฉพาะ **แดง** หรือ **น้ำเงิน** เท่านั้น", ephemeral=True)
            return

    result = random.choice(valid)
    percent = random.randint(1, 100)

    embed = discord.Embed(
        title="บาคาร่า 🔮",
        description=f"{interaction.user.mention}",
        color=discord.Color.random()
    )
    embed.add_field(name="🎨 คุณเลือก", value=f"{color1}, {color2}, {color3}", inline=False)
    embed.add_field(name="🎯 สุ่มผล", value=f"**{result}**", inline=True)
    embed.add_field(name="📊 เปอร์เซ็น", value=f"**{percent}%**", inline=True)

    await interaction.response.send_message(embed=embed, ephemeral=True)


@client.event
async def on_ready():
    await tree.sync()
    print(f"✅ บอทออนไลน์: {client.user}")

client.run(TOKEN)
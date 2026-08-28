import os
import certifi

# Força o Python a usar os certificados de segurança atualizados do pacote certifi
os.environ["SSL_CERT_FILE"] = certifi.where()

import discord
from discord.ext import commands

# inicializando o bot
intents = discord.Intents.default()
intents.message_content = True # para ler mensagens
bot = commands.Bot(command_prefix="!", intents=intents)
#variaveis globais
time = 0
mode = ""
energy_v = 0.0
energy_i = 0.0

def water_used(time):#define a quantidade de água usada
    wasted_water = time * 9
    return "Você gastou" +str(wasted_water)+ "litros de água"

def energy_used(mode, energy_v, energy_i):#define a energia usada
    if mode == "v":
        return energy_v
    elif mode == "i":
        return energy_i
    
def carbon_liberated(mode, energy_v, energy_i):#define o carbono liberado para fazer isso
    carbon_v = energy_v * 0.040
    carbon_i = energy_i * 0.040
    if mode == "v":
        return carbon_v
    elif mode == "i":
        return carbon_i
    
@bot.command(name="banho")
async def give_data(ctx, tempo: int, modo: str):
    global time, mode, energy_v, energy_i

    time = tempo
    mode = modo.lower()

    energy_v = (3500 * (time/60))/1000
    energy_i = (5500 * (time/60))/1000

    resultado_agua = water_used(time)
    resultado_energia = energy_used(mode, energy_v, energy_i)
    resultado_carbono = carbon_liberated(mode, energy_v, energy_i)

    data = (
        f"{resultado_agua}\n"
        f"Você gastou {resultado_energia:.2f} kWh\n"
        f"Você liberou {resultado_carbono:.3f} kg de carbono"
    )

    # 4. Envia o resultado para o canal do Discord
    await ctx.send(data)

@bot.event
async def on_ready():
    print("bot rodando")
# inicia o bot
bot.run("seu_token")
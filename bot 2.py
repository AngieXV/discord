import discord

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send("hola!")
    elif message.content.startswith('$Como estas?'):
        await message.channel.send("\U0001f642")
    elif message.content.startswith('$Como te llamas?'):
        await message.channel.send("Me llamo Bot de Prueba de Kodland")
    elif message.content.startswith('$Eres inteligente?'):
        await message.channel.send("Si, claro tu puedes preguntarle a Kodland")
    elif message.content.startswith('$Cual es tu color favorito?'):
        await message.channel.send("Mi color favorito son todos los colores pero me gusta mucho el azul")
    elif message.content.startswith('$Quien te hizo?'):
        await message.channel.send("No lo se, pero Kodland me esta enseñando muchas cosas")
    elif message.content.startswith('$Que puedes hacer?'):
        await message.channel.send("Puedo responder a muchas preguntas y aprender mas cada dia")
    elif message.content.startswith('$Eres un bot?'):
        await message.channel.send("Si, soy un bot de Discord creado desde visual code para aprender")
    elif message.content.startswith('$Cuantos años tienes?'):
        await message.channel.send("No tengo edad, pero estoy aprendiendo cada dia")
    elif message.content.startswith('$Que lenguaje de programacion usas?'):
        await message.channel.send("Estoy programado en Python")
    elif message.content.startswith('$Dime un chiste'):
        await message.channel.send("¿Por qué los programadores confunden Halloween con Navidad? Porque OCT 31 == DEC 25.")
    elif message.content.startswith('$Motivame'):
        await message.channel.send("¡Sigue adelante, lo estás haciendo genial!")
    elif message.content.startswith('$Inspírame'):
        await message.channel.send("La única manera de hacer un gran trabajo es amar lo que haces. - Steve Jobs")
    else:
        await message.channel.send(message.content)

client.run("Pon tu token")
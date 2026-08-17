import discord
from discord.ext import commands
import yt_dlp

permissoes = discord.Intents.default()
permissoes.message_content = True

YTDL_OPTIONS = {
    'format': 'bestaudio/best',
    'noplaylist': True,
    'quiet': True,
    'default_search': 'auto',
    'source_address': '0.0.0.0' }

FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'     

}


bot = commands.Bot(command_prefix="b!", intents=permissoes)
@bot.event
async def on_ready():
    print("Estamos online!")

bot.remove_command("help")

@bot.command()
async def salve(ctx):
    await ctx.send("Salve!")

@bot.command(aliases=["ola", "Ola", "Olá", "OLÁ", "OLA"])
async def olá(ctx):
    await ctx.send("Olá, tudo bem?")

@bot.command(aliases=["join", "entrar"])
async def conectar(ctx):
    if ctx.author.voice:
        canal = ctx.author.voice.channel
        await canal.connect()
        await ctx.send(f"Entrei no canal **{canal.name}**!")
    else:
        await ctx.send("Você precisa estar em um canal de voz primeiro!")    

@bot.command(aliases=["leave", "sair"])
async def desconectar(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()   
        await ctx.send("Estou saindo, até logo!")
    else:
        await ctx.send("Eu não estou em nenhum canal de voz!")     

@bot.command()
async def latamonstre(ctx):
    await ctx.send("Ok chefe, abrindo lata monstre")

@bot.command()
async def ajuda(ctx):
    texto_ajuda = (
        "###  Lista de Comandos do brubot-1\n\n"
        "- `b!salve`: Manda um salve no chat.\n"
        "- `b!olá`: O bot te cumprimenta (aceita `b!ola`, `b!Olá`, etc).\n"
        "- `b!latamonstre`: Bot, abrir lata monstre.\n"
        "- `b!join`: Conecta o bot no seu canal de voz. (Também funciona com `b!entrar` e `b!conectar`).\n"
        "- `b!leave`: Desconecta o bot do canal. (Também funciona com `b!sair` e `b!desconectar`).\n"
        "- `b!play`: Toca uma música do YouTube. (Também funciona como `b!p`).\n"
        "- `b!stop`: Para a música e desconecta o bot da sala (Também funciona como `b!s` e serve quando o bot está em silêncio).\n"
        "---"
    )
    await ctx.send(texto_ajuda)

@bot.command(aliases=["p"])
async def play(ctx, *, busca):
    if not ctx.voice_client:
        if ctx.author.voice:
            await ctx.author.voice.channel.connect()
        else:
            return await ctx.send("Você precisa estar em um canal de voz primeiro!")    
            
    await ctx.send(f"🔍 Buscando por `{busca}`... Aguarde.")

    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ytdl:
        try:
            info = ytdl.extract_info(busca, download=False)
            if 'entries' in info:
                info = info['entries'][0]

            url_audio = info['url']  
            titulo_musica = info['title']  
        except Exception as e:
            return await ctx.send(f"❌ Erro ao buscar a música: {e}")  
        
    if ctx.voice_client.is_playing():
        ctx.voice_client.stop()

    fonte_audio = discord.FFmpegPCMAudio(url_audio, **FFMPEG_OPTIONS)
    ctx.voice_client.play(fonte_audio)

    await ctx.send(f"🎶 Tocando agora: **{titulo_musica}**")

@bot.command(aliases=["s"])
async def stop(ctx):
    if ctx.voice_client:
        if ctx.voice_client.is_playing():
            ctx.voice_client.stop()
        await ctx.voice_client.disconnect()
        await ctx.send("Música parada, até logo!")
    else:
        await ctx.send("Você precisa estar em um canal de voz primeiro!")    














bot.run("TOKEN_BOT")



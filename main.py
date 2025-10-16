import os
import discord
from discord.ext import commands, tasks
from dotenv import load_dotenv
import json
from datetime import datetime

# Carrega as variáveis de ambiente
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Configura as intents necessárias
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# Inicializa o bot
bot = commands.Bot(command_prefix="w!", intents=intents, help_command=None)

# ========================================
# 📍 CONFIGURAÇÃO DOS CANAIS - MUDE AQUI!
# ========================================
CHANNEL_ID = 1427840557534937162
WELCOME_CHANNEL_ID = 1427840557534937162
# ========================================


@tasks.loop(minutes=25)
async def send_message_loop():
    """Envia uma mensagem a cada 25 minutos e deleta após 5 minutos"""
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        try:
            embed = discord.Embed(
                title="🌿 Weed & Code Bot",
                description="**Olá, comunidade!**\n\n"
                            "💻 Meu prefixo é `w!`\n"
                            "📚 Use `w!help` para ver todos os comandos\n"
                            "🚀 Estou aqui para ajudar a comunidade!\n\n"
                            "✨ *Programação + Cultura Consciente*",
                color=0x2ecc71
            )
            embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1427840557534937162/1427842769464070214/AHvdh8STDtshAAAAAElFTkSuQmCC.png")
            embed.set_footer(text="🌿 Weed & Code Community | Esta mensagem será deletada em 5 minutos", icon_url="https://cdn.discordapp.com/attachments/1427840557534937162/1427842769464070214/AHvdh8STDtshAAAAAElFTkSuQmCC.png")
            
            await channel.send(embed=embed, delete_after=300)
            print(f"✅ Mensagem automática enviada em {channel.name} (será deletada em 5 minutos)")
        except discord.Forbidden:
            print("❌ Sem permissão para enviar mensagens neste canal!")
        except Exception as e:
            print(f"❌ Erro ao enviar mensagem: {e}")
    else:
        print(f"⚠️ Canal {CHANNEL_ID} não encontrado!")


@send_message_loop.before_loop
async def before_loop():
    """Aguarda o bot estar pronto"""
    await bot.wait_until_ready()
    print("⏰ Aguardando para iniciar o loop...")


@bot.event
async def on_ready():
    """Executado quando o bot conecta"""
    print("=" * 50)
    print(f"✅ Bot conectado como: {bot.user}")
    print(f"📊 ID do Bot: {bot.user.id}")
    print(f"🌐 Servidores: {len(bot.guilds)}")
    print(f"⏱️ Loop configurado para: 25 minutos")
    print(f"🗑️ Mensagens deletadas após: 5 minutos")
    print(f"📢 Canal de mensagens: {CHANNEL_ID}")
    print(f"👋 Canal de boas-vindas: {WELCOME_CHANNEL_ID}")
    print("=" * 50)
    
    if not send_message_loop.is_running():
        send_message_loop.start()
        print("🔄 Loop iniciado com sucesso!")


@bot.event
async def on_member_join(member):
    """Envia mensagem de boas-vindas para novos membros"""
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    
    if channel:
        embed = discord.Embed(
            title="🌿 Bem-vindo à Comunidade Weed & Code!",
            description=f"Olá, {member.mention}! É um prazer ter você com a gente na Comunidade Weed & Code — um espaço dedicado a quem acredita na força da inovação, do conhecimento e da cultura consciente.\n\n"
                        f"💻 Aqui falamos sobre programação, tecnologia, ciência e cultura canábica, sempre com respeito, curiosidade e mente aberta.\n\n"
                        f"🚀 Participe das discussões, compartilhe seu conhecimento e aproveite para aprender com outras pessoas que vivem o mesmo propósito: evoluir juntos.\n\n"
                        f"✨ Sinta-se em casa e contribua para manter esse espaço colaborativo, acolhedor e responsável.",
            color=0x2ecc71
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_image(url="https://i.imgur.com/9QZJ5Kf.png")
        embed.add_field(
            name="📋 Informações",
            value=f"Você é o membro **#{member.guild.member_count}**!",
            inline=False
        )
        embed.add_field(
            name="🤖 Como usar o bot",
            value="Meu prefixo é `w!` - Use `w!help` para ver os comandos!",
            inline=False
        )
        embed.set_footer(text=f"Entrou em {member.joined_at.strftime('%d/%m/%Y às %H:%M')}")
        
        try:
            await channel.send(embed=embed)
            print(f"👋 Mensagem de boas-vindas enviada para {member.name}")
        except discord.Forbidden:
            print("❌ Sem permissão para enviar no canal de boas-vindas!")
        except Exception as e:
            print(f"❌ Erro ao enviar boas-vindas: {e}")
    else:
        print(f"⚠️ Canal de boas-vindas {WELCOME_CHANNEL_ID} não encontrado!")


@bot.event
async def on_member_remove(member):
    """Registra quando um membro sai do servidor"""
    print(f"👋 {member.name} saiu do servidor")


@bot.event
async def on_message(message):
    """Processa mensagens"""
    if message.author.bot:
        return
    await bot.process_commands(message)


@bot.command(name="ping")
async def ping(ctx):
    """Verifica a latência do bot"""
    latency = round(bot.latency * 1000)
    embed = discord.Embed(
        title="🏓 Pong!",
        description=f"Latência: **{latency}ms**",
        color=discord.Color.green()
    )
    await ctx.send(embed=embed)


@bot.command(name="oi")
async def oi(ctx):
    """Saudação"""
    await ctx.send(f"👋 Olá {ctx.author.mention}! Meu prefixo é `w!`\nUse `w!help` para ver os comandos!")


@bot.command(name="help", aliases=["ajuda", "comandos"])
async def help_command(ctx):
    """Mostra todos os comandos disponíveis"""
    embed = discord.Embed(
        title="🌿 Comandos do Weed & Code Bot",
        description="Aqui estão todos os comandos disponíveis!\n**Prefixo:** `w!`",
        color=0x2ecc71
    )
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1427840557534937162/1427842769464070214/AHvdh8STDtshAAAAAElFTkSuQmCC.png")
    
    # Comandos gerais
    embed.add_field(
        name="📋 Comandos Gerais",
        value=(
            "**w!ping** - Verifica a latência do bot\n"
            "**w!oi** - Receba uma saudação\n"
            "**w!info** - Informações sobre o bot\n"
            "**w!help** - Mostra este menu"
            
        ),
        inline=False
    )
    
    # Comandos de moderação
    embed.add_field(
        name="🛡️ Moderação (Requer permissão)",
        value=(
            "**w!clear [quantidade]** - Limpa mensagens (padrão: 10)\n"
            "**w!limpar [quantidade]** - Mesmo que clear\n"
            "**w!clearbots [quantidade]** - Limpa mensagens de bots\n"
            "**w!limparbot [quantidade]** - Mesmo que clearbots"
        ),
        inline=False
    )
    
    # Comandos de administração
    embed.add_field(
        name="⚙️ Administração (Requer Admin)",
        value=(
            "**w!backup** - Cria backup completo do servidor\n"
            "**w!backupinfo** - Mostra informações dos backups"
        ),
        inline=False
    )
    
    # Informações adicionais
    embed.add_field(
        name="💡 Dicas",
        value=(
            "• Use `w!clear 50` para deletar 50 mensagens\n"
            "• Máximo de 100 mensagens por comando\n"
            "• Comandos de moderação precisam da permissão **Gerenciar Mensagens**\n"
            "• Backup salva: canais, roles, emojis e configurações"
        ),
        inline=False
    )
    
    embed.set_footer(text="🌿 Weed & Code Community | Programação + Cultura Consciente")
    
    await ctx.send(embed=embed)


@bot.command(name="info")
async def info(ctx):
    """Informações do bot"""
    embed = discord.Embed(
        title="ℹ️ Informações do Bot",
        color=discord.Color.blue()
    )
    embed.add_field(name="Prefixo", value="`w!`", inline=True)
    embed.add_field(name="Servidores", value=str(len(bot.guilds)), inline=True)
    embed.add_field(name="Latência", value=f"{round(bot.latency * 1000)}ms", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="clear", aliases=["limpar", "purge"])
@commands.has_permissions(manage_messages=True)
async def clear(ctx, quantidade: int = 10):
    """Limpa mensagens do canal (Requer permissão de gerenciar mensagens)
    
    Uso: w!clear [quantidade]
    Exemplo: w!clear 50
    """
    if quantidade < 1:
        await ctx.send("❌ A quantidade deve ser maior que 0!")
        return
    
    if quantidade > 100:
        await ctx.send("❌ Você só pode deletar até 100 mensagens por vez!")
        return
    
    try:
        deleted = await ctx.channel.purge(limit=quantidade + 1)
        
        confirmation = await ctx.send(
            f"🗑️ **{len(deleted) - 1} mensagens** foram deletadas por {ctx.author.mention}!",
            delete_after=5
        )
        print(f"✅ {ctx.author} deletou {len(deleted) - 1} mensagens em #{ctx.channel.name}")
    
    except discord.Forbidden:
        await ctx.send("❌ Não tenho permissão para deletar mensagens!")
    except discord.HTTPException as e:
        await ctx.send(f"❌ Erro ao deletar mensagens: {e}")


@bot.command(name="clearbots", aliases=["limparbot"])
@commands.has_permissions(manage_messages=True)
async def clearbots(ctx, quantidade: int = 50):
    """Limpa apenas mensagens de bots
    
    Uso: w!clearbots [quantidade]
    """
    if quantidade < 1 or quantidade > 100:
        await ctx.send("❌ A quantidade deve ser entre 1 e 100!")
        return
    
    try:
        def is_bot(message):
            return message.author.bot
        
        deleted = await ctx.channel.purge(limit=quantidade, check=is_bot)
        
        confirmation = await ctx.send(
            f"🤖 **{len(deleted)} mensagens de bots** foram deletadas!",
            delete_after=5
        )
        print(f"✅ {ctx.author} deletou {len(deleted)} mensagens de bots em #{ctx.channel.name}")
    
    except discord.Forbidden:
        await ctx.send("❌ Não tenho permissão para deletar mensagens!")
    except discord.HTTPException as e:
        await ctx.send(f"❌ Erro ao deletar mensagens: {e}")


@bot.command(name="regras")
async def regras(ctx):
    """Exibe as regras do servidor"""
    embed1 = discord.Embed(
        title="📜 Regras da Comunidade Weed & Code",
        description="Bem-vindo à nossa comunidade! Para manter um ambiente saudável, colaborativo e respeitoso, pedimos que todos sigam estas regras:",
        color=0x2ecc71
    )
    embed1.set_thumbnail(url="https://cdn.discordapp.com/attachments/1427840557534937162/1427842769464070214/AHvdh8STDtshAAAAAElFTkSuQmCC.png")
    
    embed2 = discord.Embed(
        title="🤝 Respeito e Convivência",
        description="Nossa comunidade é um espaço para todos. Mantenha o respeito sempre!",
        color=0x2ecc71
    )
    embed2.add_field(
        name="❌ Não toleramos:",
        value="• **Racismo** de qualquer tipo\n"
              "• **Homofobia, transfobia** ou qualquer discriminação LGBTQIA+\n"
              "• **Machismo, misoginia** ou sexismo\n"
              "• **Xenofobia** ou preconceito contra nacionalidades\n"
              "• **Intolerância religiosa**\n"
              "• **Discurso de ódio** de qualquer natureza",
        inline=False
    )
    embed2.add_field(
        name="🚫 Comportamentos proibidos:",
        value="• **Assédio ou bullying**\n"
              "• **Spam ou flood** de mensagens\n"
              "• **Conteúdo NSFW** fora dos canais apropriados\n"
              "• **Divulgação não autorizada** de servidores/links\n"
              "• **Venda ou promoção** de produtos ilegais\n"
              "• **Pirataria** ou compartilhamento de conteúdo protegido",
        inline=False
    )
    
    embed3 = discord.Embed(
        title="💻 Convivência na Comunidade",
        color=0x2ecc71
    )
    embed3.add_field(
        name="✅ Incentivamos:",
        value="• **Respeito mútuo** e diálogo construtivo\n"
              "• **Compartilhamento de conhecimento**\n"
              "• **Ajuda aos membros** da comunidade\n"
              "• **Debates saudáveis** sobre tecnologia e cultura\n"
              "• **Cultura consciente** e responsável",
        inline=False
    )
    embed3.add_field(
        name="📢 Uso dos canais:",
        value="• Mantenha as conversas **nos canais apropriados**\n"
              "• Use os **canais de ajuda** para dúvidas técnicas\n"
              "• Evite **off-topic** excessivo\n"
              "• Respeite os **tópicos fixados**",
        inline=False
    )
    
    embed4 = discord.Embed(
        title="⚖️ Consequências",
        description="O não cumprimento das regras pode resultar em:\n"
                    "• **Advertência** pela staff\n"
                    "• **Timeout/Mute** temporário\n"
                    "• **Ban permanente** em casos graves\n\n"
                    "A moderação tem a palavra final em todas as decisões.",
        color=0xe74c3c
    )
    embed4.set_footer(text="🌿 Obrigado por fazer parte da Weed & Code Community!")
    
    await ctx.send(embed=embed1)
    await ctx.send(embed=embed2)
    await ctx.send(embed=embed3)
    await ctx.send(embed=embed4)


@bot.command(name="backup")
@commands.has_permissions(administrator=True)
async def backup(ctx):
    """Cria um backup completo do servidor (Requer permissão de administrador)
    
    O backup inclui:
    - Informações do servidor
    - Categorias e canais
    - Cargos (roles)
    - Emojis
    - Configurações gerais
    """
    guild = ctx.guild
    
    status_msg = await ctx.send("🔄 Criando backup do servidor... Por favor, aguarde.")
    
    try:
        # Criar pasta de backups se não existir
        if not os.path.exists("backups"):
            os.makedirs("backups")
        
        # Dados do backup
        backup_data = {
            "server_info": {
                "name": guild.name,
                "id": str(guild.id),
                "owner_id": str(guild.owner_id),
                "member_count": guild.member_count,
                "created_at": guild.created_at.isoformat(),
                "description": guild.description,
                "verification_level": str(guild.verification_level),
                "explicit_content_filter": str(guild.explicit_content_filter),
                "default_notifications": str(guild.default_notifications),
                "afk_timeout": guild.afk_timeout,
                "backup_date": datetime.now().isoformat()
            },
            "roles": [],
            "categories": [],
            "text_channels": [],
            "voice_channels": [],
            "emojis": []
        }
        
        # Backup de roles (cargos)
        for role in guild.roles:
            if role.name != "@everyone":
                backup_data["roles"].append({
                    "name": role.name,
                    "id": str(role.id),
                    "color": str(role.color),
                    "position": role.position,
                    "permissions": role.permissions.value,
                    "hoist": role.hoist,
                    "mentionable": role.mentionable
                })
        
        # Backup de categorias e canais
        for category in guild.categories:
            category_data = {
                "name": category.name,
                "id": str(category.id),
                "position": category.position,
                "channels": []
            }
            
            for channel in category.channels:
                if isinstance(channel, discord.TextChannel):
                    category_data["channels"].append({
                        "type": "text",
                        "name": channel.name,
                        "id": str(channel.id),
                        "position": channel.position,
                        "topic": channel.topic,
                        "nsfw": channel.nsfw,
                        "slowmode_delay": channel.slowmode_delay
                    })
                elif isinstance(channel, discord.VoiceChannel):
                    category_data["channels"].append({
                        "type": "voice",
                        "name": channel.name,
                        "id": str(channel.id),
                        "position": channel.position,
                        "bitrate": channel.bitrate,
                        "user_limit": channel.user_limit
                    })
            
            backup_data["categories"].append(category_data)
        
        # Canais sem categoria
        for channel in guild.channels:
            if channel.category is None:
                if isinstance(channel, discord.TextChannel):
                    backup_data["text_channels"].append({
                        "name": channel.name,
                        "id": str(channel.id),
                        "position": channel.position,
                        "topic": channel.topic,
                        "nsfw": channel.nsfw,
                        "slowmode_delay": channel.slowmode_delay
                    })
                elif isinstance(channel, discord.VoiceChannel):
                    backup_data["voice_channels"].append({
                        "name": channel.name,
                        "id": str(channel.id),
                        "position": channel.position,
                        "bitrate": channel.bitrate,
                        "user_limit": channel.user_limit
                    })
        
        # Backup de emojis
        for emoji in guild.emojis:
            backup_data["emojis"].append({
                "name": emoji.name,
                "id": str(emoji.id),
                "animated": emoji.animated,
                "url": str(emoji.url)
            })
        
        # Salvar backup em arquivo JSON
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"backups/backup_{guild.name}_{timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(backup_data, f, indent=4, ensure_ascii=False)
        
        await status_msg.delete()
        
        # Embed de sucesso
        embed = discord.Embed(
            title="✅ Backup Criado com Sucesso!",
            description=f"Backup do servidor **{guild.name}** foi criado com sucesso!",
            color=0x2ecc71,
            timestamp=datetime.now()
        )
        embed.add_field(name="📁 Arquivo", value=f"`{filename}`", inline=False)
        
        # Contadores
        text_count = len(backup_data['text_channels'])
        voice_count = len(backup_data['voice_channels'])
        for cat in backup_data['categories']:
            for ch in cat['channels']:
                if ch['type'] == 'text':
                    text_count += 1
                else:
                    voice_count += 1
        
        embed.add_field(name="📊 Estatísticas", value=(
            f"**Cargos:** {len(backup_data['roles'])}\n"
            f"**Categorias:** {len(backup_data['categories'])}\n"
            f"**Canais de Texto:** {text_count}\n"
            f"**Canais de Voz:** {voice_count}\n"
            f"**Emojis:** {len(backup_data['emojis'])}\n"
            f"**Membros:** {guild.member_count}"
        ), inline=False)
        embed.set_footer(text=f"Backup realizado por {ctx.author}", icon_url=ctx.author.display_avatar.url)
        
        await ctx.send(embed=embed)
        
        # Enviar arquivo para o usuário
        try:
            with open(filename, "rb") as f:
                file = discord.File(f, filename=f"backup_{guild.name}.json")
                await ctx.author.send(
                    "📦 Aqui está o arquivo de backup do servidor:",
                    file=file
                )
            await ctx.send(f"✅ {ctx.author.mention} O arquivo de backup também foi enviado no seu DM!")
        except discord.Forbidden:
            await ctx.send("⚠️ Não consegui enviar o backup no DM. Verifique suas configurações de privacidade.")
        
        print(f"✅ Backup criado: {filename} por {ctx.author}")
    
    except Exception as e:
        await status_msg.delete()
        await ctx.send(f"❌ Erro ao criar backup: {e}")
        print(f"❌ Erro no backup: {e}")


@bot.command(name="backupinfo")
async def backupinfo(ctx):
    """Mostra informações sobre os backups salvos"""
    if not os.path.exists("backups"):
        await ctx.send("📂 Nenhum backup encontrado ainda. Use `w!backup` para criar um!")
        return
    
    backups = [f for f in os.listdir("backups") if f.endswith(".json")]
    
    if not backups:
        await ctx.send("📂 Nenhum backup encontrado ainda. Use `w!backup` para criar um!")
        return
    
    embed = discord.Embed(
        title="📦 Backups Disponíveis",
        description=f"Total de backups: **{len(backups)}**",
        color=0x3498db
    )
    
    # Mostrar últimos 10 backups
    for backup_file in sorted(backups, reverse=True)[:10]:
        try:
            filepath = os.path.join("backups", backup_file)
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            backup_date = datetime.fromisoformat(data["server_info"]["backup_date"])
            server_name = data["server_info"]["name"]
            
            embed.add_field(
                name=f"📁 {backup_file}",
                value=f"**Servidor:** {server_name}\n**Data:** {backup_date.strftime('%d/%m/%Y às %H:%M')}",
                inline=False
            )
        except Exception as e:
            embed.add_field(
                name=f"⚠️ {backup_file}",
                value="Erro ao ler informações",
                inline=False
            )
    
    embed.set_footer(text="Use w!backup para criar um novo backup")
    await ctx.send(embed=embed)


@bot.event
async def on_command_error(ctx, error):
    """Tratamento de erros"""
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("❌ Comando não encontrado! Use `w!help`")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ Faltando argumento: `{error.param.name}`")
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Você não tem permissão para usar este comando!")
    else:
        print(f"❌ Erro: {error}")


if __name__ == "__main__":
    if not TOKEN:
        print("❌ ERRO: Token não encontrado!")
        print("📝 Crie um arquivo .env com:")
        print("   DISCORD_TOKEN=seu_token_aqui")
        exit(1)
    
    try:
        print("🚀 Iniciando o bot...")
        bot.run(TOKEN)
    except discord.LoginFailure:
        print("❌ Token inválido! Verifique o token no .env")
    except Exception as e:
        print(f"❌ Erro fatal: {e}")
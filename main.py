import discord
import psutil
import typing
import datetime
import sqlite3
import random

import requests
import api
import button_main

from typing import Literal, Union, NamedTuple

from discord.ext import tasks, commands
from discord import app_commands
from discord import Interaction, Embed
from discord.utils import get
from discord.ui import Modal, TextInput,Button, View
from background import keep_alive
from pypresence import Presence

# библиотеки: psutil, discord, discord.py , requests, emoji,discord-py-interactions,discord-py-slash-command, discord-typings,async-timeout

token=api.ip
intents = discord.Intents.all()
connection = sqlite3.connect('server.db')
cursor = connection.cursor()
###############ии#########
from openai import OpenAI

client_ai = OpenAI(api_key="ваш ключ", base_url="https://api.deepseek.com/v1")

###########################
bot = commands.Bot(command_prefix='/',
    sync_commands_debug=True,
    sync_commands =True, 
    intents= discord.Intents.all())
#####################################Административные######################################
#команда /help с информации о sct, отделах sct и командах бота
@bot.tree.command(name="help",description="помощь по командам бота и проэкту SCT")
async def help(interaction:discord.Interaction):
    embed=discord.Embed(
        title="**Помощь**",
        description="""Выберете подходящую категорию для подробного получения информации: 

        💫 Информация о SCT group

        📚 Информация о отделах SCT group

        🛠 Информация о командах бота
        """,
        color=0x5555FF)

    embed.set_author(
            name = 'SCT GROUP',
            icon_url = 'https://i.ibb.co/NSWYsPn/Frame-17.png')
        
    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

    embed.set_footer(
        text="SCT GROUP",
        icon_url='https://i.ibb.co/NSWYsPn/Frame-17.png')
    await interaction.response.send_message(embed=embed,view= button_main.help_View())

#бан пользователя
@bot.hybrid_command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member:discord.User, *,reason: str):
    """Бан пользователя"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    await member.ban(reason=reason)#бан пользователя
    await ctx.send(f"{member.mention} был **забаннен**")#отправка в чат сообщения, что пользователь забанен
    #ембед для логи
    embed = discord.Embed(title="Бан лог", description=f"{member.mention} был **забанен** пользователем: {ctx.author.mention}\n\nПричина: `{reason}`", color=0x1355ed)
    embed.add_field(name="Пользователь", value=f"{member}", inline=True)
    embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
    embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
    current_time = datetime.datetime.now()
    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

    embed.set_footer(text=current_time)
    logchannel = bot.get_channel(1289645399534993562)#лог канал
    await logchannel.send(embed=embed)#отправка в лог канал эмбита
    return

#разбан пользователя
@bot.hybrid_command()
@commands.has_permissions(ban_members=True)
async def unban(ctx, member=None, *, reason: str):
    """Разбан пользователей"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    #проверка id
    if not member:
        await ctx.send("Укажите ID пользователя!")
    elif len(member) > 18:
        await ctx.send("Укажите ID пользователя!")
    else:
        try:
            member = int(member)
            user   = await bot.fetch_user(member)
        except:
            print('error')
            return

        #разбан пользователя
        await ctx.guild.unban(user, reason=reason)

        #Ембед для логи канала
        await ctx.send(f"<@!{user.id}> был **разбаннен**")
        embed = discord.Embed(title="Разбан лог", description=f"<@!{user.id}> был **разбанен** пользователем: {ctx.author.mention}\n\nПричина: `{reason}`", color=0x1355ed)
        embed.add_field(name="Пользователь", value=f"{user}", inline=True)
        embed.add_field(name="ID пользователя", value=f"{user.id}", inline=True)
        embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
        current_time = datetime.datetime.now()
        current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

        embed.set_footer(text=current_time)
        logchannel = bot.get_channel(1289645399534993562)#лог канал
        await logchannel.send(embed=embed)
        #отправка пользователя сообщение о разбане
        if ctx.guild.name == "SCT - Group [RU]":
            await user.send(f'С вас была снята блокировка на сервере: {ctx.guild.name}, добро пожаловать!')
            await user.send('https://discord.gg/TabRqnpwD6')
            return

        if ctx.guild.name == 'Сервер timaerm':
            await user.send(f'С вас была снята блокировка на сервере: {ctx.guild.name}, добро пожаловать!')
            await user.send('https://discord.gg/aYzgwf5E8W')
            return

#выгнать пользователя с сервера
@bot.hybrid_command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member:discord.User, *, reason:str):
    """Выгнать пользователя."""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    #отправка сообщения пользователю
    await member.send(embed=discord.Embed(title="Вы были кикнуты", description=f"""
        К сожалению ты не проявлял активности на сервере Майнкрафт сообщества SCT Group и не прошёл проверку на актив.. 😕
        Скорее всего узнал о нас в одном из нашего наборного **[видеоролика](https://youtu.be/Ke3HqBBPxjg?si=UTfbp9YVXbkepEBs)**.. 🤔
        Ты можешь вновь вернуться на сервер нового объединённого Майнкрафт комьюнити **SCT** и оставить свою заявку на вступление в одну из трёх команд направлений.. исправляй ситуацию и вновь присоединяйся к нам!
        **[Вернуться на сервер](https://discord.com/invite/JCctZZBfRn)** ✅""", color=0x1355ed))
    #выгнать пользователя 
    await ctx.guild.kick(member, reason=reason)
    #embed для логи
    embed = discord.Embed(title="kick лог", description=f"{member.mention} был **Выгнан** пользователем: {ctx.author.mention}\n\nПричина: `{reason}`", color=0x1355ed)
    embed.add_field(name="Пользователь", value=f"{member}", inline=True)
    embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
    embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
    current_time = datetime.datetime.now()
    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
    embed.set_footer(text=current_time)
    logchannel = bot.get_channel(1289645399534993562)
    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
    await logchannel.send(embed=embed)
    #сообщение в чат, что всё прошло успешно
    await ctx.send(f"{member.mention} был **Выгнан**")

@bot.hybrid_command()
@commands.has_permissions(manage_messages=True)
async def delete_msg(ctx, number:int):
    """Удаление сообщений из чата"""
    embed_2 = discord.Embed(title="Delete message лог", description=f"{ctx.author} удалил {number} сообщений в чате: <#{ctx.channel.id}>", color=0x1355ed)
    embed_2.add_field(name="модератор", value=f"<@!{ctx.author.id}>", inline=True)
    logchannel = bot.get_channel(1289645399534993562)
    current_time = datetime.datetime.now()
    current_time = current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
    embed_2.set_footer(text=f"Delete message лог - {current_time}")
    embed_2.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png') 
    # эмбед для чата и логи  
    embed_1 = discord.Embed(
        title="Инфомационный логи",
        description=f"Будут удалено: {number} сообщений!",
        color=0x1355ed)  # цвет эмбеда
    await ctx.send(embed=embed_1, delete_after=4)
    await ctx.channel.purge(limit=number+1)
    await logchannel.send(embed=embed_2)
        
#обработка ошибок!
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        embed = discord.Embed(title="Ошибка прав.", description="У вас недостаточно прав для исполнения данной команды!", color=discord.Color.red())
        await ctx.send(embed=embed,ephemeral=True)
        return

    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Ошибка аргумента",ephemeral=True)
        return

    if isinstance(error, commands.CommandOnCooldown):
        retry_after = str(datetime.timedelta(seconds=error.retry_after)).split('.')[0]
        await ctx.send(embed=discord.Embed(title ='Время отката команды не истекло.',description=f'Команда снова будет активна через {retry_after}'))

@bot.hybrid_command()
async def bug_report(ctx,report:str):
    """Отправить баг-репорт"""
    user = await bot.fetch_user(840133157789761558) 
    await user.send(f"Баг-репорт от {ctx.author.mention}:\n{report}")
    await ctx.send(embed=discord.Embed(title="Сообщение о баге было отправленно!", description=f"Если ваше сообщение не по теме, то вам будет выданно предупреждение.\nЕсли у вас будет определённое кол-во предупреждений, то вам будет запрещенно пользоваться ботом.", color=0x1355ed))

# Обработчик события присоединения нового участника
@bot.event
async def on_member_join(member):
    try:
        hello_channel =cursor.execute(f"SELECT * FROM hello_command WHERE guild_id = {member.guild.id}").fetchone()

        if hello_channel:
            channel = bot.get_channel(int(hello_channel[0]))
            # Отправляем приветственное сообщение
            if int(hello_channel[1]) == 1165286648741896252:
                embed = discord.Embed(title="Привет новый пользователь!", description=f"<@{member.id}> чтобы вступить в нашу команду тебе нужно написать заявку в одну из наших команд:\nhttps://discord.com/channels/1165286648741896252/1201455746890604615 - команда игровой тематики\nhttps://discord.com/channels/1165286648741896252/1202547871036084265 - команда графической тематики\nhttps://discord.com/channels/1165286648741896252/1201456278082420746 - команда снимающие фильмы/сериалы\n\nПодробно можно узнать о командах с помощью команды `/help` -> `Отделы`", color=0x1355ed)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await channel.send(embed=embed)#отправка в лог канал эмбита
            elif int(hello_channel[1]) == 1226647789853741138:
                embed = discord.Embed(title="Привет новый пользователь!", description=f"Добро пожаловать в команду RoleGres <@{member.id}>. Ознакомтесь с правилами сервера и начинайте творить!", color=0x1355ed)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await channel.send(embed=embed)#отправка в лог канал эмбита
            elif int(hello_channel[1]) == 1226648302821314651:
                embed = discord.Embed(title="Привет новый пользователь!", description=f"Добро пожаловать в команду TheLivingWay <@{member.id}>. Ознакомтесь с правилами сервера и начинайте творить!", color=0x1355ed)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await channel.send(embed=embed)#отправка в лог канал эмбита
            elif int(hello_channel[1]) == 1155183184879820800:
                embed = discord.Embed(title="Привет новый пользователь!", description=f"Добро пожаловать в команду PurpleLight <@{member.id}>. Ознакомтесь с правилами сервера и начинайте творить!", color=0x1355ed)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await channel.send(embed=embed)#отправка в лог канал эмбита
        else:
            return
    except Exception as e:
        print(f'Произошла ошибка:\n{e}')

@bot.hybrid_command()
@commands.has_permissions(administrator=True)
async def warn(ctx, member: discord.Member,category:Literal['Добавить', 'Убрать','Очистить']):
    """Выдать\убрать предупреждение пользователю"""
    try:
        # Проверяем, является ли команда отправлена в серверном канале
        if not ctx.guild:
            await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
            return
        # Проверяем, является ли упомянутый пользователь ботом
        if member.bot:
            await ctx.send(embed= discord.Embed(title='Ошибка', description= "Нельзя выдавать предупреждения ботам.", color=discord.Color.red()))
            return

        # Получаем количество предупреждений пользователя на этом сервере
        cursor.execute('SELECT warns FROM warns WHERE user_id=? AND server_id=?', (member.id, ctx.guild.id))
        result = cursor.fetchone()

        logchannel = bot.get_channel(1289645399534993562)#лог канал
        if category == 'Добавить':
            if result is None:
                # Если пользователь еще не получал предупреждений, добавляем его в базу данных
                cursor.execute('INSERT INTO warns (user_id, server_id, warns) VALUES (?, ?, ?)', (member.id, ctx.guild.id, 1))
                connection.commit()
                await ctx.send(embed=discord.Embed(title='Внимение!', description =f"{member.mention} получил первое предупреждение.",color=0x1355ed))
                embed = discord.Embed(title="warn лог", description=f"{ctx.author.mention} выдал предупреждение пользователю {member.mention}", color=0x1355ed)
                embed.add_field(name="Пользователь", value=f"{member.mention}", inline=True)
                embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
                embed.add_field(name="Количество предупреждений", value=result[0]+ 1, inline=True)
                embed.add_field(name="Модератор", value=ctx.author.mention, inline=True)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                await logchannel.send(embed=embed)
                return
            else:
                # Если пользователь уже получал предупреждения, увеличиваем их количество
                warns = result[0] + 1
                cursor.execute('UPDATE warns SET warns=? WHERE user_id=? AND server_id=?', (warns, member.id, ctx.guild.id))
                connection.commit()

                # Если пользователь получил 5 предупреждения, выводим сообщение и выгоняем пользователя
                if warns == 5:
                    await logchannel.send(embed=discord.Embed(title='Внимение!',description =f"{member.mention} был выгнан за 5 предупреждения.",color=0x1355ed))
                    await member.kick(reason="5 предупреждение")
                    cursor.execute('UPDATE warns SET warns=? WHERE user_id=? AND server_id=?', (0, member.id, ctx.guild.id))
                    connection.commit()
                    embed = discord.Embed(title="warn лог", description=f"{member.mention} Был изгнан из за превышения лимита предупреждений", color=0x1355ed)
                    embed.add_field(name="Пользователь", value=f"{member.mention}", inline=True)
                    embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
                    embed.add_field(name="Количество предупреждений", value=warns, inline=True)
                    embed.add_field(name="Модератор", value=ctx.author.mention, inline=True)
                    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                    current_time = datetime.datetime.now()
                    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                    await logchannel.send(embed=embed)
                    return

                await ctx.send(embed=discord.Embed(title='Внимение!',description =f"{member.mention} получил еще одно предупреждение. Всего предупреждений: {warns}.",color=0x1355ed))
                embed = discord.Embed(title="warn лог", description=f"{ctx.author.mention} выдал предупреждение пользователю {member.mention}", color=0x1355ed)
                embed.add_field(name="Пользователь", value=f"{member.mention}", inline=True)
                embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
                embed.add_field(name="Количество предупреждений", value=warns, inline=True)
                embed.add_field(name="Модератор", value=ctx.author.mention, inline=True)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                await logchannel.send(embed=embed)
        elif category == 'Убрать':
            if result is None or result[0] == 0:
                await ctx.send(embed=discord.Embed(title='Ошибка', description =f"У пользователя <@{member.id}> нету предупреждений",color=0x1355ed))
            else:
                warns = result[0] - 1
                cursor.execute('UPDATE warns SET warns=? WHERE user_id=? AND server_id=?', (warns, member.id, ctx.guild.id))
                connection.commit()
                await ctx.send(embed=discord.Embed(title='Внимение!',description =f"У {member.mention} убрали одно предупреждение. Всего предупреждений: {warns}.",color=0x1355ed))
                embed = discord.Embed(title="warn лог", description=f"{ctx.author.mention} убрал предупреждение у пользователя {member.mention}", color=0x1355ed)
                embed.add_field(name="Пользователь", value=f"{member.mention}", inline=True)
                embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
                embed.add_field(name="Количество предупреждений", value=warns, inline=True)
                embed.add_field(name="Модератор", value=ctx.author.mention, inline=True)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                await logchannel.send(embed=embed)
        elif category == 'Очистить':
            if result is None or result[0] == 0:
                await ctx.send(embed=discord.Embed(title='Ошибка', description =f"У пользователя <@{member.id}> нету предупреждений",color=0x1355ed))
            else:
                cursor.execute('UPDATE warns SET warns=? WHERE user_id=? AND server_id=?', (0, member.id, ctx.guild.id))
                connection.commit()
                await ctx.send(embed=discord.Embed(title='Внимение!',description =f"У {member.mention} убрали все предупреждения",color=0x1355ed)) 
                embed = discord.Embed(title="warn лог", description=f"{ctx.author.mention} убрал все предупреждения у пользователя {member.mention}", color=0x1355ed)
                embed.add_field(name="Пользователь", value=f"{member.mention}", inline=True)
                embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
                embed.add_field(name="Количество предупреждений", value=0, inline=True)
                embed.add_field(name="Модератор", value=ctx.author.mention, inline=True)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                await logchannel.send(embed=embed)
    except Exception as e:
        await ctx.send(f'Ошибка:\n{e}')

@bot.hybrid_command()
async def warnlist(ctx):
    """Список участников с предупрежением"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send("Эта команда доступна только в серверных каналах.")
        return

    # Получаем все записи о пользователях, получивших предупреждения на этом сервере
    cursor.execute('SELECT user_id, warns FROM warns WHERE server_id=?', (ctx.guild.id,))
    warns = cursor.fetchall()
    has_warns = False

    # Создаем embed со списком пользователей и количеством варнов
    embed = discord.Embed(title="Список пользователей с предупреждениями", color=discord.Color.red())
    for user_id, warn_count in warns:
        member = ctx.guild.get_member(user_id)
        if warn_count !=0:
            has_warns = True
            if member:
                embed.add_field(name=f"Пользователь:", value=f"{member.mention}\nПредупреждений: {warn_count}", inline=False)
            else:
                embed.add_field(name=f"Пользователь с ID {user_id}", value=f"Предупреждений: {warn_count}", inline=False)
    if not has_warns:
        await ctx.send(embed=discord.Embed(title="Предупреждений ещё не выдано",color=0x1355ed))
    else:
        await ctx.send(embed=embed)

@bot.event
async def on_ready():
    print(f'{bot.user} подключён к дс')
    await bot.tree.sync()
    cursor.execute("""CREATE TABLE IF NOT EXISTS users (
        name TEXT,
        id INT,
        cash BIGINT,
        rep INT,
        lvl INT
    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS shop (
        role_id TEXT,
        id INT,
        cost BIGINT
    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS hello_command (
        channel_id INT,
        guild_id INT
    )""")

    cursor.execute('''CREATE TABLE IF NOT EXISTS warns (
        user_id INTEGER,
        server_id INTEGER,
        warns INTEGER,
        PRIMARY KEY (user_id, server_id))''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS maincraft_server (
        ip TEXT,
        port INT,
        server_id INT
    )''')

    for guild in bot.guilds:
        for member in guild.members:
            if cursor.execute(f'SELECT id FROM users WHERE id = {member.id} ').fetchone() is None:
                cursor.execute(f"INSERT INTO users VALUES ('{member}',{member.id},0 ,0, 1)")
            else:
                pass
    connection.commit()

    # Создаем объект Activity с указанием всех атрибутов
    activity = discord.Activity(
        # Название активности
        name="║CHILL AND PLAY║",
        # Тип активности (играет, стримит, слушает и т.д.)
        type=discord.ActivityType.listening)

    check_server.start()

    # Устанавливаем активность бота
    await bot.change_presence(activity=activity, status=discord.Status.online)

#####################################ЭКОНОМИКА######################################

#баланс участника
@bot.hybrid_command()
async def balance(ctx, member: discord.Member = None):
    """Узнать кол-во денег"""
    if member is None:
        embed = discord.Embed(description =f"""Баланс пользователя {ctx.author} состовляет {cursor.execute("SELECT cash FROM users WHERE id = {}".format(ctx.author.id)).fetchone()[0]} <:sct_coin:1234920981189886034>""", color = 0x1355ed)
        await ctx.send(embed =embed)
    else:
        embed= discord.Embed(description =f"""Баланс пользователя {member} состовляет {cursor.execute("SELECT cash FROM users WHERE id = {}".format(member.id)).fetchone()[0]} <:sct_coin:1234920981189886034>""", color = 0x1355ed)
        await ctx.send(embed =embed)

@commands.has_permissions(administrator=True)
@bot.hybrid_command()
async def award(ctx, member: discord.Member, amount:int):
    """Подарить пользователю деньги"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    if amount < 0:
        await ctx.send(embed = discord.Embed(title='Ошибка', description='Укажите сумму больше 0',color = discord.Color.red())) 
    else:  
        cursor.execute(f'UPDATE users SET cash = cash + {amount} WHERE id = {member.id}')
        connection.commit()

        await ctx.send(embed = discord.Embed(title="Деньги доставленны.", description = f'Пользователь {member} получил {amount} <:sct_coin:1234920981189886034>', color = 0x1355ed))
        
        embed = discord.Embed(title="economic лог", description=f"{ctx.author.mention} положил на счёт {member.mention} {amount} монет", color=0x1355ed)
        embed.add_field(name="Пользователь", value=f"{member}", inline=True)
        embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
        embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
        embed.add_field(name="Кол-во денег", value=f"{amount}", inline=True)

        current_time = datetime.datetime.now()
        current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

        embed.set_footer(text=current_time)
        logchannel = bot.get_channel(1289645399534993562)
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
        await logchannel.send(embed=embed)

@commands.has_permissions(administrator=True)
@bot.hybrid_command()
async def take(ctx, member: discord.Member, amount:int):
    """Забрать у пользователя деньги"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    if amount < 0:
        await ctx.send(embed = discord.Embed(title='Ошибка', description='Укажите сумму больше 0',color = discord.Color.red())) 
    else:  
        cursor.execute(f'UPDATE users SET cash = cash - {amount} WHERE id = {member.id}')
        connection.commit()

        await ctx.send(embed = discord.Embed(title="Деньги списаны.", description = f'У пользователя {member} забрали {amount} <:sct_coin:1234920981189886034>', color = 0x1355ed))

        embed = discord.Embed(title="economic лог", description=f"{ctx.author.mention} снял со счёта пользователя {member.mention} {amount} монет", color=0x1355ed)
        embed.add_field(name="Пользователь", value=f"{member}", inline=True)
        embed.add_field(name="ID пользователя", value=f"{member.id}", inline=True)
        embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
        embed.add_field(name="Кол-во денег", value=f"{amount}", inline=True)

        current_time = datetime.datetime.now()
        current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

        embed.set_footer(text=current_time)
        logchannel = bot.get_channel(1165880925054320680)
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
        await logchannel.send(embed=embed)

@bot.hybrid_command()
async def shop(ctx):
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    """Магазин всех предметов"""
    embed = discord.Embed(title ='Магазин ролей за валюту сервера',description='В данном магазине представленны роли, которые можно получить за валюту сервера.\nДеньги можно получить с помощью команды `/work` ', color = 0x1355ed)
    
    for row in cursor.execute(f'SELECT role_id, cost FROM shop WHERE id ={ctx.guild.id}'):
        if row[0] != None:
            embed.add_field(value = f"Роль: <@&{row[0]}> Цена: {row[1]} <:sct_coin:1234920981189886034>\n", name = "")
        else:
            pass
    await ctx.send(embed=embed)

@bot.hybrid_command()
async def buy(ctx, role:discord.Role):
    """Купить роль"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    try:
        if role in ctx.author.roles:
            await ctx.send(embed=discord.Embed(title='Ошибка', description='Данная роль у вас уже есть', color=discord.Color.red()))
        else:
            # Fetch the cost of the role from the shop table
            role_cost = cursor.execute(f'SELECT cost FROM shop WHERE role_id = {role.id}').fetchone()
            if role_cost is None:
                await ctx.send(embed=discord.Embed(title='Ошибка', description='Роль не найдена в магазине', color=discord.Color.red()))
                return

            # Fetch the user's cash from the users table
            user_cash = cursor.execute(f'SELECT cash FROM users WHERE id = {ctx.author.id}').fetchone()
            if user_cash is None:
                await ctx.send(embed=discord.Embed(title='Ошибка', description='Пользователь не найден', color=discord.Color.red()))
                return

            # Check if the user has enough cash to buy the role
            if role_cost[0] > user_cash[0]:
                await ctx.send(embed=discord.Embed(title='Ошибка', description='Недостаточно средств', color=discord.Color.red()))
            else:
                # Deduct the cost of the role from the user's cash
                cursor.execute(f'UPDATE users SET cash = cash - {role_cost[0]} WHERE id = {ctx.author.id}')
                # Add the role to the user
                await ctx.author.add_roles(role)
                # Commit the changes to the database
                connection.commit()
                await ctx.send(embed=discord.Embed(title='Успешно', description=f'Вы успешно купили роль {role.name}', color=discord.Color.green()))
                
                embed = discord.Embed(title="economic лог", description=f"{ctx.author.mention} купил роль <@{role.id}>", color=0x1355ed)
                embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
                embed.add_field(name="Роль", value=f"<@{role.id}>", inline=True)

                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                embed.set_footer(text=current_time)
                logchannel = bot.get_channel(1289645399534993562)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await logchannel.send(embed=embed)
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

@commands.cooldown(1, 3*60*60, commands.BucketType.user)  # Cooldown set to 3 hours
@bot.hybrid_command()
async def work(ctx):
    """Работать на заводе"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    money = random.randint(100,400)
    cursor.execute(f"UPDATE users SET cash = cash + {money} WHERE id = {ctx.author.id}")
    connection.commit()
    await ctx.send(embed=discord.Embed(title='Работа на заводе', description=f'Вы отработали на заводе и заработали {money} <:sct_coin:1234920981189886034>', color=discord.Color.green()))

@bot.hybrid_command()
async def top_list(ctx):
    """Топ людей по балансу"""
    try:
        # Получение топа пользователей
        cursor.execute("SELECT name, cash FROM users ORDER BY cash DESC LIMIT 10")
        top_users = cursor.fetchall()

        # Создание embed сообщения
        embed = discord.Embed(title="Топ людей по балансу", color=discord.Color.blue())
        for i, user in enumerate(top_users):
            embed.add_field(name=f"{i+1}. {user[0]}", value=f"Баланс: {user[1]} <:sct_coin:1234920981189886034>", inline=False)

        # Отправка embed сообщения
        await ctx.send(embed=embed) 
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')
        
###################### Информация о Сервере ##############
@bot.hybrid_command()
async def online(ctx):
    """Онлайн на сервере LodarGorn"""
    api_online = requests.get("https://api.mcsrvstat.us/2/65.21.81.212:25567").json()
    if api_online['online'] == True:
        online_max = api_online['players']['max']

        onlines = int(api_online['players']['online'])
        if onlines == 0:
            await ctx.send(embed=discord.Embed(title='Сейчас нет игроков на сервере',
                description="Технических Работ не наблюдаеться",
                color=0x1355ed))
        else:
            await ctx.send(
                embed=discord.Embed(
                    title=f"🌍 Сейчас `{onlines}` из `{online_max}` игроков на сервере.",
                    description="Технических Работ не наблюдаеться",
                    color=0x1355ed))
    else:
        await ctx.send(
        embed=discord.Embed(
            title="💔 Сервер сейчас выключен.",
            color=0x1355ed))

@bot.hybrid_command()
async def player_list(ctx):
    """Список игроков онлайн на сервере LodarGorn"""
    try:
        server_status = False
        api_online = requests.get("https://api.mcsrvstat.us/2/65.21.81.212:25567").json()
        if api_online.get('online') == True:

            online_total = api_online['players']["online"]

            online_max = api_online['players']["max"]
            if online_total != 0:

                online_list = api_online['players']["list"]

                await ctx.send(embed=discord.Embed(
                    title=f"💙 Сейчас `{str(online_total)}` из `{str(online_max)}` игроков на сервере.",
                    description="`" + str("\n".join(online_list)) + "`",color=0x1355ed))
            else:
                await ctx.send(embed=discord.Embed(title="Игроков на сервере сейчас нет.",color=0x1355ed))
        else:
            await ctx.send(embed=discord.Embed(
                title="💔 Сервер выключен.",
                color=0x1355ed)) 
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

server_status = True
@tasks.loop(minutes=1)
async def check_server():
    try:
        global server_status
        api_online = requests.get("https://api.mcsrvstat.us/2/g4.gamely.pro:25364").json()
        if api_online.get('online') == server_status:
            pass
        else:
            server_status = api_online.get('online')
            if server_status == True:
                embed = discord.Embed(title="💙 Сервер включен.",description ='Сервер снова включён! Вы снова можете заходить и играть на нашем сервере.\n**Версия:** Forge 1.20.1\n**IP**: g4.gamely.pro:25364',color=0x1355ed)
            else:
                embed = discord.Embed(title="💔 Сервер выключен.",description ='Сервер выключен. Просим извенения за неудобства. Бот напишет, когда сервер снова будет работать.',color=0x1355ed)
            channel = bot.get_channel(1224354661125980184)
            await channel.send(embed=embed,view=button_main.Server_maincraft())
    except Exception as e:
        channel = bot.get_channel(1224354661125980184)
        print(e)
######################## Прочее ##########################

HUG = ["https://media.tenor.com/moL1xOcOvgMAAAAC/hug-hugging.gif",
    "https://media.tenor.com/A-z9IYhMi9IAAAAC/dawn-of-the-witch-anime-hug.gif",
    "https://media.tenor.com/2xe_jm5Nvz4AAAAC/anime-hug.gif",
    "https://media.tenor.com/mmQyXP3JvKwAAAAC/anime-cute.gif"]

KISS = ["https://media.tenor.com/kPUoZLFmKp8AAAAC/kiss-anime.gif",
    "https://media.tenor.com/YeitcPAdSCYAAAAC/kyo-x-tohru-kiss.gif"
    "https://media.tenor.com/aQgYK-ufK7QAAAAC/shirayuki-akagami-no-shirayukihime.gif"
    "https://media.tenor.com/7P7x7JObd98AAAAC/hori-kyouko-miyamura-izumi.gif"]

BITE = ["https://media.tenor.com/NLvzTmvXT14AAAAC/anime-bite.gif",
    "https://media.tenor.com/1LtA9dSoAIQAAAAC/zero-no-tsukaima-bite.gif",
    "https://media.tenor.com/IIRVpixpcroAAAAC/mine-bite.gif",
    "https://media.tenor.com/AbekTe9VXOsAAAAC/nyanko-days-bite.gif"]

BLUCH = ['https://media.tenor.com/8ew0FRHndk4AAAAC/sasaki-to-miyano-sasaki-and-miyano.gif',
    'https://media.tenor.com/lkj1vfUtUggAAAAC/when-supernatural-battles-became-commonplace-embarrassed.gif',
    'https://media.tenor.com/Sux12DFRrdoAAAAC/rent-a-girlfriend-mizuhara.gif',
    'https://media.tenor.com/CEkiOjpsylwAAAAC/kitagawa-kitagawa-marin.gif']

BONK = ['https://media.tenor.com/iDdGxlZZfGoAAAAC/powerful-head-slap.gif',
    'https://media.tenor.com/D6Ln3UPAdKcAAAAC/bonk-anime.gif',
    'https://media.tenor.com/DiGHoKx3x8kAAAAC/atonnic-bonk.gif',
    'https://media.tenor.com/1DdT5z78WMcAAAAC/ao-haru-ride-baka.gif']

SIGMA = ['https://media.tenor.com/HnJ-a1i_Bp8AAAAC/patrick-bateman-sigma.gif',
    'https://media.tenor.com/lPcexeCDyZ8AAAAC/gentleman-giga-chad.gif',
    'https://media.tenor.com/58JYPZHgrg0AAAAC/sigma-patrick-bateman.gif',
    'https://media.tenor.com/DayaBX2yvsEAAAAC/sigma-rawnieee.gif',
    'https://media.tenor.com/wngK7umN-fAAAAAC/wrizz-monkey-monkey.gif']

@bot.hybrid_command()
async def actions(ctx,
    category: Literal['Обнять', 'Поцеловать', 'Укусить', 'Краснеть', 'Боньк','Сигма'],
    member: discord.User = None, message=None):
    """Совершить действие"""
    if category in ('Обнять'):
        if member is None:
            if message is None:
                embed = discord.Embed()
                embed.set_image(url = random.choice(HUG))
                await ctx.send(embed=embed)
            else:
                embed = discord.Embed(title="Послание", description=f"`{message}`", color= 0x1355ed )
                embed.set_image(url = random.choice(HUG))
                await ctx.send(embed=embed)
        else:
            if member.id == ctx.author.id:
                await ctx.send(embed= discord.Embed(title="Ошибка",description = 'К сожелению ты не можешь сделать действие на себя.\n  P.S: даже если ты один :(',color =discord.Color.red()),ephemeral=True)
            else:
                if message is None:
                    embed = discord.Embed(title='ОБНИМАШКИИИИ!!!', description=f'<@!{ctx.author.id}> обнял <@!{member.id}>!', color= 0x1355ed )
                    embed.set_image(url = random.choice(HUG))
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(title='ОБНИМАШКИИИИ!!!', description=f'<@!{ctx.author.id}> обнял <@!{member.id}>!', color= 0x1355ed )
                    embed.add_field(name="Послание", value=f"`{message}`", inline=True)
                    embed.set_image(url = random.choice(HUG))
                    await ctx.send(embed=embed)
    elif category in ('Поцеловать'):
        if member is None:
            if message is None:
                embed = discord.Embed()
                embed.set_image(url = random.choice(KISS))
                await ctx.send(embed=embed)
            else:
                embed = discord.Embed(title="Послание", description=f"`{message}`", color= 0x1355ed )
                embed.set_image(url = random.choice(KISS))
                await ctx.send(embed=embed)
        else:
            if member.id == ctx.author.id:
                await ctx.send(embed= discord.Embed(title="Ошибка",description = 'К сожелению ты не можешь сделать действие на себя.\n  P.S: даже если ты один :(',color =discord.Color.red()),ephemeral=True)
            else:
                if message is None:
                    embed = discord.Embed(title='ПОЦЕЛУЙЧИК!!!', description=f'<@!{ctx.author.id}> поцеловал <@!{member.id}>!', color= 0x1355ed )
                    embed.set_image(url = random.choice(KISS))
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(title='ПОЦЕЛУЙЧИК!!!', description=f'<@!{ctx.author.id}> поцеловал <@!{member.id}>!', color= 0x1355ed )
                    embed.add_field(name="Послание", value=f"`{message}`", inline=True)
                    embed.set_image(url = random.choice(KISS))
                    await ctx.send(embed=embed)
    elif category in ('Укусить'):
        if member is None:
            if message is None:
                embed = discord.Embed()
                embed.set_image(url = random.choice(BITE))
                await ctx.send(embed=embed)
            else:
                embed = discord.Embed(title="Послание", description=f"`{message}`", color= 0x1355ed )
                embed.set_image(url = random.choice(BITE))
                await ctx.send(embed=embed)
        else:
            if member.id == ctx.author.id:
                await ctx.send(embed= discord.Embed(title="Ошибка",description = 'К сожелению ты не можешь сделать действие на себя.\n  P.S: даже если ты один :(',color =discord.Color.red()),ephemeral=True)
            else:
                if message is None:
                    embed = discord.Embed(title='КУСЬ!', description=f'<@!{ctx.author.id}> укусил <@!{member.id}>!', color= 0x1355ed )
                    embed.set_image(url = random.choice(BITE))
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(title='КУСЬ!', description=f'<@!{ctx.author.id}> укусил <@!{member.id}>!', color= 0x1355ed )
                    embed.add_field(name="Послание", value=f"`{message}`", inline=True)
                    embed.set_image(url = random.choice(BITE))
                    await ctx.send(embed=embed)        
    elif category in ('Краснеть'):
        if member is None:
            if message is None:
                embed = discord.Embed(title ='ОН(А) КРАСНЕЕТ!!!')
                embed.set_image(url = random.choice(BLUCH))
                await ctx.send(embed=embed)
            else:
                embed = discord.Embed(title="Послание", description=f"`{message}`", color= 0x1355ed )
                embed.set_image(url = random.choice(BLUCH))
                await ctx.send(embed=embed)
        else:
            await ctx.send(embed=discord.Embed(title='Ошибка',description = 'Ты не можешь направить это действие.',color =discord.Color.red()),ephemeral=True)
    elif category in ('Боньк'):
        if member is None:
            if message is None:
                embed = discord.Embed(title='*БОООНЬК*', color= 0x1355ed )
                embed.set_image(url = random.choice(BONK))
                await ctx.send(embed=embed)
            else:
                embed = discord.Embed(title="Послание", description=f"`{message}`", color= 0x1355ed )
                embed.set_image(url = random.choice(BONK))
                await ctx.send(embed=embed)
        elif member.id == 840133157789761558:
            embed = discord.Embed(title="Я не ударю создателя!", color= 0x1355ed )
            await ctx.send(embed=embed)
        else:
            if member.id == ctx.author.id:
                await ctx.send(embed= discord.Embed(title="Ошибка",description = 'К сожелению ты не можешь сделать действие на себя.\n  P.S: даже если ты один :(',color =discord.Color.red()),ephemeral=True)
            else:
                if message is None:
                    embed = discord.Embed(title='*БОООНЬК*', description=f'<@!{ctx.author.id}> ударил <@!{member.id}>!', color= 0x1355ed )
                    embed.set_image(url = random.choice(BONK))
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(title='*БОООНЬК*', description=f'<@!{ctx.author.id}> ударил <@!{member.id}>!', color= 0x1355ed )
                    embed.add_field(name="Послание", value=f"`{message}`", inline=True)
                    embed.set_image(url = random.choice(BONK))
                    await ctx.send(embed=embed) 
    elif category in ('Сигма'):
        if member is None:
            if message is None:
                embed = discord.Embed(title='**ТЫ ЛЮТАЯ СИГМА**', color= 0x1355ed )
                embed.set_image(url = random.choice(SIGMA))
                await ctx.send(embed=embed)
            else:
                embed = discord.Embed(title="Сообщение сигме", description=f"`{message}`", color= 0x1355ed )
                embed.set_image(url = random.choice(SIGMA))
                await ctx.send(embed=embed)
        else:
            if member.id == ctx.author.id:
                await ctx.send(embed= discord.Embed(title="Ошибка",description = 'К сожелению ты не можешь назвать самого себя сигмой.',color =discord.Color.red()),ephemeral=True)
            else:
                if message is None:
                    embed = discord.Embed(title='**ТЫ ЛЮТАЯ СИГМА**', description=f'<@!{ctx.author.id}> назвал <@!{member.id}> сигмой!', color= 0x1355ed )
                    embed.set_image(url = random.choice(SIGMA))
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(title='**ТЫ ЛЮТАЯ СИГМА**', description=f'<@!{ctx.author.id}> назвал <@!{member.id}> сигмой!', color= 0x1355ed )
                    embed.add_field(name="Сообщение сигме", value=f"`{message}`", inline=True)
                    embed.set_image(url = random.choice(SIGMA))
                    await ctx.send(embed=embed) 

@bot.hybrid_command()
async def creator(ctx):
    """Создатель данного бота"""
    # Внутри команды, прослушивателя событий и т.д.
    embed = discord.Embed(
        title="Создатель данного бота",
        description="Всееем привет! Я разработчик данного бота и если вы хотите со мной связаться или поддержать, то ниже информация:",
        color=0x1355ed)

    embed.set_author(
        name="timaerm",
        url="https://discordapp.com/users/840133157789761558",
        icon_url="https://i.ibb.co/2nDtRF2/avatar.jpg",
    )
    embed.set_footer(
        text="Я буду и дальше улучшать бота",
        icon_url="https://i.ibb.co/2nDtRF2/avatar.jpg"
    )

    embed.set_thumbnail(url="https://i.ibb.co/2nDtRF2/avatar.jpg")
    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')


    embed.add_field(name="Связь со мной", value="💙[Discord](https://discordapp.com/users/840133157789761558)💙 🤍[Telegram](https://t.me/timaerm)🤍 ", inline=False)
    embed.add_field(name="Поддержать физически", value="🧡[Donate](https://www.donationalerts.com/r/timaerm)🧡", inline=False)
    await ctx.send(embed=embed)

@bot.hybrid_command()
async def ai_question(ctx,question:str):
    """Задать вопрос искуственному интелекту"""
    try:
        await ctx.send(embed=discord.Embed(title="Ожидание ответа.",color=0x1355ed))
        response = client_ai.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "Ты ассистент команды ютуберов SCT GROUP. У нас есть 3 напровления.\n🧡 TheLivingWay -команда аниматоров, арт дизайнеров и текстурмейкеров готовые создавать различные графические творения для своего контента.\n💜 PurpleLight - это команда в которой существуют два направления таких как Выживания и Мини игры. В данных направлениях нет такого по мы придерживаемся только одной тематики направления, всё зависит от предварительно организованных ивентов которых могут быть несколько от Контентмейкеров или Любителей.\n🤎 RoleGres - в этой команде происходят различные съемки сериалов, фильмов и элементов РП для каналов членов команды и для канала группы SCT которая тоже анонсирует свои сериалы и благодаря которым возможно вы узнали о группе."},
                {"role": "user", "content": question},])
        otvet=str(response.choices[0].message.content)
        await ctx.send(otvet)
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

#время ответа бота и загруженность компьютера
@bot.hybrid_command()
async def ping(ctx):
    """Время ответа бота и загруженность хоста"""
    # Задаём переменные
    CPU = psutil.cpu_percent()
    mem = psutil.virtual_memory()
    percentmem = int(mem.percent)

    # Создаём объект discord.Embed
    embed=discord.Embed(title="загруженность бота", color=0x0400ff)
    embed.add_field(name="CPU", value=f"{CPU}%", inline=False)
    embed.add_field(name="memory", value=f"{percentmem}%", inline=False)
    embed.add_field(name="ping", value=f"{round(bot.latency * 1000)}ms", inline=False)

    # Отправляем наш embed
    await ctx.send(embed=embed)

#версия бота и его изменения
@bot.hybrid_command()
async def version(ctx):
    """Версия бота и его изменения"""
    #ембед
    embed = discord.Embed(title="Версия бота:", 
    description=f"Сейчас бот ещё находиться на стадии alpha тестирования. \n\n Точная версия бота: Beta 1.1 \n Список изменений:", color=0x1355ed)
    embed.add_field(name="`/top_list", value=f"Топ пользователей по балансу", inline=False)
    embed.set_footer(text=f"Мы развиваемся, так и вы помогайте развивать наш общий проэкт.")
    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')#БАНЕР

    await ctx.send(embed=embed) 

#предосталвение идей для администрации
@bot.hybrid_command()
async def ideas(ctx, 
    category: Literal['Бот Sct Group', 'Напровления Sct Group','Сервер Sct group','Прочее'],#варианты аргумента
    description: str):

    """Отправить свою идею на рассмотр администрации"""

    name_author= str(ctx.author)
    description_author = str(description)
    #проверка какой аргумент выбрал пользователь
    if category in ('Бот Sct Group'):
        file_idea = open(f"ideas\{name_author}_idea.txt", "w")
        file_idea.write('Пользователь '+name_author+' предложил новую идею. \n\nКатегория: Бот Sct Group \n\nИдея: '+description_author)
        file_idea.close()

    elif category in ('Напровления Sct Group'):
        file_idea = open(f"ideas\{name_author}_idea.txt", "w")
        file_idea.write('Пользователь '+name_author+' предложил новую идею. \n\nКатегория: Напровления Sct Group \n\nИдея: '+description_author)
        file_idea.close()

    elif category in ('Сервер Sct group'):
        file_idea = open(f"ideas\{name_author}_idea.txt", "w")
        file_idea.write('Пользователь '+name_author+' предложил новую идею. \n\nКатегория: Сервер Sct group \n\nИдея: '+description_author)
        file_idea.close()

    elif category in ('Прочее'):
        file_idea = open(f"ideas\{name_author}_idea.txt", "w")
        file_idea.write('Пользователь '+name_author+' предложил новую идею. \n\nКатегория: Прочее \n\nИдея: '+description_author)
        file_idea.close()

    ideachannel = bot.get_channel(1165880925054320680)
    #отправка эмбеда и файла с идеей
    embed = discord.Embed(title="Появилась новая идея!", description=f"<@!{ctx.author.id}> предложил новую идею для нашего сервера. Фаил с идей выше", color=0x1355ed)
    embed.add_field(name="Пользователь", value=f"{ctx.author}", inline=True)
    embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

    current_time = datetime.datetime.now()
    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

    embed.set_footer(text=current_time)
    await ideachannel.send(embed=embed, file=discord.File(f"ideas\{name_author}_idea.txt"))
    await ctx.send(embed = discord.Embed(title='Ваша идея отправлена!',description = f'Ваша идея была успешно отправленна и будет рассмотренна в течении некоторого времени.'), delete_after=10)

@bot.hybrid_command()
async def private_room(ctx,category:Literal['Общение', 'Вопросы','Идеи','Прочее']):
    """Создать приватную команту"""
    try:
        # Проверяем, является ли команда отправлена в серверном канале
        if not ctx.guild:
            await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
            return
        #Создаем приватный канал с именем "private-channel"
        guild = ctx.guild
        category_channel = discord.utils.get(guild.categories, name="Приватные комнаты")
        if not category_channel:
            category_channel = await guild.create_category("Приватные комнаты")
        private_channel = await guild.create_text_channel(f"Канал {ctx.author}", category=category_channel)
        
        if category == 'Общение':
            await ctx.send(embed = discord.Embed(title='Приватный канал был создан!',description=f"Канал: {private_channel.mention} \n Доступ к каналу имеете вы и администрация.\nДобавить друзей для общения вы сможете с помощью кнопок в приватном чате."),ephemeral=True)
            
            class privat_channel_button(discord.ui.View):
                def __init__(self):
                    super().__init__(timeout=None)
                @discord.ui.button(label='Изменить навзание', style=discord.ButtonStyle.primary, custom_id='privat_channel_button:rename')
                async def rename_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Введите новое название канала:")
                    new_name = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    await private_channel.edit(name=new_name.content)
                    await interaction.followup.send(f"Канал переименован на {new_name.content}")
                    #ембед для логи
                    embed = discord.Embed(title="Изменение названия приватного канала", description=f"{ctx.author.mention} изменил название приватного канала на {new_name.content}\n", color=0x1355ed)
                    embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                    embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                    embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
                    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                    current_time = datetime.datetime.now()
                    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                    embed.set_footer(text=current_time)
                    logchannel = bot.get_channel(1289645399534993562)#лог канал
                    await logchannel.send(embed=embed)#отправка в лог канал эмбита
                            
                @discord.ui.button(label='Добавить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:add_user')
                async def add_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для добавления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=True)
                            await interaction.followup.send(f"Пользователь {user.mention} добавлен в канал.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был добавлен{ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} добавлен в канал <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:remove_user')
                async def remove_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для удаления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=None)
                            await interaction.followup.send(f"Пользователь {user.mention} исключен из канала.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был исключён {ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} был исключён из канала <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить канал', style=discord.ButtonStyle.danger, custom_id='privat_channel_button:delete_privat_channel')
                async def delete_channel_callback(self, interaction: Interaction, button: discord.ui.Button):
                    try:
                        # Создаём эмбед для логирования
                        embed = discord.Embed(title="Удаление приватного канала", description=f"{interaction.user.mention} удалил канал <#{private_channel.id}>\n", color=0x1355ed)
                        embed.add_field(name="Пользователь", value=f"{interaction.user.mention}", inline=True)
                        embed.add_field(name="ID пользователя", value=f"{interaction.user.id}", inline=True)
                        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                        current_time = datetime.datetime.now()
                        current_time = current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                        embed.set_footer(text=current_time)

                        # Получаем историю сообщений из канала и записываем их в файл
                        file_path = f'chat_history_{private_channel.id}.txt'
                        with open(file_path, 'w', encoding='utf-8') as file:
                            async for message in private_channel.history(limit=None):  # Получаем все сообщения
                                # Получаем время отправки сообщения
                                message_time = message.created_at.strftime("%Y-%m-%d %H:%M:%S")
                                file.write(f'{message_time} {message.author}: {message.content}\n')

                        # Отправляем эмбед с файлом истории в лог-канал
                        logchannel = bot.get_channel(1289645399534993562)  # Лог-канал
                        await logchannel.send(embed=embed, file=discord.File(file_path))

                        # Удаляем канал
                        await private_channel.delete()
                    except Exception as e:
                        await interaction.response.send_message(f'Произошла ошибка:\n{e}')
        
            # Устанавливаем разрешения для канала
            await private_channel.set_permissions(guild.default_role, read_messages=False)
            await private_channel.set_permissions(ctx.author, read_messages=True)
            #moderator = discord.utils.get(guild.roles, id=1250208440241098883)
            #await private_channel.set_permissions(moderator, read_messages=True)
            for role in guild.roles:
                if role.permissions.administrator:
                    await private_channel.set_permissions(role, read_messages=True)

            # Отправляем сообщение с кнопками в канал
            embed = discord.Embed(title='Ваша комната созданна!',description ='Вы можете изменять доступ к каналу, название канала или удалить данный канал через кнопки на данном сообщении.\n Все действия будут сохранены в логи.\n В данных каналах **действуют** правила сервера.\nПросим вас соблюдать правила.\nДанное сообщение будет закреплено ботом, чтобы вы могли легко вернуться', color=0x1355ed)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
            embed.set_footer(text=current_time)
            message = await private_channel.send(embed=embed, view=privat_channel_button())
            #закрепляем данное сообщение
            await message.pin()
            #отправка сообщения в логи о создании комнаты
            embed = discord.Embed(title="Создание приватного канала", description=f"Был создан канал <#{private_channel.id}> пользователем {ctx.author.mention}", color=0x1355ed)
            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
            embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
            embed.add_field(name="Категория", value=f"Общение", inline=True)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

            embed.set_footer(text=current_time)
            logchannel = bot.get_channel(1289645399534993562)#лог канал
            await logchannel.send(embed=embed)#отправка в лог канал эмбита
        
        if category == 'Вопросы':
            await ctx.send(embed = discord.Embed(title='Приватный канал был создан!',description=f"Канал: {private_channel.mention} \n Доступ к каналу имеете вы и администрация.\nНапишите ваш вопрос. В ближайшее время на него ответит администрация сервера."),ephemeral=True)
            
            class privat_channel_button(discord.ui.View):
                def __init__(self):
                    super().__init__(timeout=None)
                @discord.ui.button(label='Изменить навзание', style=discord.ButtonStyle.primary, custom_id='privat_channel_button:rename')
                async def rename_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Введите новое название канала:")
                    new_name = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    await private_channel.edit(name=new_name.content)
                    await interaction.followup.send(f"Канал переименован на {new_name.content}")
                    #ембед для логи
                    embed = discord.Embed(title="Изменение названия приватного канала", description=f"{ctx.author.mention} изменил название приватного канала на {new_name.content}\n", color=0x1355ed)
                    embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                    embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                    embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
                    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                    current_time = datetime.datetime.now()
                    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                    embed.set_footer(text=current_time)
                    logchannel = bot.get_channel(1289645399534993562)#лог канал
                    await logchannel.send(embed=embed)#отправка в лог канал эмбита
                            
                @discord.ui.button(label='Добавить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:add_user')
                async def add_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для добавления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=True)
                            await interaction.followup.send(f"Пользователь {user.mention} добавлен в канал.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был добавлен{ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} добавлен в канал <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:remove_user')
                async def remove_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для удаления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=None)
                            await interaction.followup.send(f"Пользователь {user.mention} исключен из канала.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был исключён {ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} был исключён из канала <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить канал', style=discord.ButtonStyle.danger, custom_id='privat_channel_button:delete_privat_channel')
                async def delete_channel_callback(self, interaction: Interaction, button: discord.ui.Button):
                    try:
                        # Создаём эмбед для логирования
                        embed = discord.Embed(title="Удаление приватного канала", description=f"{interaction.user.mention} удалил канал <#{private_channel.id}>\n", color=0x1355ed)
                        embed.add_field(name="Пользователь", value=f"{interaction.user.mention}", inline=True)
                        embed.add_field(name="ID пользователя", value=f"{interaction.user.id}", inline=True)
                        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                        current_time = datetime.datetime.now()
                        current_time = current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                        embed.set_footer(text=current_time)

                        # Получаем историю сообщений из канала и записываем их в файл
                        file_path = f'chat_history_{private_channel.id}.txt'
                        with open(file_path, 'w', encoding='utf-8') as file:
                            async for message in private_channel.history(limit=None):  # Получаем все сообщения
                                # Получаем время отправки сообщения
                                message_time = message.created_at.strftime("%Y-%m-%d %H:%M:%S")
                                file.write(f'{message_time} {message.author}: {message.content}\n')

                        # Отправляем эмбед с файлом истории в лог-канал
                        logchannel = bot.get_channel(1289645399534993562)  # Лог-канал
                        await logchannel.send(embed=embed, file=discord.File(file_path))

                        # Удаляем канал
                        await private_channel.delete()
                    except Exception as e:
                        await interaction.response.send_message(f'Произошла ошибка:\n{e}')
            
            # Устанавливаем разрешения для канала
            await private_channel.set_permissions(guild.default_role, read_messages=False)
            await private_channel.set_permissions(ctx.author, read_messages=True)
            #moderator = discord.utils.get(guild.roles, id=1250208440241098883)
            #await private_channel.set_permissions(moderator, read_messages=True)
            for role in guild.roles:
                if role.permissions.administrator:
                    await private_channel.set_permissions(role, read_messages=True)

            # Отправляем сообщение с кнопками в канал
            embed = discord.Embed(title='Ваша комната созданна!',description ='Вы можете изменять доступ к каналу, название канала или удалить данный канал через кнопки на данном сообщении.\n Все действия и история чата будут сохранены в логи.\n В данных каналах **действуют** правила сервера.\nПросим вас соблюдать правила.\nДанное сообщение будет закреплено ботом, чтобы вы могли легко вернуться\nПросим написать ваш вопрос. В скором времени на него ответит администрация.\n <@1185569503321538581> <@1187286229142732831> <@1165287328869253150', color=0x1355ed)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
            embed.set_footer(text=current_time)
            message = await private_channel.send(embed=embed, view=privat_channel_button())
            #закрепляем данное сообщение
            await message.pin()
            #отправка сообщения в логи о создании комнаты
            embed = discord.Embed(title="Создание приватного канала", description=f"Был создан канал <#{private_channel.id}> пользователем {ctx.author.mention}", color=0x1355ed)
            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
            embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
            embed.add_field(name="Категория", value=f"Вопросы", inline=True)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

            embed.set_footer(text=current_time)
            logchannel = bot.get_channel(1289645399534993562)#лог канал
            await logchannel.send(embed=embed)#отправка в лог канал эмбита
        
        if category == 'Идеи':
            await ctx.send(embed = discord.Embed(title='Приватный канал был создан!',description=f"Канал: {private_channel.mention} \n Доступ к каналу имеете вы и администрация.\nДобавить друзей для общения вы сможете с помощью кнопок в приватном чате."),ephemeral=True)
            
            class privat_channel_button(discord.ui.View):
                def __init__(self):
                    super().__init__(timeout=None)
                @discord.ui.button(label='Изменить навзание', style=discord.ButtonStyle.primary, custom_id='privat_channel_button:rename')
                async def rename_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Введите новое название канала:")
                    new_name = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    await private_channel.edit(name=new_name.content)
                    await interaction.followup.send(f"Канал переименован на {new_name.content}")
                    #ембед для логи
                    embed = discord.Embed(title="Изменение названия приватного канала", description=f"{ctx.author.mention} изменил название приватного канала на {new_name.content}\n", color=0x1355ed)
                    embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                    embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                    embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
                    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                    current_time = datetime.datetime.now()
                    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                    embed.set_footer(text=current_time)
                    logchannel = bot.get_channel(1289645399534993562)#лог канал
                    await logchannel.send(embed=embed)#отправка в лог канал эмбита
                            
                @discord.ui.button(label='Добавить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:add_user')
                async def add_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для добавления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=True)
                            await interaction.followup.send(f"Пользователь {user.mention} добавлен в канал.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был добавлен{ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} добавлен в канал <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:remove_user')
                async def remove_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для удаления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=None)
                            await interaction.followup.send(f"Пользователь {user.mention} исключен из канала.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был исключён {ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} был исключён из канала <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить канал', style=discord.ButtonStyle.danger, custom_id='privat_channel_button:delete_privat_channel')
                async def delete_channel_callback(self, interaction: Interaction, button: discord.ui.Button):
                    try:
                        # Создаём эмбед для логирования
                        embed = discord.Embed(title="Удаление приватного канала", description=f"{interaction.user.mention} удалил канал <#{private_channel.id}>\n", color=0x1355ed)
                        embed.add_field(name="Пользователь", value=f"{interaction.user.mention}", inline=True)
                        embed.add_field(name="ID пользователя", value=f"{interaction.user.id}", inline=True)
                        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                        current_time = datetime.datetime.now()
                        current_time = current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                        embed.set_footer(text=current_time)

                        # Получаем историю сообщений из канала и записываем их в файл
                        file_path = f'chat_history_{private_channel.id}.txt'
                        with open(file_path, 'w', encoding='utf-8') as file:
                            async for message in private_channel.history(limit=None):  # Получаем все сообщения
                                # Получаем время отправки сообщения
                                message_time = message.created_at.strftime("%Y-%m-%d %H:%M:%S")
                                file.write(f'{message_time} {message.author}: {message.content}\n')

                        # Отправляем эмбед с файлом истории в лог-канал
                        logchannel = bot.get_channel(1289645399534993562)  # Лог-канал
                        await logchannel.send(embed=embed, file=discord.File(file_path))

                        # Удаляем канал
                        await private_channel.delete()
                    except Exception as e:
                        await interaction.response.send_message(f'Произошла ошибка:\n{e}')
            # Устанавливаем разрешения для канала
            await private_channel.set_permissions(guild.default_role, read_messages=False)
            await private_channel.set_permissions(ctx.author, read_messages=True)
            #moderator = discord.utils.get(guild.roles, id=1250208440241098883)
            #await private_channel.set_permissions(moderator, read_messages=True)
            for role in guild.roles:
                if role.permissions.administrator:
                    await private_channel.set_permissions(role, read_messages=True)

            # Отправляем сообщение с кнопками в канал
            embed = discord.Embed(title='Ваша комната созданна!',description ='Вы можете изменять доступ к каналу, название канала или удалить данный канал через кнопки на данном сообщении.\n Все действия будут сохранены в логи.\n В данных каналах **действуют** правила сервера.\nПросим вас соблюдать правила.\nДанное сообщение будет закреплено ботом, чтобы вы могли легко вернуться', color=0x1355ed)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
            embed.set_footer(text=current_time)
            message = await private_channel.send(embed=embed, view=privat_channel_button())
            #закрепляем данное сообщение
            await message.pin()
            #отправка сообщения в логи о создании комнаты
            embed = discord.Embed(title="Создание приватного канала", description=f"Был создан канал <#{private_channel.id}> пользователем {ctx.author.mention}", color=0x1355ed)
            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
            embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
            embed.add_field(name="Категория", value=f"Общение", inline=True)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

            embed.set_footer(text=current_time)
            logchannel = bot.get_channel(1289645399534993562)#лог канал
            await logchannel.send(embed=embed)#отправка в лог канал эмбита
        
        if category == 'Прочее':
            await ctx.send(embed = discord.Embed(title='Приватный канал был создан!',description=f"Канал: {private_channel.mention} \n Доступ к каналу имеете вы и администрация.\nДобавить друзей для общения вы сможете с помощью кнопок в приватном чате."),ephemeral=True)
            
            class privat_channel_button(discord.ui.View):
                def __init__(self):
                    super().__init__(timeout=None)
                @discord.ui.button(label='Изменить навзание', style=discord.ButtonStyle.primary, custom_id='privat_channel_button:rename')
                async def rename_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Введите новое название канала:")
                    new_name = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    await private_channel.edit(name=new_name.content)
                    await interaction.followup.send(f"Канал переименован на {new_name.content}")
                    #ембед для логи
                    embed = discord.Embed(title="Изменение названия приватного канала", description=f"{ctx.author.mention} изменил название приватного канала на {new_name.content}\n", color=0x1355ed)
                    embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                    embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                    embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
                    embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                    current_time = datetime.datetime.now()
                    current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                    embed.set_footer(text=current_time)
                    logchannel = bot.get_channel(1289645399534993562)#лог канал
                    await logchannel.send(embed=embed)#отправка в лог канал эмбита
                            
                @discord.ui.button(label='Добавить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:add_user')
                async def add_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для добавления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=True)
                            await interaction.followup.send(f"Пользователь {user.mention} добавлен в канал.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был добавлен{ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} добавлен в канал <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить пользователя', style=discord.ButtonStyle.secondary, custom_id='privat_channel_button:remove_user')
                async def remove_user_callback(self, interaction: Interaction, button: discord.ui.Button):
                    await interaction.response.send_message("Укажите пользователя для удаления (используйте упоминание):")
                    user_mention_message = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
                    if user_mention_message.raw_mentions:  # Проверяем, что в сообщении есть упоминания
                        user_id = user_mention_message.raw_mentions[0]  # Получаем ID упомянутого пользователя
                        user = ctx.guild.get_member(user_id)  # Получаем объект пользователя по его ID
                        if user:
                            await private_channel.set_permissions(user, read_messages=None)
                            await interaction.followup.send(f"Пользователь {user.mention} исключен из канала.")
                            #ембед для логи
                            embed = discord.Embed(title="Изменение прав приватного канала", description=f"{user.mention} был исключён {ctx.author.mention}\n", color=0x1355ed)
                            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
                            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
                            embed.add_field(name=f"Пользователь",value=f"{user.mention} был исключён из канала <#{private_channel.id}>", inline=True)
                            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                            current_time = datetime.datetime.now()
                            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                            embed.set_footer(text=current_time)
                            logchannel = bot.get_channel(1289645399534993562)#лог канал
                            await logchannel.send(embed=embed)#отправка в лог канал эмбита
                        else:
                            await interaction.followup.send("Пользователь не найден.")
                    else:
                        await interaction.followup.send("В сообщении нет упоминаний пользователей.")

                @discord.ui.button(label='Удалить канал', style=discord.ButtonStyle.danger, custom_id='privat_channel_button:delete_privat_channel')
                async def delete_channel_callback(self, interaction: Interaction, button: discord.ui.Button):
                    try:
                        # Создаём эмбед для логирования
                        embed = discord.Embed(title="Удаление приватного канала", description=f"{interaction.user.mention} удалил канал <#{private_channel.id}>\n", color=0x1355ed)
                        embed.add_field(name="Пользователь", value=f"{interaction.user.mention}", inline=True)
                        embed.add_field(name="ID пользователя", value=f"{interaction.user.id}", inline=True)
                        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                        current_time = datetime.datetime.now()
                        current_time = current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
                        embed.set_footer(text=current_time)

                        # Получаем историю сообщений из канала и записываем их в файл
                        file_path = f'chat_history_{private_channel.id}.txt'
                        with open(file_path, 'w', encoding='utf-8') as file:
                            async for message in private_channel.history(limit=None):  # Получаем все сообщения
                                # Получаем время отправки сообщения
                                message_time = message.created_at.strftime("%Y-%m-%d %H:%M:%S")
                                file.write(f'{message_time} {message.author}: {message.content}\n')

                        # Отправляем эмбед с файлом истории в лог-канал
                        logchannel = bot.get_channel(1289645399534993562)  # Лог-канал
                        await logchannel.send(embed=embed, file=discord.File(file_path))

                        # Удаляем канал
                        await private_channel.delete()
                    except Exception as e:
                        await interaction.response.send_message(f'Произошла ошибка:\n{e}')
            
            # Устанавливаем разрешения для канала
            await private_channel.set_permissions(guild.default_role, read_messages=False)
            await private_channel.set_permissions(ctx.author, read_messages=True)
            #moderator = discord.utils.get(guild.roles, id=1250208440241098883)
            #await private_channel.set_permissions(moderator, read_messages=True)
            for role in guild.roles:
                if role.permissions.administrator:
                    await private_channel.set_permissions(role, read_messages=True)

            # Отправляем сообщение с кнопками в канал
            embed = discord.Embed(title='Ваша комната созданна!',description ='Вы можете изменять доступ к каналу, название канала или удалить данный канал через кнопки на данном сообщении.\n Все действия будут сохранены в логи.\n В данных каналах **действуют** правила сервера.\nПросим вас соблюдать правила.\nДанное сообщение будет закреплено ботом, чтобы вы могли легко вернуться', color=0x1355ed)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")
            embed.set_footer(text=current_time)
            message = await private_channel.send(embed=embed, view=privat_channel_button())
            #закрепляем данное сообщение
            await message.pin()
            #отправка сообщения в логи о создании комнаты
            embed = discord.Embed(title="Создание приватного канала", description=f"Был создан канал <#{private_channel.id}> пользователем {ctx.author.mention}", color=0x1355ed)
            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
            embed.add_field(name="Канал", value=f"<#{private_channel.id}>", inline=True)
            embed.add_field(name="Категория", value=f"Общение", inline=True)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

            embed.set_footer(text=current_time)
            logchannel = bot.get_channel(1289645399534993562)#лог канал
            await logchannel.send(embed=embed)#отправка в лог канал эмбита

    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

#####################НАСТРОЙКА########################################

@commands.has_permissions(administrator=True)
@bot.hybrid_command()
async def add_shop(ctx, role: discord.Role, cost:int):
    '''Добавить роль в магазин'''
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    try:
        """Добавить роль в магазин"""
        if cost < 0:
            await ctx.send(embed = discord.Embed(title='Ошибка', description='Укажите сумму больше 0',color = discord.Color.red())) 
        
        else:
            # Проверяем, существует ли роль в таблице
            cursor.execute(f"SELECT * FROM shop WHERE role_id = {role.id}")
            existing_role = cursor.fetchone()

            if existing_role:
                # Обновляем цену для существующей роли
                cursor.execute(f"UPDATE shop SET cost = {cost} WHERE role_id = {role.id}")
                await ctx.send(embed=discord.Embed(title='Роль обновлена.', description=f'Роль <@&{role.id}> обновлена и продаеться за {cost} <:sct_coin:1234920981189886034>', color=0x1355ed))

                embed = discord.Embed(title="economic лог", description=f"{ctx.author.mention} обновил цену роли <@{role.id}> ,теперь она стоит {cost} валюты", color=0x1355ed)
                embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
                embed.add_field(name="Роль", value=f"<@{role.id}>", inline=True)
                embed.add_field(name="Цена", value=f"{cost}", inline=True)

                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                embed.set_footer(text=current_time)
                logchannel = bot.get_channel(1289645399534993562)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await logchannel.send(embed=embed)
            else:
                # Добавляем новую роль в таблицу
                cursor.execute(f"INSERT INTO shop VALUES ({role.id}, {ctx.guild.id}, {cost})")
                await ctx.send(embed=discord.Embed(title='Роль добавлена.', description=f'В магазин добавлена роль <@&{role.id}> и продаеться за {cost} <:sct_coin:1234920981189886034>', color=0x1355ed))
                
                embed = discord.Embed(title="economic лог", description=f"{ctx.author.mention} добавил новую роль в магазин: <@{role.id}> за {cost} денег", color=0x1355ed)
                embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
                embed.add_field(name="Роль", value=f"<@{role.id}>", inline=True)
                embed.add_field(name="Цена", value=f"{cost}", inline=True)

                current_time = datetime.datetime.now()
                current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

                embed.set_footer(text=current_time)
                logchannel = bot.get_channel(1289645399534993562)
                embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
                await logchannel.send(embed=embed)
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

@commands.has_permissions(administrator=True)
@bot.hybrid_command()
async def remove_shop(ctx, role: discord.Role):
    """Удалить роль из магазина"""
    # Проверяем, является ли команда отправлена в серверном канале
    if not ctx.guild:
        await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
        return
    # Проверяем, существует ли роль в таблице
    cursor.execute(f'SELECT * FROM shop WHERE role_id = {role.id}')
    existing_role = cursor.fetchone()

    if existing_role:
        # Удаляем роль из таблицы
        cursor.execute(f'DELETE FROM shop WHERE role_id = {role.id}')
        connection.commit()
        await ctx.send(embed=discord.Embed(title='Роль удалена', description=f'Роль <@&{role.id}> была удалена из магазина', color=0x1355ed))
        embed = discord.Embed(title="economic лог", description=f"{ctx.author.mention} удалил роль <@{role.id}>", color=0x1355ed)
        embed.add_field(name="модератор", value=f"{ctx.author.mention}", inline=True)
        embed.add_field(name="Роль", value=f"<@{role.id}>", inline=True)
        embed.add_field(name="Цена", value=f"{cost}", inline=True)

        current_time = datetime.datetime.now()
        current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

        embed.set_footer(text=current_time)
        logchannel = bot.get_channel(1289645399534993562)
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
        await logchannel.send(embed=embed)
    else:
        # Отправляем сообщение об ошибке, если роль не найдена
        await ctx.send(embed=discord.Embed(title='Ошибка', description='Роль не найдена в магазине', color=discord.Color.red()))

@bot.hybrid_command()
@commands.has_permissions(administrator=True)
async def set_welcome_channel(ctx, channel: discord.TextChannel):
    """Установить приветственный канал"""
    try:
        # Проверяем, является ли команда отправлена в серверном канале
        if not ctx.guild:
            await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
            return
        # Проверяем, существует ли канал в таблице
        hello_channel =cursor.execute(f"SELECT * FROM hello_command WHERE guild_id = {ctx.guild.id}").fetchone()

        if hello_channel:
            # Обновляем канал для приветствия
            cursor.execute(f"UPDATE hello_command SET channel_id = {channel.id} WHERE guild_id = {guild.id}")
            await ctx.send(embed=discord.Embed(title='Приветственный канал изменён', description =f'Приветственный канал изменён на <#{channel.id}>',color=0x1355ed))
            embed = discord.Embed(title="hello_channel лог", description=f"{ctx.author.mention} изменил приветственный канал на <#{channel.id}>", color=0x1355ed)
            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
            embed.add_field(name="Канал", value=f"<#{channel.id}>", inline=True)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

            embed.set_footer(text=current_time)
            logchannel = bot.get_channel(1289645399534993562)#лог канал
            await logchannel.send(embed=embed)#отправка в лог канал эмбита
        else:
            # Добавляем канал в таблицу
            cursor.execute(f"INSERT INTO hello_command VALUES ({channel.id}, {ctx.guild.id})")
            await ctx.send(embed=discord.Embed(title='Приветственный канал изменён', description =f'Приветственный канал изменён на <#{channel.id}>',color=0x1355ed))
            embed = discord.Embed(title="hello_channel лог", description=f"{ctx.author.mention} изменил приветственный канал на <#{channel.id}>", color=0x1355ed)
            embed.add_field(name="Пользователь", value=f"{ctx.author.mention}", inline=True)
            embed.add_field(name="ID пользователя", value=f"{ctx.author.id}", inline=True)
            embed.add_field(name="Канал", value=f"<#{channel.id}>", inline=True)
            embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
            current_time = datetime.datetime.now()
            current_time=current_time.strftime("ДАТА: %Y.%m.%d ВРЕМЯ: %H:%M:%S")

            embed.set_footer(text=current_time)
            logchannel = bot.get_channel(1289645399534993562)#лог канал
            await logchannel.send(embed=embed)#отправка в лог канал эмбита
        connection.commit()
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

# Команда для отправки приветственного сообщения
@bot.hybrid_command()
@commands.has_permissions(administrator=True)
async def send_hi_msg(ctx, *, message):
    """Протестировать приветственный канал"""
    try:
        # Проверяем, является ли команда отправлена в серверном канале
        if not ctx.guild:
            await ctx.send(embed=discord.Embed(title='Ошибка', description= "Эта команда доступна только в серверных каналах.", color=discord.Color.red()))
            return
        hello_channel =cursor.execute(f"SELECT * FROM hello_command WHERE guild_id = {ctx.guild.id}").fetchone()

        if hello_channel:
            channel = bot.get_channel(int(hello_channel[0]))
            await channel.send(message)
        else:
            await ctx.send(embed=discord.Embed(title='Ошибка', description='Приветственный канал не найден', color=discord.Color.red()))
    except Exception as e:
        await ctx.send(f'Произошла ошибка:\n{e}')

@bot.hybrid_command()
@commands.has_permissions(administrator=True)
async def set_server(ctx, ip:str,port:int):
    """Установка ip сервера для команд /online /player_list"""
    cursor.execute(f"SELECT * FROM maincraft_server WHERE server_id = {ctx.guild.id}")
    ip_server = cursor.fetchone()
    if ip_server:
        cursor.execute(f'UPDATE shop SET ip = {ip} port={port} WHERE server_id = {ctx.guild.id}')
    else:
        cursor.execute('INSERT INTO maincraft_server (ip, port, server_id) VALUES (?, ?, ?)', (ip, port, ctx.guild.id))
        await ctx.send(embed=discord.Embed(title='Был поставлен IP майнкрафт сервера',description=f'Теперь IP сервера: {ip}:{port}'))
    connection.commit()

bot.run(token)
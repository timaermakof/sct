import discord

from discord.ext import tasks, commands
from discord import app_commands
from discord import Interaction, Embed
from discord.utils import get
from discord.ui import Modal, TextInput,Button, View
from typing import Literal, Union, NamedTuple

#кнопки для команды help
class help_View(discord.ui.View):
    #кнопка информации о sct группе
    @discord.ui.button(label="💫 Sct group", style=discord.ButtonStyle.primary)
    async def sct_group_button_callback(self, interaction,button):
        embed = discord.Embed(
            description = 'Группа представляет с собой комьюнити игры Майнкрафт где среди участников есть Контентмейкеры и Любители которые заинтересованы в том чтобы создавать контент как для группы SCT так и помогать создавать контент Контентмейкерам и Любителям воплощая их идеи по созданию видеороликов или проектов. Группа также имеет свои цели',
            color = 0x5555FF)
            
        embed.set_author(
            name = 'SCT GROUP',
            icon_url = 'https://i.ibb.co/NSWYsPn/Frame-17.png')

        embed.set_footer(
            text="SCT GROUP",
            icon_url='https://i.ibb.co/NSWYsPn/Frame-17.png')
        
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')
        await interaction.response.edit_message(embed=embed)
    #кнопка информации о командах sct
    @discord.ui.button(label="📚 Sct Команды", style=discord.ButtonStyle.primary)
    async def sct_departments_button_callback(self, interaction,button):
        embed = discord.Embed(
            title = 'Команды SCT group',
            color = 0x5555FF)

        embed.set_author(
            name = 'SCT GROUP',
            icon_url = 'https://i.ibb.co/NSWYsPn/Frame-17.png')

        embed.add_field(name='🧡 TheLivingWay', 
            value = 'команда аниматоров, арт дизайнеров и текстурмейкеров готовые создавать различные графические творения для своего контента. Также данная команда готова помогать другим командам и группе.\nЮтуб канал: [ссылка](https://youtube.com/@TheLivingWayTeam?si=OIFa6y0qdfF4AMQx)\nЗаявка в данную команду: https://discord.com/channels/1165286648741896252/1202547871036084265', inline = False)

        embed.add_field(name='💜 PurpleLight', 
            value = 'это команда в которой существуют два направления таких как Выживания и Мини игры. В данных направлениях нет такого по мы придерживаемся только одной тематики направления, всё зависит от предварительно организованных ивентов которых могут быть несколько от Контентмейкеров или Любителей.\nЮтуб канал: [ссылка](https://www.youtube.com/@SCTGroupRU)\nЗаявка в данную команду: https://discord.com/channels/1165286648741896252/1201455746890604615', inline = False)
        """
        embed.add_field(name='💙 ArchivalDown', 
            value = 'участники данной команды занимаются созданием контента по тематике гайдов, фактов и обзоров на чего либо для обеспечения информационного контента для комьюнити и популярности какого-то либо факта или обозреваемого материала на обзор.', inline = False)
        """
        embed.add_field(name='🤎 RoleGres', 
            value = 'в этой команде происходят различные съемки сериалов, фильмов и элементов РП для каналов членов команды и для канала группы SCT которая тоже анонсирует свои сериалы и благодаря которым возможно вы узнали о группе.\nЮтуб канал: [ссылка](https://youtube.com/@RoleGresStudio?si=vJ57yqVnAmZIB88R)\nЗаявка в данную команду: https://discord.com/channels/1165286648741896252/1201456278082420746', inline = False)
        
        embed.set_footer(
            text="SCT GROUP",
            icon_url='https://i.ibb.co/NSWYsPn/Frame-17.png')
        
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

        await interaction.response.edit_message(embed=embed,view=Otdel_View())
    #кнопка информации о командах
    @discord.ui.button(label="🛠 Команды", style=discord.ButtonStyle.primary)
    async def command_button_callback(self, interaction,button):
        try:
            embed =discord.Embed(title='Slash commands бота',description ='Тут показаны все команды в данном боте.\nПодробную информацию можно узнать с помощью кнопок снизу этого сообщения',color=0x1355ed)
            embed.add_field(name='👷‍♂️ **Административные**', value = '</help:1222163210195435634></ban:1222170531210461255></unban:1222170531210461256></kick:1222170531210461257></delete_msg:1222170531210461259></set_welcome_channel:1234186668991447161></send_hi_msg:1234186668991447162></warn:1236708625091788820></warnlist:1236708625091788821>', inline = False)
            embed.add_field(name='💹 **Экономические**', value = '</balance:1227676765808365688></award:1227676765808365689></award:1227676765808365689></take:1227676765808365690></add_shop:1227676765808365691></remove_shop:1227676765808365692></shop:1163532327184506932></buy:1227677090351157371></work:1233471101468676116></top_list:1239510051639660605>', inline = False)
            embed.add_field(name='🎮 **LodarGorn**', value = '</online:1225830558613901426></player_list:1225830558613901427>', inline = False)
            embed.add_field(name='📋 **Прочее**', value = '</actions:1226553047367421993></creator:1234396883703562300></ai_question:1235163538776002610></ping:1227275971371991111></version:1222170531210461260></ideas:1222154758647709716></private_room:1227879082214035509>', inline = False)

            await interaction.response.edit_message(embed=embed) 
        except Exception as e:
            await interaction.response.send_message(e)

#кнопки при выводе активации кнопки: "команды sct"
class Otdel_View(discord.ui.View):
    
    #кнопка информации о THELIVINGWAY
    @discord.ui.button(label="🧡 TheLivingWay", style=discord.ButtonStyle.primary)
    async def sct_THELIVINGWAY_button_callback(self, interaction,button):
        embed = discord.Embed(
            description = 'Команда **THELIVINGWAY** или же команда анимации, как можно судить по названию данный команда занимается в основном созанием анимаций, но не смотря на это здесь так же присутствуют и модельеры, текстурмейкеры и Арт-Дизайнеры.',
            color = 0xf59e2c)
        embed.set_author(
            name = 'THELIVINGWAY',
            icon_url = 'https://i.ibb.co/rdK2bSM/The-Living-Way-1.webp')

        embed.add_field(name='https://discord.com/channels/1226648302821314651/1226648303270363207', 
            value = 'Название говорит само за себя, здесь общаются люди состоящие в этой команде.', inline = False)

        embed.add_field(name='https://discord.com/channels/1226648302821314651/1227175152031371284', 
            value = 'Здесь объявляются ивенты команды.', inline = False)

        embed.add_field(name='https://discord.com/channels/1226648302821314651/1227286526602252419', 
            value = 'Чат, где можно попросить помощи с анимационным проектом, созданием модели, текстуры или арта.', inline = False)

        embed.add_field(name='https://discord.com/channels/1226648302821314651/1227174580154535946', 
            value = 'На данном форуме можно предложить идею для арта, анимации, модели или текстуры.', inline = False)

        embed.add_field(name='https://discord.com/channels/1226648302821314651/1227325741918588960', 
            value = 'На этом форуме все выкладывают материалы - видио, gif и прочее.', inline = False)

        embed.set_footer(
            text="THELIVINGWAY", #Текст в низу *подвал
            icon_url='https://i.ibb.co/rdK2bSM/The-Living-Way-1.webp')

        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

        await interaction.response.edit_message(embed=embed)
    
    #кнопка информации о PurpleLight
    @discord.ui.button(label="💜 PurpleLight", style=discord.ButtonStyle.primary)
    async def sct_PurpleLight_button_callback(self, interaction,button):
        embed = discord.Embed(
            description = '**PurpleLight** - команда нацеленный на проведение стримов или снятие видео по выживанию(с модами, аддонами, на разных версиях)',
            color = 0xcd2cf5)

        embed.set_author(
            name = 'PURPLELIGHT',
            icon_url = 'https://i.ibb.co/dpgy011/Purple-Light-1.webp')
            
        embed.add_field(name='https://discord.com/channels/1155183184879820800/1155183185311846421', 
            value = 'место для общения, обсуждения и объявление информации лидером(куратором) или владельцем', inline = False)

        embed.add_field(name='https://discord.com/channels/1155183184879820800/1227401886269964382', 
            value = 'Объявление ивентов придуманных владельцем или лидером(куратором), а также предложенных участниками', inline = False)

        embed.add_field(name='https://discord.com/channels/1155183184879820800/1227545411892281469', 
            value = 'осуществление помощи по тегам форума, такие как: монтаж, превью, другое(теги могут обновляться)', inline = False)

        embed.add_field(name='https://discord.com/channels/1155183184879820800/1200425304657764453', 
            value = "Предложение идей для видео(выживание; мини-игры), ивентов  или другому.\n\nАвтор: <@623490529790918675>", inline = False)
        embed.set_footer(
            text="PURPLELIGHT",
            icon_url='https://i.ibb.co/dpgy011/Purple-Light-1.webp')
        
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

        await interaction.response.edit_message(embed=embed)
    """
    #кнопка информации о ArchivalDown
    @discord.ui.button(label="💙 ArchivalDown", style=discord.ButtonStyle.primary)
    async def sct_ArchivalDown_button_callback(self, interaction,button):
        embed = discord.Embed(
            description = '**ArchivalDown**  - информационный команда, цель которого помочь игрокам, гайдами или фактами, а также обзорами на моды, ресурспаки и т.д.',color = 0x42ddf5)
        
        embed.set_author(
            name = 'ARCHIVALDOWN',
            icon_url = 'https://i.ibb.co/0CwDgpS/Archival-Down-1.webp')

        embed.add_field(name='https://discord.com/channels/1155183184879820800/1200996802376257626', 
            value = 'Место для общения, обсуждения и объявление информации лидером(куратором) или владельцем', inline = False)
        
        embed.add_field(name='https://discord.com/channels/1155183184879820800/1200997029019652136', 
            value = 'Объявление ивентов придуманных владельцем или лидером(куратором), а также предложенных участниками', inline = False)
        
        embed.add_field(name='https://discord.com/channels/1155183184879820800/1200997062100131840', 
            value = 'Осуществление помощи для поиска: модов, ресурспаков, датапаков; гайдов/фактов; мистики', inline = False)
        
        embed.add_field(name='https://discord.com/channels/1155183184879820800/1200997178949242910', 
            value = "Предложение идей для модов(и другого рода дополнительного контента); интересных фактов; полезных гайдов и мистики.\n\nАвтор: <@623490529790918675>", inline = False)
        embed.set_footer(
            text="ARCHIVALDOWN",
            icon_url='https://i.ibb.co/0CwDgpS/Archival-Down-1.webp')

        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

        await interaction.response.send_message(embed=embed)
    """

    #кнопка информации о RoleGres
    @discord.ui.button(label="🤎 RoleGres", style=discord.ButtonStyle.primary)
    async def sct_RoleGres_button_callback(self, interaction,button):
        embed = discord.Embed(
            description = '**RoleGres**  - команда фильмов/сериалов, в котором каждый желающий может проявить себя в той или иной форме: начиная от акётра/актёра озвучки, заканчивая придумыванием идеи и дальнейшее её развитие',
            color = 0xf5f2f2)

        embed.set_author(
            name = 'ROLEGRES',
            icon_url = 'https://i.ibb.co/RhzN3Xh/Role-Gres-1.webp')

        embed.add_field(name='https://discord.com/channels/1226647789853741138/1226647790634012694', 
            value = 'Место для общения, обсуждения и объявление информации лидером(куратором) или владельцем', inline = False)

        embed.add_field(name='https://discord.com/channels/1226647789853741138/1226792988068286464', 
            value = 'Объявление ивентов придуманных владельцем или лидером(куратором), а также предложенных участниками', inline = False)

        embed.add_field(name='https://discord.com/channels/1226647789853741138/1227325591293001778', 
            value = 'осуществление помощи: написания сценария, съёмки или придумывания идеи', inline = False)

        embed.add_field(name='https://discord.com/channels/1226647789853741138/1226790489768988763', 
            value = 'Предложение идей для сценария, проекта, актёра  или другого', inline = False)

        embed.set_footer(
            text="ROLEGRES",
            icon_url='https://i.ibb.co/RhzN3Xh/Role-Gres-1.webp')
        
        embed.set_image(url='https://i.ibb.co/bW6tcjd/Frame-17-2.png')

        await interaction.response.edit_message(embed=embed)

class Server_maincraft(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="📚 Сборка", style=discord.ButtonStyle.secondary)
    async def command_button_callback(self, interaction,button):
        embed =discord.Embed(title='Сборка для Сервера',description ='https://drive.google.com/file/d/1IOTTDWmWiSk_ariDVmvRsalDKv5boCaI/view?usp=sharing',color=0x1355ed)

        await interaction.response.send_message(embed=embed,ephemeral=True)

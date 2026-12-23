import discord
from discord.ext import commands, tasks
from datetime import datetime, date, time
from zoneinfo import ZoneInfo

from config import GENERAL_CHANNEL_ID, PAOLINE_ID, OWNER_ID

TZ = ZoneInfo("Europe/Paris")
SURPRISE_URL = "http://192.168.1.14:3000"

# (month, day, hour, minute, kind) -> every year
YEARLY_SCHEDULE = [(12, 26, 10, 30, "paoline"), (1, 10, 10, 30, "owner")]
# (date, hour, minute, kind) -> one shot (test)
ONE_SHOT_SCHEDULE = [(date(2026, 12, 26), 10, 00, "paoline")]

LOOP_TIMES = sorted({time(e[-3], e[-2], tzinfo=TZ) for e in YEARLY_SCHEDULE + ONE_SHOT_SCHEDULE})


def kinds_to_send(now: datetime) -> list[str]:
    kinds = []
    for month, day, h, m, kind in YEARLY_SCHEDULE:
        if (now.month, now.day, now.hour, now.minute) == (month, day, h, m):
            kinds.append(kind)
    for d, h, m, kind in ONE_SHOT_SCHEDULE:
        if (now.date(), now.hour, now.minute) == (d, h, m):
            kinds.append(kind)
    return kinds


def mention(user_id: int, fallback: str) -> str:
    return f"<@{user_id}>" if user_id else fallback


def paoline_message() -> dict:
    embed = discord.Embed(
        title="🎂 MOUUUU ! Joyeux anniversaire Paoline ! 🎉",
        description=(
            "MOUUUU MOUUUU ! 🐱\n\n"
            "J'ai une **surprise d'anniversaire** pour toi !\n\n"
            "💻 Prends un **PC**, 🔊 **active le son**, et va sur ce lien :\n"
            f"**[Ta surprise]({SURPRISE_URL})**\n"
            f"{SURPRISE_URL}\n\n"
            "MOUUUU ! ❤️"
        ),
        url=SURPRISE_URL,
        color=discord.Color.magenta(),
    )
    embed.set_footer(text="MOUUUU 🐾")
    return {"content": f"{mention(PAOLINE_ID, '@Paoline')} MOUUUU ! 🎂", "embed": embed}


def owner_message() -> dict:
    embed = discord.Embed(
        title="🎂 MOUUUU ! Joyeux anniversaire ! 🎉",
        description=(
            "MOUUUU MOUUUU ! 🐱\n\n"
            "C'est ton chat qui te souhaite un très joyeux anniversaire !\n\n"
            "MOUUUU ! ❤️"
        ),
        color=discord.Color.magenta(),
    )
    embed.set_footer(text="MOUUUU 🐾")
    return {"content": f"{mention(OWNER_ID, '')} MOUUUU ! 🎂".strip(), "embed": embed}


MESSAGES = {"paoline": paoline_message, "owner": owner_message}


class Birthday(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.birthday_message.start()

    def cog_unload(self):
        self.birthday_message.cancel()

    @tasks.loop(time=LOOP_TIMES)
    async def birthday_message(self):
        now = datetime.now(TZ)
        print(f"->Birthday check at {now}")
        kinds = kinds_to_send(now)
        if not kinds:
            return

        channel = self.bot.get_channel(GENERAL_CHANNEL_ID)
        if channel is None:
            try:
                channel = await self.bot.fetch_channel(GENERAL_CHANNEL_ID)
            except discord.HTTPException as error:
                print(f"Impossible de récupérer le salon général : {error}")
                return

        for kind in kinds:
            try:
                await channel.send(
                    **MESSAGES[kind](),
                    allowed_mentions=discord.AllowedMentions(users=True),
                )
                print(f"Message d'anniversaire envoyé ({kind})")
            except discord.HTTPException as error:
                print(f"Erreur discord lors de l'envoi de l'anniversaire ({kind}) : {error}")

    @birthday_message.before_loop
    async def before_birthday_message(self):
        await self.bot.wait_until_ready()


async def setup(bot: commands.Bot):
    print("setup birthday appelé")
    await bot.add_cog(Birthday(bot))
    print(f"Anniversaire programmé : annuel {YEARLY_SCHEDULE}, test {ONE_SHOT_SCHEDULE}, heures {[t.strftime('%H:%M') for t in LOOP_TIMES]}")

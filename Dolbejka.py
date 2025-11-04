import os
from dotenv import load_dotenv
from telegram import (
    Update,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

# --- Загрузка токена ---
load_dotenv(encoding="utf-8")
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("❌ Не найден BOT_TOKEN в .env файле!")

# --- Глобальные данные турнира ---
teams = []
matches_played = 0
played_pairs = set()
state = "setup"
last_match_result = None  # (winner_index, loser_index)
match_history = []

players_list = [
    "ДядяСаша", "Кобра", "Фишер", "Виталик", "Серго", "ДаняПаневин",
    "Макарик", "Чак", "ДимонШмарай", "СаняБугорок", "Трапеза",
    "ИльяЛинник", "АртемЦ", "ИльяЛенсиков", "Кузя", "Себ",
    "Кавасаки", "Шершень", "Бондарук"
]

async def show_player_buttons(destination, context):
    available = context.user_data.get("available_players", [])
    if not available:
        await destination.reply_text("Нет доступных игроков для выбора.")
        return

    keyboard = [
        [InlineKeyboardButton(name, callback_data=f"add_player:{name}")]
        for name in available
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await destination.reply_text("👥 Выбери игрока для текущей команды:", reply_markup=reply_markup)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global state, teams, played_pairs, matches_played, last_match_result
    state = "setup"
    teams.clear()
    played_pairs.clear()
    matches_played = 0
    last_match_result = None

    context.application.bot_data["players_list"] = players_list
    context.application.bot_data["assigned_players"] = set()

    context.user_data["available_players"] = players_list.copy()
    context.user_data["current_team"] = []

    await update.message.reply_text("👋 Привет! Начнём собирать команды.")
    await show_player_buttons(update.message, context)

# Остальной код опущен для краткости — это твоя финальная версия

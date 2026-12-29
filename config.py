# API Keys
OTP_INDIA_API_KEY = "c7eb1d1c86327105b1e3fb7855d27f64c74609da9762f14f"
FOUR_SIM_API_KEY = "b35000de7ade8dcda3a636d143e86d41"
OTPDOCTOR_API_KEY = "5eafbeace4a141102bc4640a333e3c55"
TEMPOTP_API_KEY = "bef6c0470508e2ab3377ebca62129d0e"
TEMPORASMS_API_KEY = "ad74bdcf858b8324973ea4a0f03504067877"

# SpyEye
BASE_URL = "https://spyeyeloots4.online/up_yonoV3/"
SPYEYE_API_KEY = "TBRRITESH6E35G"

# License (Safety ke liye rakha hai agar code import kare)

# Timers
MAIN_GAME_WAIT = 130
SUBGAME_FOREGROUND_WAIT = 40
NEXT_GAME_DELAY = 3

BACKGROUND_TIMEOUT_4SIM = 900
BACKGROUND_TIMEOUT_OTPDOCTOR = 1200
BACKGROUND_TIMEOUT_TEMPOTP = 900
BACKGROUND_TIMEOUT_TEMPORASMS = 900
BACKGROUND_TIMEOUT_OTPINDIA = 900

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

# Games map...
GAME_MAP = {
    "567slots": {"api": "567_Slot", "ui": "567slots"},
    "MBMBet": {"api": "mbm_bet", "ui": "MBMBet"},
    "Bingo": {"api": "bingo_101", "ui": "Bingo"},
    "IndSlots": {"api": "ind_slots", "ui": "IndSlots"},
    "HiRummy": {"api": "hi_rummy", "ui": "HiRummy"},
    "Maha": {"api": "maha_games", "ui": "Maha"},
    "YonoVip": {"api": "yono_vip", "ui": "YonoVip"},
    "789Jackpots": {"api": "789_jackpot", "ui": "789Jackpots"},
    "INDRummy": {"api": "ind_rummy", "ui": "INDRummy"},
    "YonoGames": {"api": "yono_games", "ui": "YonoGames"},
    "SpinCrush": {"api": "spin_crush", "ui": "SpinCrush"},
    "YonoSlots": {"api": "yono_slots", "ui": "YonoSlots"},
    "GoGoRummy": {"api": "gogo_rummy", "ui": "GoGoRummy"},
    "INDclub": {"api": "ind_club", "ui": "INDclub"},
    "YonoArcade": {"api": "yono_arcade", "ui": "YonoArcade"},
    "Rummy91": {"api": "rummy_91", "ui": "Rummy91"},
    "RummyLudo": {"api": "rummy_ludo", "ui": "RummyLudo"},
    "YonoRummy": {"api": "yono_rummy", "ui": "YonoRummy"},
    "ShareSlots": {"api": "share_slots", "ui": "ShareSlots"},
    "YesSpin": {"api": "yes_spin", "ui": "YesSpin"},
    "GoldRummy": {"api": "gold_rummy", "ui": "GoldRummy"},
    "TopRummy": {"api": "top_rummy", "ui": "TopRummy"},
    "JoyRummy": {"api": "joy_rummy", "ui": "JoyRummy"},
    "RummyZip": {"api": "rummy_zip", "ui": "RummyZip"},
    "RummyRumble": {"api": "rumble_rummy", "ui": "RummyRumble"},
    "SpinRummy": {"api": "spin_rummy", "ui": "SpinRummy"},
    "Spin101": {"api": "spin_101", "ui": "Spin101"},
    "SagaSlots": {"api": "saga_slots", "ui": "SagaSlots"},
    "LoveRummy": {"api": "love_rummy", "ui": "LoveRummy"},
    "SpinWinner": {"api": "spin_winner", "ui": "SpinWinner"},
    "JaiHo777": {"api": "jaiho_777", "ui": "JaiHo777"},
    "JeetSpin": {"api": "jeet_spin", "ui": "JeetSpin"},
    "SpinGold": {"api": "spin_gold", "ui": "SpinGold"},
    "JaiHoSpin": {"api": "jaiho_spin", "ui": "JaiHoSpin"},
    "Hindi777": {"api": "hindi_777", "ui": "Hindi777"},
    "JaiHoRummy": {"api": "jaiho_rummy", "ui": "JaiHoRummy"},
    "Rummy888": {"api": "rummy_888", "ui": "Rummy888"},
    "OKRummy": {"api": "ok_rummy", "ui": "OKRummy"},
    "Rummy77": {"api": "rummy_77", "ui": "Rummy77"},
    "JaiHo91": {"api": "jaiho_91", "ui": "JaiHo91"},
    "SpinDost": {"api": "spin_dost", "ui": "SpinDost"},
    "SlotsWinner": {"api": "slots_winner", "ui": "SlotsWinner"},
    "Spin777": {"api": "spin_777", "ui": "Spin777"},
    "AppRummy": {"api": "app_rummy", "ui": "AppRummy"},
}

API_TO_UI = {v["api"].lower(): v["ui"] for v in GAME_MAP.values()}

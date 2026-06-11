from config import ADMINS
import state


# =========================
# admin check
# =========================
def is_admin(user_id):
    return str(user_id) in [str(x) for x in ADMINS]


# =========================
# commands
# =========================
def handle_command(text, sender_guid):

    text = text.strip()

    # =====================
    # public commands (همه)
    # =====================

    if text == "/help":
        return """
دستورات:

/help
/ping
/ai on
/ai off
/setprompt متن
"""

    if text == "/ping":
        return "pong 🏓"


    # =====================
    # admin only check
    # =====================

    if not is_admin(sender_guid):
        return "شما ادمین نیستید."


    # =====================
    # AI ON
    # =====================
    if text == "/ai on":
        state.AI_ENABLED = True
        return "AI روشن شد ✅"


    # =====================
    # AI OFF
    # =====================
    if text == "/ai off":
        state.AI_ENABLED = False
        return "AI خاموش شد ❌"


    # =====================
    # set prompt
    # =====================
    if text.startswith("/setprompt"):

        prompt = text.replace("/setprompt", "").strip()

        if not prompt:
            return "متن پرامپت را وارد کن."

        state.PERSONALITY = prompt
        return "شخصیت جدید ذخیره شد ✅"


    return None
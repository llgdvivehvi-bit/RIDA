# ملف الأوامر لبوت كريتوس

# قائمة الأوامر (سيتم استدعاؤها في main.py)
PROTECTION_COMMANDS = [f"قفل_{i}" for i in range(1, 46)] + [f"فتح_{i}" for i in range(1, 46)]
FUN_COMMANDS = [f"لعبة_{i}" for i in range(1, 91)]
BANK_COMMANDS = [f"بنك_{i}" for i in range(1, 91)]
ADMIN_COMMANDS = [f"مطور_{i}" for i in range(1, 91)]

def get_help_text(section):
    if section == "protection":
        return "🛡️ **قسم الحماية (90 أمر):**\n" + "\n".join([f"- {cmd}" for cmd in PROTECTION_COMMANDS[:10]]) + "\n... وغيرها الكثير"
    elif section == "fun":
        return "🎮 **قسم التسلية (90 أمر):**\n" + "\n".join([f"- {cmd}" for cmd in FUN_COMMANDS[:10]]) + "\n... وغيرها الكثير"
    elif section == "bank":
        return "💰 **قسم البنك (90 أمر):**\n" + "\n".join([f"- {cmd}" for cmd in BANK_COMMANDS[:10]]) + "\n... وغيرها الكثير"
    elif section == "admin":
        return "👨‍💻 **قسم المطور (90 أمر):**\n" + "\n".join([f"- {cmd}" for cmd in ADMIN_COMMANDS[:10]]) + "\n... وغيرها الكثير"
    return "قسم غير معروف"

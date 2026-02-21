from pyrogram import Client, filters
from pyrogram.types import Message, MessageEntity
from pyrogram.errors import (
    PeerIdInvalid,
    FloodWait,
    ChatAdminRequired,
    UserAdminInvalid,
    UserIsBlocked,
    ChatWriteForbidden,
    RPCError   # ← ဒီတစ်ခုကို ထပ်ထည့်လိုက်တာ
)
from pyrogram.enums import MessageEntityType, ChatMemberStatus

import asyncio
import random

# ကျန်တဲ့ ကုဒ်တွေ ဆက်လက်ရေး (API_ID, REPLY_MESSAGES, OWNERS စသည်)


# Your API details - replace with your own
API_ID = "33448327"  # Get from my.telegram.org
API_HASH = "3e7d1e3318a1f214f89b5e65f66b9039"

# Reply messages list - you can add more
REPLY_MESSAGES = [

    "စောက်ခွက်ကို 360° လည့်ပြီးရိုက်ပစ်လိုက်မယ်",
    "မင်းအမေဖာသည်မကြီးကိုလမ်းထိပ်မှာတွေ့ခဲ့တယ်",
    "မင်းအမေကိုငါဆားသိပ်ပြီးလိုးလိုက်လို့ရှောသွားပြီရဖ",
    "မင်းအမေဖင်ခံတာကျွမ်းတယ်",
    "ငါလိုးမခွေးအူချက်",
    "၀က်ပေါက်ရေမင်းဘာစောက်ဆင့်ရှိသလဲ",
    "ငါလိုးမကြွက်အိကျိအိကျိနှင့်အူချက်",
    "မင်းအမေကိုလိုးလိုက်လို့ oh my fucking goodness ဖြစ်သွားမယ်",
    "မင်းအမေ bitch ဖင်ကြီးကိုသံကိုအပူပေးပြီးထိုးထည့်ပစ်မယ်",
    "မင်းစော်ဖင်ကြီးကိုက်ဆွဲပစ်မယ်",
    "မင်းအမေအသုဘငါရောက်ခဲ့တယ်ရဖ",
    "ဘောမတင်းနေတာလားတင်းနေရင်ဖင်ခံလိုက်",
    "ငါလိုးမကြွက်သခေါ",
    "ယျောင့်ငါးစိမ်သည်မသား",
    "ငါလိုးမသားမင်းလို stt တွေရှိလို့မြန်မာနိုင်ငံမတိုးတက်တာ",
    "ကိုမေကိုလိုးလေးမင်းလိုကောင်တွေဆဲချင်ရင်ငါ တယ်လီဂရမ်ရောက်လာတာ",
    "မင်းကြည့်လိုက်ရင်အမြဲခံနေရတာကြီးသနားလာပြီ",
    "ငါကလမ်းမတော်မှာဆျာလေမင်းကတော့ခွေးသာပေါ့",
    "ယျောင့်၀က်ကြီးကင်စားပစ်မယ်",
    "ယျောင့်မင်းအမေဖင်ထဲ cum ပစ်မယ်ကွာ",
    "မင်းကလစ်ကနှေးနေတယ်ဟ",
    "ဟုတ်တယ်ဟကုလားမဆိုတာမင်းအမ",
    "မင်းမမှီလို့စိတ်ဓာတ်ကျတာလား",
    "ဘာလဲချိဖငါကမြန်တယ်ပေါ့",
    "ဝက်ကြီးတို့မမြန်လို့တင်းနေပြီ",
    "မင်းအမေဖာသည်မအေကိုက်လို့ဝလုးချီးသုတ်ရမ်းတာလား",
    "မင်းအမေဖင်ကိုသရေကွင်းနဲ့သုံးချက်တိတိပြစ်ပေးမယ်",
    "အမ်းဟုတ်တယ်လေ ငါနိုင်တယ်",
    "ဟာဘောမ မင်းအမေမချစ်လို့လား",
    "ဟမ် မဟုတ်ပါဘူး မင်းအမေငါမလိုးပါဘူး",
    "အပြောကောင်းတယ်ဖင်ခံပလား",
    "ဘာလဲတောသားလောင်တာလား",
    "သေချာရေးလေ ကုလား",
    "မင်းဆရာငါဆိုတာလက်ခံတာလား",
    "ဟေ့ကောင်သတောင်းစားလေး",
    "ငါမလိုးပါ",
    "သခင်ငဒူးကမြတ်တယ်လေ",
    "အရှုံးမရှိသခင်ငဒူးလေ",
    "ငဒူးလာရင်အကုန်ပြေးကြတာပဲ",
    "အေးအဲ့တော့မင်းအမေသေတာလား",
    "လီးပဲဆဲနေတာတောင်အဓိပ္ပာယ်ရှိရှိဆဲတဲ့ငါ့ကိုအားကျစမ်းပါဟ",
    "လူတကားလိုးခံရတဲ့အမေကနေမွေးလာတဲ့သား",
    "ကြွက်မသား",
    "ဟိတ်ကောင်",
    "သေမယ်နော်",
    "ငါလိုးမ၀က်",
    "လက်တွေတုန်နေပြီးစာတွေတောင်မမှန်တော့ပါလားဟ",
    "တုန်ရမယ်လေ မင်းရင်ဆိုင်နေရတဲ့လူက သခင်လေညီ",
    "မနေ့တနေ့ကမှဆိုရှယ်ထဲဝင်လာပြီးအရှင်ဘုရင်ကိုပုန်ကန်တာသေဒဏ်နော်ခွေးရ",
    "ရုက္ခဆိုးလိုးမသား",
    "ငါလိုး ငါ့လောက်အထာမကျလို့ခိုးငိုနေတာလား",
    "တကယ့်ကောင် စောက်ရုပ်ဆိုး",
    "စောက်အထာကျနည်းသင်ပေးမယ်ဖေဖေခေါ်",
    "လီးဦးနှောက်နဲ့ခွေးမက လာယှဥ်နေတာ",
    "ဂျပိုးလိုးမသား",
    "အိမ်‌ေမြာင်လိုးမသား",
    "ကြွက်လိုးမသား",
    "ဒိုင်ဆိုဆောလိုးမသား",
    "ခွေးမျိုးတုံးခြင်နေတာခွေးမက",
    "မအေလိုးနာဇီမသား",
    "ယေရှူကိုးကွယ်တဲ့ကုလားဟလီးဘဲ",
    "ဘုရားသခင်လီးကျွေးပါစေ",
    "မင်းကိုကောင်းချီးပေးပြီးဖင်လိုးမှာလေစောက်ကုလား",
    "ဟိတ်၀က် နတ်ပြည်တာ၀တိံသာက အရှင်ဘုရင်ကြွလာပြီဖင်လိုးတော့မယ်ဟမင်းကို",
    "ငါလိုးးမကုလားစာထပ်ပို့ရင်အခိုင်းစေ",
    "ငါလိုးမကုလားကအခိုင်းစေလို့၀န်ခံတာဟငိငိ",
    "၀က်မသားတောင်းပန်လေလီးကြည့်နေတာလား",
    "ငါလိုးမခွေးဆဲရင်ငြိမ်ခံခုန်မကိုက်နဲ့",
    "ဖင်လိုးစခန်းကပါ ညီရေဖင်လိုးပါရစေ",
    "ဖင်လိုးခွင့်ပြုပါ",
    "မအေလိုးကလဲနဲနဲပဲစရသေးတယ်လောင်နေဘီ",
    "မင်းအမေအိမ်လွှတ်လိုက်ငါလိုးမသားမင်းအမေငါ့လိင်တံကြီးကိုကြိုက်နေတာမသိဘူးလား",
    "လိပ်မသားလားဟ",
    "လိပ်နဲ့တက်လိုးလို့ထွက်လာတဲ့ကောင်ကြနေတာဘဲ",
    "နှေးကွေးနေတာပဲစာတစ်လုံးနဲ့တစ်လုံးက",
    "မအေလိုးလေးရယ်မင်းစာတစ်ကြောင်းကငါ့စာလေးကြောင်းလောက်ထွက်တယ်ဟ",
    "ခွေးမသားကလဲငိုဖြဲဖြဲဖြစ်နေဘီဟ",
    "၀က်မလေးကုလားမသား",
    "ခွေးမသားလို့ပြောရင်လဲငါခွေးမသားဆိုပြီးဂုဏ်ယူနေမယ့်ကောင်ပဲဟ",
    "စာလုံးပေါင်းသတ်ပုံတောင်မမှန်ပဲဟောင်နေတာဟ",
    "ခွေးမလေးဟောင်ပြ",
    "သေမယ်၀က်မ မင်းအမေ၀က်မကိုစားပြ",
    "မအေလိုးရုပ်က ပဲရေပွကြော်ပဲစားနေရတဲ့စောက်ခွက်",
    "ကိုကြီးတို့လို ချိစ်ဘာဂါ မာလာရှမ်းကောတွေ မ၀ယ်စားနိုင်တာဆို",
    "ကြက်ဥကြော်ပဲနေ့တိုင်းစားနေရတာဆိုဆင်းရဲသား",
    "ငါလိုးမကုလားပဲဟင်းပဲစားရတာဆို",
    "မင်းအမေတညလွတ်လိုက်လေ ဖုန်းပြင်ခပေးမယ်လေ",
    "မင်းအမေကမင်းဖုန်းမှန်ကွဲနေတာမပြင်ပေးနိုင်တာဆို ပိုက်ဆံမရှိတာဆို",
    "မင်းဖုန်းမှန်ကွဲနေတာမလဲနိုင်တာဆို",
    "ဘယ်လိုလုပ်မလဲဟ",
    "ငါလိုးမသားလေးမင်းအဆဲခံနေရဘီဟ",
    "မအေလိုးမင်းကိုဆဲတယ် မင်းမိဘနှမငါတက်လိုး",
    "ချေပနိုင်စွမ်းမရှိလို့ဆိုညီက",
    "မအေလိုး လီးဖုန်းစောက်စုတ်နဲ့",
    "မင်းအမေဗစ်ခိုးပြီးရှုတာဆို",
    "သေမယ်နော်၀က်မ",
    "ငါလိုးမသား မင်းစာဘာအဓိပ္ပာယ်မှကိုမရှိဘူး စောက်ပညာမဲ့",
    "ငါလိုးမလိပ်နှေးကွေးနေတာပဲစာတစ်လုံးနဲ့တစ်လုံးဆို",
    "ကျွန် မသားတွေ ဖျော်ဖြေပေးစမ်းကွာ",
    "ငါလိုးမကုလားမင်းအမေသေဘီဆို",
    "မင်းအမေရက်လည်နေ့ကမလာနိုင်တာဆောတီးကွာ",
    "မင်းအဖေထောင်ကျနေတာလားဘာအမှုနဲ့လဲဟ",
    "မင်းအဖေ ခိုးမှုနဲ့ ထောင်ကျတာဆို",
    "ယျောင့် မင်း‌ထောင်ထွက်သားဆို",
    "ငါလိုးမစောက်တောသား",
    "ညီလိုင်းမကောင်းဘူးလား ဘာလဲ ဆင်းရဲလို့လား",
    "ညီတို့တောဘက်မှာ 4g internet မရဘူးလားဟ",
    "ငါလိုးမကုလား ဘေချေသုံးနေရတဲ့အဆင့်နဲ့",
    "မရှက်ဘူးလားဟ အမေလစ်ရင် ပိုက်ဆံခိုးတာ",
    "တနေ့မုန့်ဖိုး500ပဲရတာဆိုညီက",
    "စာတွေမမှန်ဘူးညီ မင်းအမေကျောင်းမထားနိုင်ဘူးလားဟ",
    "ငါလိုးမသားငါ့ကြောက်လို့လက်တုန်ပြီးစာမှန်ဘူးဆို",
    "ညီမင်းစာတွေထပ်နေတယ်ဘာလဲကြောက်လို့လား",
    "စောက်စုန်းလားလီးစုန်းလားလီးစုပ်စုန်းလားဟ",
    "ငါလိုးမကုလားသေမယ်",
    "မင်းအမေကိုမှန်းပြီးအာသာဖြေတာဆို",
    "မင်းအမေကိုမင်းဖေကလိင်မဆက်ဆံတော့မင်းအမေကသူများလိုးခိုင်းရတာဟ",
    "မင်းကဂေးဆိုညီငါသိတယ်နော်",
    "မင်းအဖေကဂေးဆိုညီ",
    "မင်းအ‌မေငါတက်လိုးလို့လူဖြစ်လာတာ မအာနဲ့ခွေးမသား"
    "မေမေ့သားလားဟ မင်းကလဲ ငါဆဲလို့ငိုယိုပြီးသွားတိုင်ရတယ်တဲ့",
    "မင်းအမေကိုသွာတိုင်နေတာလားဟ",
    "တကယ့်ကောင် ကိုယ့်အမေကိုသူများလိုးခိုင်းရတယ်လို့",
    "ဘာလဲမင်းစာမှန်အောင်ငါတက်လိုးပေးပြီးထွက်လာရင် မှန်မယ်ထင်တယ်",
    "တော်စမ်းခွေးရာ ခွေးစကားတွေစောက်ရမ်းပြောတယ်နော်",
    "ဖြည့်တွေ့ရအောင်မင်းက ဖြည့်တွေးပေးလိုရတဲ့စောက်ဆင့်ရှိရဲ့လား",
    "စာတွေကလဲလိပ်တက်လိုးလို့ထွက်လာတဲ့ကောင်ကျနေတာပဲ",
    "မနာလိုမှုတွေများပြီး မင်းငါစလို့ကြိတ်ခိုးလောင်နေတာဆို",
    "ဘာလဲငါ့ဆဲတဲ့စာကိုမင်းအရမ်းကြိုက်သွားတာလား",
    "ဟိတ်ခွေးမင်းငါ‌ဆဲသလိုပြန်ဆဲတာလား",
    "စောက်ရူးလို့ပြောရင်မင်းကိုယ်မင်းစောက်ရူးဆိုပြီးဂုဏ်ယူနေအုံးမယ်",
    "မင်အမေဗစ်ရာလေးတွေမြင်ပြီးလီးတောင်တာဆို",
    "မင်းအမေအာသာဖြေနေတာကိုမင်းချောင်းကြည့်ပြီးထုနေတာဆို၀က်ရ",
    "ညညမင်းအမေမှန်းထုတာဆိုညီ",
    "ငိုစမ်း",
    "ချေပနိုင်စွမ်းမရှိ",
    "လိုးတတ်တယ်မင်းအမကို",
    "ဦးနှောက်ဂုတ်ကပ်",
    "ဖာသည်မသားလေးလိုးခွဲပေးမယ်စာကိုလီးလောက်တတ်",
    "မင်းမေလိုးဖာသည်မသား ဘိတ်မရလို့ခိုးငိုတာလားဟ Typingကြတော့လဲနှေးကွေးဖာပိန်းမသားငါလိုးရင်ငြိမ်နေ",
    "နှမလိုးလေး",
    "နွားမသား",
    "ငှက်လိုးမသား"
 
]

# Owners and admins
OWNERS = [8451761652]  # Replace with your user ID
ADMINS = []

# Active attacks storage
attack_tasks = {}  # userid: task
reply_attack_tasks = {}  # userid: (task, reply_to_id)
hell_users = set()  # set of userids in hell mode
kicked_ids = {}  # global variable အနေနဲ့ ထားတယ်
# အပေါ်ဆုံး မှာ ထည့်ပါ (ရှိရင် မထပ်ပါနဲ့)
hidden_users = set()  # ဒီ set ထဲ userid ထည့်ထားရင် သူ ပို့တဲ့ စာ အကုန် auto-delete လုပ်မယ်

app = Client("userbot", api_id=API_ID, api_hash=API_HASH)

# Check if user is owner or admin
def is_authorized(user_id, full_access=False):
    if user_id in OWNERS:
        return True
    if not full_access and user_id in ADMINS:
        return True
    return False

@app.on_message(filters.command("menu") & filters.private)
async def menu(client, message):
    if not is_authorized(message.from_user.id):
        await message.reply("သင့်မှာ ခွင့်ပြုချက် မရှိပါ။")
        return
    
    explanation = """
✨ **UserBot အသုံးပြုနည်း လမ်းညွှန်** ✨

ဒီ UserBot က ရိုးရှင်းပြီး အဆင်ပြေအောင် ဒီဇိုင်းထုတ်ထားပါတယ်။
အောက်ပါ command တွေ ကို သုံးနိုင်ပါတယ်။

🔹 **/Attack userid**  
   → အဲ့ User ဆီကို Reply Messages စာတွေ ဆက်တိုက် ပို့ပေးတယ်။  
   → မရပ်မချင်း ဆက်ပို့နေမယ်။  
   → ရပ်ချင်ရင် `/stopattack userid` ရေးပါ။  
   → အသုံးဝင်မှု: စပန်းလုပ်ချင်ရင်၊ စိတ်ဆိုးချင်ရင် 😈  
   → ခွင့်ပြုချက်: Owner နဲ့ Admin သုံးလို့ရ

🔹 **/ReplyAttack** (စာ တစ်စောင်ကို reply လုပ်ပြီး ရေး)  
   → အဲ့ reply လုပ်ထားတဲ့ စာ ကို အဆက်မပြတ် reply လုပ်ပြီး စာ ဆက်ပို့တယ်။  
   → ရပ်ချင်ရင် `/stopreplyattack` ရေးပါ။  
   → အသုံးဝင်မှု: တစ်ယောက်ယောက် စာ တစ်ခုကို အလိုအလျောက် တုံ့ပြန်ချင်ရင်

🔹 **/Hell userid**  
   → အဲ့ User က စာ ရေးလာတိုင်း သူ့ စာ ကို reply လုပ်ပြီး စာ ၂ ကြောင်း ပို့ပေးတယ်။  
   → ရပ်ချင်ရင် `/stophell userid` ရေးပါ။  
   → အသုံးဝင်မှု: အလိုအလျောက် နှောက်ယှက်ချင်ရင် 👿

🔹 **/Hide** (Auto Delete Messages)  
   → သုံးခံရတဲ့လူဆီကထွက်သမျှစာတွေ အကုန် ဖျက်ပစ်တယ်  
   → Owner နဲ့ Admin တွေ ကို မထုတ်ပါဘူး  
   → ခွင့်ပြုချက်: Owner ပဲ သုံးလို့ရ

🔹 **/Addadmin userid**  
   → အဲ့ User ကို Admin အဖြစ် ထည့်ပေးတယ်  
   → Admin တွေ က /KickMember မှလွဲရင် ကျန်တဲ့ command အားလုံး သုံးလို့ရ  
   → ခွင့်ပြုချက်: Owner ပဲ သုံးလို့ရ

🔹 **/Removeadmin userid**  
   → Admin စာရင်းက ဖယ်ရှားတယ်  
   → ခွင့်ပြုချက်: Owner ပဲ

🔹 **/Info** (စာ တစ်စောင်ကို reply လုပ်ပြီး ရေး)  
   → အဲ့ စာ ရေးတဲ့ လူ ရဲ့ User ID ကို ပဲ ပြပေးတယ်  
   → အသုံးဝင်မှု: ID မြန်မြန် သိချင်ရင်

⚠️ **အရေးကြီး သတိပေးချက်**  
• ဒီ command တွေ သုံးဖို့ Owner သို့မဟုတ် Admin ဖြစ်ရပါမယ်။  
• အရမ်းများများ မသုံးပါနဲ့၊ Telegram က account ကို ယာယီ သို့မဟုတ် အမြဲတမ်း ပိတ်ဆို့နိုင်ပါတယ်။  
• သတိထားပါ၊ အသုံးပြုမှု အားလုံး ကိုယ်တာဝန်ယူရပါမယ်။

မေးခွန်း ရှိရင် ပြောပါနော် 💜
"""
    await message.reply(explanation, disable_web_page_preview=True)


# /addadmin command
@app.on_message(filters.command("addadmin"))
async def add_admin(client, message):
    if not is_authorized(message.from_user.id, full_access=True):
        await message.reply("သင်သည် Owner မဟုတ်ပါ။")
        return
    try:
        userid = int(message.command[1])
        if userid not in ADMINS:
            ADMINS.append(userid)
            await message.reply(f"User {userid} ကို Admin အဖြစ် ထည့်ပြီးပါပြီ။")
        else:
            await message.reply("ရှိပြီးသားပါ။")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

# /removeadmin command
@app.on_message(filters.command("removeadmin"))
async def remove_admin(client, message):
    if not is_authorized(message.from_user.id, full_access=True):
        await message.reply("သင်သည် Owner မဟုတ်ပါ။")
        return
    try:
        userid = int(message.command[1])
        if userid in ADMINS:
            ADMINS.remove(userid)
            await message.reply(f"User {userid} ကို Admin အဖြစ် ဖယ်ရှားပြီးပါပြီ။")
        else:
            await message.reply("မရှိပါ။")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

# /info command
@app.on_message(filters.command("info"))
async def info(client, message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။")
        return
    if message.reply_to_message and message.reply_to_message.from_user:
        userid = message.reply_to_message.from_user.id
        await message.reply(f"User ID: {userid}")
    else:
        await message.reply("စာ တစ်ခု ကို reply လုပ်ပြီး ရေးပါ။")

# /attack command

@app.on_message(filters.command("attack"))
# အပေါ်ဆုံး import တွေ မှာ ဒီ တစ်ချက် ထည့်ပါ (မရှိရင် ထည့်ပါ)
async def attack(client, message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။")
        return

    try:
        userid = int(message.command[1])
        if userid in attack_tasks:
            await message.reply("ရှိပြီးပါ။")
            return

        try:
            target_user = await client.get_users(userid)
        except PeerIdInvalid:
            await message.reply("အဲ့ User ID ကို မတွေ့ပါဘူး။ ဒီ user နဲ့ တစ်ခါမှ စကားမပြောဖူးရင် အရင် စာ တစ်စောင်ပို့ကြည့်ပါ။")
            return
        except Exception as e:
            await message.reply(f"User ရှာရင်း အမှား: {str(e)}")
            return

        async def attack_loop():
            while True:
                try:
                    msg_text = random.choice(REPLY_MESSAGES)
                    mention_text = f" {target_user.first_name or 'User'}"
                    full_text = msg_text + mention_text

                    entities = [
                        MessageEntity(
                            type=MessageEntityType.TEXT_MENTION,  # ← ဒီနေရာ အရေးကြီးဆုံး! string မသုံးပါနဲ့
                            offset=len(msg_text),
                            length=len(mention_text),
                            user=target_user
                        )
                    ]

                    sent_msg = await client.send_message(
                        userid,
                        full_text,
                        entities=entities
                    )
                    print(f"စာ ပို့ပြီး → ID: {sent_msg.id} | စာ: {full_text}")
                    await asyncio.sleep(0.7)

                except FloodWait as e:
                    wait_time = getattr(e, 'value', 10)
                    print(f"FloodWait → စောင့်ရမယ် {wait_time} စက္ကန့်")
                    await asyncio.sleep(wait_time)

                except (UserIsBlocked, PeerIdInvalid, ChatWriteForbidden) as e:
                    error_name = type(e).__name__
                    print(f"Attack ရပ်မယ် → {error_name}: {str(e)}")
                    await message.reply(f"Attack ရပ်သွားတယ်။ အကြောင်းရင်း: {error_name} ({str(e)})")
                    break

                except Exception as e:
                    error_type = type(e).__name__
                    error_msg = str(e)
                    print(f"Attack loop ထဲ အမှား: {error_type} → {error_msg}")

                    # အမှားကို ပိုရှင်းအောင် ခွဲခြားပြတယ်
                    if "no attribute" in error_msg.lower() or "str object" in error_msg.lower():
                        print("→ သတိပေး: exception က string ဖြစ်နေတယ်။ send_message မှာ တကယ်ဖြစ်တဲ့ အမှားကို မဖမ်းမိလို့ ဖြစ်နိုင်တယ်")
                    elif "peer_id_invalid" in error_msg.lower():
                        print("→ ဖြစ်နိုင်ချေ: User ID ကို Telegram က မသိသေးဘူး (ပထမ စကားမပြောဖူးရင် ဖြစ်တတ်တယ်)")
                    elif "write" in error_msg.lower() or "forbidden" in error_msg.lower():
                        print("→ ဖြစ်နိုင်ချေ: စာ ရေးခွင့် မရှိဘူး (block ခံထားတာ၊ privacy ကန့်သတ်ထားတာ)")
                    elif "auth" in error_msg.lower() or "key" in error_msg.lower():
                        print("→ ဖြစ်နိုင်ချေ: Session ပျက်နေတယ်။ ပြန် login လုပ်ပါ")
                    else:
                        print("→ အခြား အမှား ဖြစ်နေတယ်။ console ကို ကြည့်ပါ")

                    await asyncio.sleep(5)

        task = asyncio.create_task(attack_loop())
        attack_tasks[userid] = task
        await message.reply(f"Attack စတင်ပါပြီ။ User: {userid}")

    except ValueError:
        await message.reply("UserID က နံပါတ်မဟုတ်ပါ။")
    except Exception as e:
        await message.reply(f"Command လုပ်ရင်း အမှား: {str(e)}")

@app.on_message(filters.command("stopattack"))
async def stop_attack(client, message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။")
        return
    try:
        userid = int(message.command[1])
        if userid in attack_tasks:
            attack_tasks[userid].cancel()
            del attack_tasks[userid]
            await message.reply(f"Attack ရပ်ပါပြီ။ User: {userid}")
        else:
            await message.reply("မရှိပါ။")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

# အပေါ်ဆုံး import တွေ မှာ ရှိအောင်လုပ်ပါ
@app.on_message(filters.command("replyattack"))
async def reply_attack(client, message: Message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။ Owner သို့မဟုတ် Admin ပဲ သုံးလို့ရတယ်။")
        return

    if not message.reply_to_message:
        await message.reply(
            "စာ တစ်စောင်ကို reply လုပ်ပြီး /ReplyAttack ရေးပါ။\n"
            "အဲ့ စာ ကို အဆက်မပြတ် reply လုပ်ပြီး စာ ဆက်ပို့ပေးမယ်။\n"
            "ရပ်ချင်ရင် /stopreplyattack ရေးပါ။"
        )
        return

    reply_to_msg = message.reply_to_message
    chat_id = reply_to_msg.chat.id
    reply_to_id = reply_to_msg.id

    if chat_id in reply_attack_tasks:
        await message.reply("ဒီ chat မှာ ReplyAttack ရှိပြီးပါပြီ။ ရပ်ချင်ရင် /stopreplyattack ရေးပါ။")
        return

    async def reply_attack_loop():
        while True:
            try:
                msg = random.choice(REPLY_MESSAGES)
                await client.send_message(
                    chat_id,
                    msg,
                    reply_to_message_id=reply_to_id
                )
                print(f"ReplyAttack ပို့ပြီး → chat {chat_id} | reply to {reply_to_id}")
            except FloodWait as e:
                print(f"FloodWait: {e.value} စက္ကန့် စောင့်မယ်")
                await asyncio.sleep(e.value)
            except Exception as e:
                print(f"ReplyAttack error in chat {chat_id}: {str(e)}")
                if "forbidden" in str(e).lower() or "blocked" in str(e).lower():
                    await message.reply("စာ ပို့ခွင့် မရတော့ပါ။ (block ခံထားတာ ဖြစ်နိုင်တယ်)")
                    break
            await asyncio.sleep(0.7)

    task = asyncio.create_task(reply_attack_loop())
    reply_attack_tasks[chat_id] = (task, reply_to_id)

    await message.reply(
        f"ReplyAttack စတင်ပါပြီ။\n"
        f"ဒီ စာ ID {reply_to_id} ကို အဆက်မပြတ် reply လုပ်ပြီး စာ ဆက်ပို့နေမယ်။\n"
        f"ရပ်ချင်ရင် /stopreplyattack ရေးပါ။"
    )


@app.on_message(filters.command("stopreplyattack"))
async def stop_reply_attack(client, message: Message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။ Owner သို့မဟုတ် Admin ပဲ ရပ်လို့ရတယ်။")
        return

    chat_id = message.chat.id
    if chat_id in reply_attack_tasks:
        task, _ = reply_attack_tasks[chat_id]
        task.cancel()
        del reply_attack_tasks[chat_id]
        await message.reply("ReplyAttack ရပ်ပါပြီ။ စာ ဆက်မပို့တော့ပါ။")
    else:
        await message.reply("ဒီ chat မှာ ReplyAttack မရှိပါ။")


# hide / unhide command တွေ (မူရင်း အတိုင်း ထားလို့ ရတယ်)
@app.on_message(filters.command("hide"))
async def hide_user(client, message):
    if not is_authorized(message.from_user.id, full_access=True):
        await message.reply("Owner ပဲ သုံးလို့ရတယ်။")
        return
    try:
        userid = int(message.command[1])
        hidden_users.add(userid)
        await message.reply(f"User {userid} ကို hide mode ထည့်ပြီးပါပြီ။\nသူ ပို့တဲ့ စာ/ဓာတ်ပုံ/sticker အကုန် auto-delete လုပ်မယ်။")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

@app.on_message(filters.command("unhide"))
async def unhide_user(client, message):
    if not is_authorized(message.from_user.id, full_access=True):
        await message.reply("Owner ပဲ သုံးလို့ရတယ်။")
        return
    try:
        userid = int(message.command[1])
        if userid in hidden_users:
            hidden_users.remove(userid)
            await message.reply(f"User {userid} ကို hide mode ကနေ ဖယ်ထုတ်ပြီးပါပြီ။")
        else:
            await message.reply(f"User {userid} ကို hide မထားပါဘူး။")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

# Hell command တွေ (မူရင်း အတိုင်း ထားလို့ ရတယ်)
@app.on_message(filters.command("hell"))
async def hell(client, message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။")
        return
    try:
        userid = int(message.command[1])
        hell_users.add(userid)
        await message.reply(f"Hell mode စတင်ပါပြီ။ User: {userid}")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

@app.on_message(filters.command("stophell"))
async def stop_hell(client, message):
    if not is_authorized(message.from_user.id):
        await message.reply("ခွင့်ပြုချက်မရှိပါ။")
        return
    try:
        userid = int(message.command[1])
        if userid in hell_users:
            hell_users.remove(userid)
            await message.reply(f"Hell mode ရပ်ပါပြီ။ User: {userid}")
        else:
            await message.reply("မရှိပါ။")
    except:
        await message.reply("UserID မှန်မှန်ရေးပါ။")

# အရေးကြီးဆုံး → တစ်ခုတည်းသော handler အနေနဲ့ ပေါင်းရေးထားတယ်
@app.on_message(filters.private | filters.group)
async def combined_handler(client, message: Message):
    if not message.from_user:
        return

    user_id = message.from_user.id

    # ၁. hide mode ရှိရင် စာ ချက်ချင်း delete လုပ်ပါ
    if user_id in hidden_users:
        try:
            await message.delete()
            # print(f"Hidden user {user_id} ရဲ့ စာ ကို delete လုပ်ပြီး")
        except Exception as e:
            print(f"Auto-delete error for {user_id}: {str(e)}")
        return  # delete ပြီးရင် ကျန်တဲ့ လုပ်ဆောင်ချက် မလုပ်တော့ဘူး

    # ၂. hell mode ရှိရင် reply နှစ်ကြောင်း ပို့ပါ
    if user_id in hell_users:
        try:
            for _ in range(2):
                msg = random.choice(REPLY_MESSAGES)
                await message.reply(msg)
                await asyncio.sleep(0.5)  # နှေးအောင် လျှော့ထားတယ်
        except FloodWait as e:
            await asyncio.sleep(e.value)
        except Exception as e:
            print(f"Hell handler error: {str(e)}")


print("UserBot စတင်ပါပြီ။")
app.run()



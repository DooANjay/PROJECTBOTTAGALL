No teammates to show
Create your first teammate
Persistent agents that work for you.


No projects



bot_tagall_synchash
Text
Saya menambahkan dua cara untuk memulihkan hash user lama ke file bot, jadi Anda tidak perlu menunggu mereka mengirim pesan satu per satu. Sintaks file lolos pengecekan, tetapi belum saya jalankan di Telegram.

Cara 1: /synchash (cepat)
Perintah ini khusus admin. Bot membaca daftar anggota grup publik, mengambil access hash tiap anggota, dan menyimpannya. Karena user wajib join grup publik sebelum memakai bot, sebagian besar user lama akan terjangkau. Hasilnya menampilkan jumlah anggota terbaca, user bot yang berhasil dipulihkan, dan sisa user yang masih tanpa hash.

Syaratnya bot harus admin di grup publik. Untuk grup yang sangat besar, Telegram membatasi daftar anggota yang bisa dibaca bot, jadi sebagian anggota bisa belum terbaca. Kalau begitu, jalankan lagi nanti atau andalkan cara 2.

Cara 2: tangkap otomatis
Setiap kali seorang user mengirim pesan di grup publik, bot diam-diam menyimpan hash-nya. Kalau Privacy Mode bot masih aktif, bot hanya melihat perintah dan balasan ke bot, jadi pastikan Privacy Mode sudah dimatikan di BotFather. Hash juga tersimpan saat user menekan /start, mengirim pesan di PM, atau memakai /live.

Urutan yang disarankan
Deploy file baru ini dan pastikan DATA_DIR (Volume) aktif, supaya bot_user_hashes.json tidak hilang saat redeploy.

Jalankan /synchash satu kali.

Jalankan /gcast lagi, lalu cek /typeeror kalau masih ada yang gagal.

User yang tidak ada di grup publik dan tidak pernah mengirim pesan lagi tidak bisa dijangkau. Mereka akan terus tercatat gagal sampai berinteraksi lagi dengan bot.

File: bot_tagall_synchash.txt

yang disimpan adalah orang yang pernah /start atau pernah melakukan interaksi ke pm bot



bot_tagall_pmuser
Text

bot_tagall_pmuser
Text
Ya, benar. Daftar penerima /gcast hanya berisi orang yang pernah /start atau berinteraksi dengan bot di PM. Orang yang hanya ada di grup publik tidak ikut masuk daftar.

Yang dicatat sebagai penerima gcast
user yang menekan /start;

user yang mengirim pesan apa pun di PM bot, termasuk media dan semua perintah seperti /menu, /live, atau /tagall;

user yang menekan tombol inline di PM bot.

Dua cara terakhir baru ada di file ini. Sebelumnya, perintah selain /start dan /live serta tombol belum dihitung. Saya menambahkannya supaya aturannya sama dengan yang Anda maksud.

Yang hanya disimpan hash-nya
/synchash dan penangkap otomatis di grup publik hanya menyimpan access hash. Keduanya tidak menambah orang ke daftar penerima. Hash dipakai agar bot bisa mengirim pesan ke user yang sudah ada di daftar. Orang yang belum pernah membuka PM bot juga tidak bisa dikirimi pesan, karena Telegram melarang bot memulai percakapan.

File: bot_tagall_pmuser.txt

jika saya melakukan backup data orang yang pernah pm apakah masuk atau hilang??

Data orang yang pernah PM tidak ikut di /backup. Perintah /backup hanya mengirim satu file, partners_database.json (data partner), dan /restore hanya memulihkan file itu.

Yang tidak masuk backup
bot_users.json, daftar penerima /gcast.

bot_user_hashes.json, access hash tiap user.

tagall_history.json dan bot_stats.json, untuk /riwayat dan /stats.

tmo_schedule.json dan tagall_close_days.json.

live_map.json dan live_users.json.

Kalau tidak memakai Volume
Daftar user PM bisa hilang saat redeploy, dan /backup tidak bisa memulihkannya. Dengan DATA_DIR ke Volume Railway, file-file itu tetap ada, tetapi tetap tidak ikut /backup. Kalau Volume terhapus atau Anda pindah project, daftar user hilang.

Saya bisa memperluas /backup agar mengirim satu file ZIP berisi semua data di atas, dan /restore memulihkannya sekaligus. File lama berisi partner saja tetap bisa dipakai. Mau saya buatkan?

oke perluas terus ajari saya cara memakai volume/menyalakan volume di railways



bot_tagall_backup_zip
Text
/backup dan /restore sudah diperluas di file baru, dan langkah memakai Volume Railway ada di bawah. Sintaks file lolos pengecekan, tetapi belum saya jalankan di Telegram.

Backup dan restore lengkap
/backup: mengirim satu file ZIP berisi semua data yang ada: partner, user PM bot, access hash, riwayat, statistik, jadwal TMO dan close, serta data live chat. Perintah ini tetap untuk owner atau grup log, seperti sebelumnya.

/restore: balas file ZIP dengan /restore, maka semua data dipulihkan dan langsung dimuat ulang tanpa restart. Hanya file bernama dikenal yang diambil, jadi ZIP asing tidak bisa menimpa file lain.

File lama: backup .json berisi partner dari versi sebelumnya masih bisa direstore.

Keamanan: ZIP berisi data user dan access hash, jadi jangan dibagikan ke sembarang orang. Token bot tidak ikut di dalamnya.

Cara menyalakan Volume di Railway
Buka project Anda di Railway. Klik kanan area kosong di canvas (atau tekan ⌘K untuk Command Palette), lalu pilih untuk membuat Volume.

Saat diminta, pilih service bot sebagai tujuan sambungan Volume.

Isi mount path dengan /data. Folder itu akan bisa dibaca dan ditulis oleh bot.

Buka service bot, tab Variables, tambahkan DATA_DIR dengan nilai /data. Nilainya harus sama persis dengan mount path.

Redeploy service.

Volume hanya terpasang saat container berjalan, bukan saat build. Railway juga menyediakan variabel RAILWAY_VOLUME_MOUNT_PATH otomatis, tetapi bot tidak membacanya, jadi DATA_DIR tetap perlu diisi sendiri.

Urutan aman
Sebelum menyalakan Volume, jalankan /backup di bot lama.

Buat Volume dan isi DATA_DIR, lalu deploy file baru ini.

Balas ZIP backup dengan /restore untuk memindahkan data ke Volume.

Jalankan /stats untuk memastikan jumlah partner dan user sesuai. Setelah itu redeploy sekali lagi dan cek ulang, untuk memastikan data bertahan.

Kalau backup terakhir hanya berformat .json dari versi lama, /restore hanya memulihkan partner. Daftar user PM harus terkumpul lagi dari interaksi baru atau lewat /synchash.

File: bot_tagall_backup_zip.txt

itu teks code di github?

Bukan, file txt itu belum ada di GitHub. Saya membuatnya langsung dari sini dan hanya Anda yang menerimanya. Kalau Anda mau menjalankannya di Railway, Anda perlu memasukkannya ke repository sendiri.

Cara memakainya
Ubah nama file bot_tagall_backup_zip.txt menjadi main.py atau nama file bot Anda yang sekarang.

Taruh di repository GitHub yang terhubung ke Railway, menggantikan file lama.

Pastikan ada requirements.txt berisi telethon>=1.36 di folder yang sama.

Commit dan push. Railway akan deploy otomatis kalau repo sudah terhubung.

Kalau bot Anda sekarang di-deploy lewat cara lain, misalnya upload langsung, sesuaikan dengan cara itu.

Yang tidak boleh masuk GitHub
Token dan kunci: BOT_TOKEN, API_HASH, dan sejenisnya. Simpan hanya di tab Variables Railway.

File sesi (*.session).

File data (*.json, *.zip), karena berisi data user dan access hash.

Buat file .gitignore berisi:

text
*.session
*.session-journal
*.json
*.zip
Kalau repo Anda berstatus publik, pertimbangkan menjadikannya privat, karena kode bot ini memuat ID emoji premium dan logika internal Anda.

cara bikin file gitignore di github


Cara termudah adalah lewat situs GitHub, tanpa terminal. Anda tidak perlu menginstal apa pun.

Lewat situs GitHub
Buka repository bot Anda di github.com.

Di atas daftar file, klik Add file, lalu pilih Create new file.

Di kolom nama file, ketik .gitignore. Awalannya titik dan namanya harus persis begitu. Posisinya harus di folder utama repository, bukan di dalam subfolder.

Di kolom isi, tempel:

text
*.session
*.session-journal
*.json
*.zip
Klik Commit changes, lalu Commit changes lagi di jendela yang muncul.

Lewat terminal (opsional)
Kalau Anda bekerja dari terminal di folder repo, buat file dengan perintah touch .gitignore. Setelah itu isi file dengan baris di atas, lalu commit dan push.

Hal yang perlu diperhatikan
.gitignore hanya mencegah file baru ikut ter-commit. Kalau *.session atau file .json sudah pernah ter-commit sebelumnya, Git tetap melacaknya sampai Anda berhenti melacaknya dengan git rm --cached NAMAFILE. Kalau token atau hash pernah masuk ke GitHub, anggap itu bocor. Buat ulang token lewat BotFather dan hapus file sensitifnya dari repo.

Aturan *.json di atas juga mengabaikan file JSON lain yang ingin Anda simpan di repo. Kalau repo Anda tidak punya file JSON penting, aturan ini aman.

Build a custom .gitignore template generator checklist for Node.js, Python, Java, and Docker — syntax rules and common ignore patterns
Computer
Web-interface vs terminal .gitignore setup guide for GitHub — step-by-step instructions for adding ignore rules without command line
Computer
bagaimana cara menghapus file yang telanjur ter-commit
contoh isi gitignore untuk bot python telegram
apa itu git rm --cached dan cara pakainya

⠹


import os, asyncio, time, json, re, random, html, functools, traceback
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from telethon import TelegramClient, events, Button
from telethon.errors import FloodWaitError, UserNotParticipantError, UserIsBlockedError, InputUserDeactivatedError, PeerIdInvalidError
from telethon import utils as tl_utils
from telethon.tl.types import InputPeerUser
from telethon.tl.functions.channels import GetParticipantRequest
from telethon.tl.types import Channel, ChannelParticipantLeft, ChannelParticipantBanned

try:
    API_ID = int(os.environ.get("API_ID"))
    API_HASH = os.environ.get("API_HASH")
    BOT_TOKEN = os.environ.get("BOT_TOKEN")
    OWNER_ID = int(os.environ.get("OWNER_ID"))
    TARGET_GROUP_ID = int(os.environ.get("TARGET_GROUP_ID"))
    LOG_GROUP_ID = int(os.environ.get("LOG_GROUP_ID"))
    LOG_TOPIC_ID = int(os.environ.get("LOG_TOPIC_ID", 0))
    PUBLIC_GROUP_LINK = os.environ.get("PUBLIC_GROUP_LINK", "").strip()
    OWNER_USERNAME = os.environ.get("OWNER_USERNAME", "admin")
except (TypeError, ValueError):
    print("❌ ERROR: Periksa kembali variabel di Railway!")
    exit(1)

LIVE_GROUP_ID = int(os.environ.get("LIVE_GROUP_ID", "0") or 0)
LIVE_TOPIC_ID = int(os.environ.get("LIVE_TOPIC_ID", "0") or 0)

bot = TelegramClient(
    'bot_official_session', API_ID, API_HASH,
    connection_retries=20,
    retry_delay=5,
    auto_reconnect=True,
    flood_sleep_threshold=120
).start(bot_token=BOT_TOKEN)

def fix_quote(t):
    if not isinstance(t, str) or "&gt;" not in t:
        return t
    out, buf = [], []
    def flush():
        if buf:
            out.append("<blockquote>" + "\n".join(buf) + "</blockquote>")
            buf.clear()
    for line in t.split("\n"):
        s = line.lstrip()
        if s.startswith("&gt;"):
            buf.append(s[4:].lstrip(" "))
        else:
            flush()
            out.append(line)
    flush()
    return "\n".join(out)

_orig_send_message = bot.send_message
_orig_edit_message = bot.edit_message

async def _send_message_q(entity, message='', *args, **kwargs):
    if isinstance(message, str):
        message = fix_quote(message)
    return await _orig_send_message(entity, message, *args, **kwargs)

async def _edit_message_q(entity, message=None, text=None, *args, **kwargs):
    if isinstance(message, str):
        message = fix_quote(message)
    if isinstance(text, str):
        text = fix_quote(text)
    return await _orig_edit_message(entity, message, text, *args, **kwargs)

bot.send_message = _send_message_q
bot.edit_message = _edit_message_q

_orig_on = bot.on

def _on_with_report(event_builder):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(ev):
            try:
                return await func(ev)
            except events.StopPropagation:
                raise
            except asyncio.CancelledError:
                raise
            except Exception as e:
                await report_error(func.__name__, e)
        return _orig_on(event_builder)(wrapper)
    return decorator

bot.on = _on_with_report
DATA_DIR = os.environ.get("DATA_DIR", ".")
os.makedirs(DATA_DIR, exist_ok=True)
FILE_DB = os.path.join(DATA_DIR, "partners_database.json")
START_TIME = time.time()
JOIN_CACHE = {}
JOIN_CACHE_TTL = 600
tagall_queue = asyncio.Queue()
is_processing = False
stop_current_tagall = False
TZ = ZoneInfo("Asia/Jakarta")
TMO_FILE = os.path.join(DATA_DIR, "tmo_schedule.json")
MANUAL_TAGALL = {}
MANUAL_TAGALL_IDS = {}
MANUAL_TAGALL_COOLDOWN = {}

add_pt_state = {}
MANUAL_STATE = {"running": 0, "stop": False}
LAST_ERROR = {}

USERS_FILE = os.path.join(DATA_DIR, "bot_users.json")
HISTORY_FILE = os.path.join(DATA_DIR, "tagall_history.json")
STATS_FILE = os.path.join(DATA_DIR, "bot_stats.json")

def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                return set(int(x) for x in data)
        except Exception:
            pass
    return set()

def save_users():
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(sorted(BOT_USERS), f)

BOT_USERS = load_users()

def register_user(user_id):
    if user_id and user_id not in BOT_USERS:
        BOT_USERS.add(user_id)
        save_users()

HASH_FILE = os.path.join(DATA_DIR, "bot_user_hashes.json")
USER_HASH = {}
try:
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r", encoding="utf-8") as _f:
            USER_HASH = {int(k): int(v) for k, v in json.load(_f).items()}
except Exception:
    USER_HASH = {}

def save_hashes():
    try:
        with open(HASH_FILE, "w", encoding="utf-8") as f:
            json.dump({str(k): v for k, v in USER_HASH.items()}, f)
    except Exception as e:
        print(f"[WARN] Gagal simpan hash user: {e}")

async def remember_user(event):
    uid = event.sender_id
    register_user(uid)
    try:
        inp = await event.get_input_sender()
        h = getattr(inp, "access_hash", None)
        if h and USER_HASH.get(uid) != h:
            USER_HASH[uid] = h
            save_hashes()
    except Exception:
        pass

def gcast_target(uid):
    h = USER_HASH.get(uid)
    return InputPeerUser(uid, h) if h else uid

def _load_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return default

def _save_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] Gagal simpan {path}: {e}")

HISTORY = _load_json(HISTORY_FILE, [])
if not isinstance(HISTORY, list):
    HISTORY = []
STATS = _load_json(STATS_FILE, {})
if not isinstance(STATS, dict):
    STATS = {}
for _k in ("gcast_runs", "gcast_sent", "gcast_failed"):
    STATS.setdefault(_k, 0)

def add_history(jenis, user_id, nama, partner, jumlah, status):
    HISTORY.append({
        "ts": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
        "jenis": jenis,
        "user_id": user_id,
        "nama": str(nama),
        "partner": str(partner),
        "jumlah": jumlah,
        "status": str(status)
    })
    del HISTORY[:-500]
    _save_json(HISTORY_FILE, HISTORY)

async def report_error(where, exc):
    if isinstance(exc, (ConnectionError, asyncio.CancelledError)):
        return
    try:
        key = f"{where}:{type(exc).__name__}:{str(exc)[:80]}"
        now = time.time()
        if now - LAST_ERROR.get(key, 0) < 60:
            return
        LAST_ERROR[key] = now
        tb = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))[-700:]
        print(f"[ERROR] {where}: {tb}")
        text = (
            f"🚨 <b>ERROR BOT</b>\n\n"
            f"&gt; <b>FUNGSI :</b> <code>{html.escape(str(where))}</code>\n"
            f"&gt; <b>ERROR :</b> <code>{html.escape(type(exc).__name__)}: {html.escape(str(exc)[:300])}</code>\n"
            f"&gt; <b>WAKTU :</b> {datetime.now(TZ).strftime('%Y-%m-%d %H:%M:%S')}\n\n"
            f"<pre>{html.escape(tb)}</pre>\n"
            f'<a href="tg://user?id={OWNER_ID}">👤 Owner</a> mohon dicek.'
        )
        await send_to_log(text, link_preview=False)
    except Exception as e2:
        print(f"[WARN] Gagal kirim laporan error: {e2}")

def _loop_exception_handler(loop, context):
    exc = context.get("exception") or Exception(context.get("message", "unknown"))
    loop.create_task(report_error("asyncio_task", exc))

bot.loop.set_exception_handler(_loop_exception_handler)

async def is_public_group(chat_id):
    if chat_id == TARGET_GROUP_ID:
        return True
    try:
        entity = await get_public_group_entity()
        return tl_utils.get_peer_id(entity) == chat_id
    except Exception:
        return False

async def _is_admin_in(chat, user_id):
    try:
        perms = await bot.get_permissions(chat, user_id)
        return bool(perms and (perms.is_admin or perms.is_creator))
    except Exception:
        return False

async def is_bot_admin(user_id):
    if not user_id:
        return False
    if user_id == OWNER_ID:
        return True
    if await _is_admin_in(LOG_GROUP_ID, user_id):
        return True
    if LIVE_GROUP_ID and await _is_admin_in(LIVE_GROUP_ID, user_id):
        return True
    try:
        entity = await get_public_group_entity()
        if await _is_admin_in(entity, user_id):
            return True
    except Exception:
        pass
    return await _is_admin_in(TARGET_GROUP_ID, user_id)

# Variabel Emoji Premium
E_SPARKLE = "<emoji id='5472164874886846699'>✨</emoji>"
E_CARD    = "<emoji id='5445353829304387411'>💳</emoji>"
E_ARROW   = "<emoji id='5429651785352501917'>↗️</emoji>"
E_TIME    = "<emoji id='5382194935057372936'>⏱️</emoji>"
E_CLOVER  = "<emoji id='5305699699204837855'>🍀</emoji>"
E_CAL     = "<emoji id='5274055917766202507'>🗓</emoji>"
E_BOT     = "<emoji id='5226893221191237996'>👾</emoji>"

PREM_MENTION_EMOJIS = [
    E_SPARKLE, E_CARD, E_ARROW, E_TIME, E_CLOVER, E_CAL, E_BOT
]

def get_log_topic():
    return LOG_TOPIC_ID if LOG_TOPIC_ID > 0 else None

async def send_to_log(text, buttons=None, link_preview=False):
    return await bot.send_message(
        LOG_GROUP_ID,
        text,
        parse_mode='html',
        link_preview=link_preview,
        buttons=buttons,
        reply_to=get_log_topic()
    )

async def reply_in_topic(event, text, buttons=None, link_preview=False, file=None):
    reply_target = None
    if not event.is_private:
        reply_target = event.reply_to_msg_id or event.id
    return await bot.send_message(
        event.chat_id,
        text,
        parse_mode='html',
        link_preview=link_preview,
        buttons=buttons,
        file=file,
        reply_to=reply_target
    )

async def get_public_group_entity():
    if PUBLIC_GROUP_LINK:
        try:
            return await bot.get_entity(PUBLIC_GROUP_LINK)
        except Exception:
            pass
    return await bot.get_entity(TARGET_GROUP_ID)

async def get_public_join_url():
    if PUBLIC_GROUP_LINK:
        if PUBLIC_GROUP_LINK.startswith("http"):
            return PUBLIC_GROUP_LINK
        return f"https://t.me/{PUBLIC_GROUP_LINK.lstrip('@')}"
    try:
        entity = await bot.get_entity(TARGET_GROUP_ID)
        if getattr(entity, 'username', None):
            return f"https://t.me/{entity.username}"
        from telethon.tl.functions.messages import ExportChatInviteRequest
        invite = await bot(ExportChatInviteRequest(TARGET_GROUP_ID))
        return invite.link
    except Exception:
        return "https://t.me/"

async def check_user_joined(user_id):
    if user_id == OWNER_ID:
        return True
    cached = JOIN_CACHE.get(user_id)
    if cached and time.time() - cached < JOIN_CACHE_TTL:
        return True
    try:
        entity = await get_public_group_entity()
        joined = None
        if isinstance(entity, Channel):
            try:
                res = await bot(GetParticipantRequest(entity, user_id))
                joined = not isinstance(res.participant, (ChannelParticipantLeft, ChannelParticipantBanned))
            except UserNotParticipantError:
                joined = False
        else:
            perms = await bot.get_permissions(entity, user_id)
            joined = bool(perms and not getattr(perms, 'is_banned', False))
        if joined:
            JOIN_CACHE[user_id] = time.time()
        else:
            JOIN_CACHE.pop(user_id, None)
        return joined
    except Exception as e:
        print(f"[WARN] Gagal cek status join user {user_id}: {e}")
        # Jika bot gagal mengakses info grup karena pembatasan API, loloskan agar tidak stuck
        return True

def build_log_start(a, b, c, d, e, f):
    clean_f = html.escape(f).replace('\n', '\n&gt; ')
    res = (
        f"&gt; {E_BOT} <b>USER :</b> @{html.escape(str(b))}\n"
        f"&gt; {E_CARD} <b>USER ID :</b> <code>{c}</code>\n"
        f"&gt; {E_TIME} <b>DURASI :</b> 5m\n"
        f"&gt; {E_CAL} <b>WAKTU :</b> {d}\n"
        f"&gt; {E_CLOVER} <b>PARTNER :</b> {html.escape(str(e))}\n\n"
        f"&gt; {E_SPARKLE} <b>TEKS TAGALL :</b>\n"
        f"&gt; {clean_f}"
    )
    return res

def build_log_done(a, b, c, d, e):
    clean_e = html.escape(e).replace('\n', '\n&gt; ')
    res = (
        f"&gt; {E_BOT} <b>PENGIRIM :</b> {html.escape(str(a))}\n"
        f"&gt; {E_ARROW} <b>LINK :</b> {html.escape(str(b))}\n"
        f"&gt; {E_SPARKLE} <b>STATUS :</b> {html.escape(str(c))}\n"
        f"&gt; {E_CAL} <b>WAKTU SELESAI :</b> {d}\n\n"
        f"&gt; <b>PESAN TERAKHIR :</b>\n"
        f"&gt; {clean_e}"
    )
    return res

def build_struk(sender_name, partner_name, link, member_count, pj1, pj2, bot_name, ch_link):
    res = (
        f"{E_SPARKLE} ✅ <b>Tagall selesai!</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        f"{E_BOT} Pengirim: <b>{html.escape(str(sender_name))}</b>\n"
        f"{E_CLOVER} Partner: <b>{html.escape(str(partner_name).upper())}</b>\n"
        f"{E_ARROW} Link: {html.escape(str(link))}\n"
        f"{E_CARD} Member di-tag: <code>{member_count}</code>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{E_SPARKLE} <b>Jangan lupa SS hasil tagall-nya!</b>"
    )
    return res

DAY_NAMES = {
    "senin": 0, "selasa": 1, "rabu": 2, "kamis": 3,
    "jumat": 4, "sabtu": 5, "minggu": 6,
    "mon": 0, "tue": 1, "wed": 2, "thu": 3,
    "fri": 4, "sat": 5, "sun": 6
}
DEFAULT_TMO = {"days": [0, 2, 3, 4], "start": "19:30", "end": "20:30"}

def load_tmo_schedule():
    if os.path.exists(TMO_FILE):
        try:
            with open(TMO_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and data.get("days") and data.get("start") and data.get("end"):
                return data
        except Exception:
            pass
    return dict(DEFAULT_TMO)

def save_tmo_schedule(data):
    with open(TMO_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

TMO_SCHEDULE = load_tmo_schedule()

CLOSE_AUTO_FILE = os.path.join(DATA_DIR, "tagall_close_days.json")
DEFAULT_CLOSE_AUTO = {"days": []}

def load_close_auto():
    if os.path.exists(CLOSE_AUTO_FILE):
        try:
            with open(CLOSE_AUTO_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and isinstance(data.get("days"), list):
                return {"days": sorted(set(int(d) for d in data["days"] if 0 <= int(d) <= 6))}
        except Exception:
            pass
    return dict(DEFAULT_CLOSE_AUTO)

def save_close_auto(data):
    with open(CLOSE_AUTO_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

CLOSE_AUTO_SCHEDULE = load_close_auto()

def auto_tagall_closed(now=None):
    now = now or datetime.now(TZ)
    return now.weekday() in CLOSE_AUTO_SCHEDULE.get("days", [])

def close_auto_days_text(days):
    return tmo_days_text(days) if days else "Tidak ada (nonaktif)"

def parse_hhmm(value):
    return datetime.strptime(value, "%H:%M").time()

def tmo_status(now=None):
    now = now or datetime.now(TZ)
    days = TMO_SCHEDULE.get("days", [])
    start = parse_hhmm(TMO_SCHEDULE.get("start", "19:30"))
    end = parse_hhmm(TMO_SCHEDULE.get("end", "20:30"))
    if now.weekday() in days and start <= now.time() < end:
        end_dt = now.replace(hour=end.hour, minute=end.minute, second=0, microsecond=0)
        return True, end_dt
    return False, None

async def wait_until_tmo_ends():
    while True:
        active, end_dt = tmo_status()
        if not active:
            return
        seconds = max(1, (end_dt - datetime.now(TZ)).total_seconds())
        await asyncio.sleep(min(seconds, 60))

def tmo_days_text(days):
    names = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    return ", ".join(names[d] for d in days)

def load_partners():
    if os.path.exists(FILE_DB):
        try:
            with open(FILE_DB, "r") as f: return json.load(f)
        except: return {}
    return {}

def save_partners(data):
    with open(FILE_DB, "w") as f: json.dump(data, f, indent=4)

PARTNERS_DICT = load_partners()
print("⚡ Bot Siap!")

def get_menu_buttons():
    return [
        [Button.inline("🚀 Tagall", data="menu_tagall"),
         Button.inline("🤝 PT-an", data="menu_mitra"),
         Button.inline("ℹ️ Info", data="menu_info")]
    ]

@bot.on(events.NewMessage(pattern=r'(?i)^/(start)'))
async def start_command(event):
    if not event.is_private: return
    await remember_user(event)
    welcome_text = (
        f"{E_BOT} <b>Halo! Selamat datang di Bot Tagall Official</b> {E_SPARKLE}\n\n"
        f"&gt; {E_ARROW} Silakan pilih menu layanan di bawah ini untuk memulai atau mendapatkan informasi lebih lanjut:"
    )
    await event.respond(welcome_text, buttons=get_menu_buttons(), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'(?i)^/menu'))
async def menu_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID: return
    commands_text = (
        f"{E_BOT} <b>DAFTAR PERINTAH BOT TAGALL</b>\n\n"
        f"{E_SPARKLE} <b>Perintah Umum (PM Bot):</b>\n"
        "&gt; <code>/start</code> - Menampilkan pesan selamat datang dan menu interaktif\n\n"
        f"{E_CARD} <b>Perintah Admin/Owner (Log Group &amp; PM Bot):</b>\n"
        "&gt; <code>/menu</code> - Menampilkan daftar perintah ini\n"
        "&gt; <code>/lpt</code> - Membuka panel manajemen data partner (PT)\n"
        "&gt; <code>/backup</code> - Mengunduh file cadangan database setelan bot\n"
        "&gt; <code>/restore</code> - Membalas (reply) file database untuk memulihkan data\n"
        "&gt; <code>/cancel</code> - Membatalkan proses input/edit partner yang sedang berjalan\n"
        "&gt; <code>/end</code> - Menghentikan paksa proses tagall yang sedang berlangsung\n"
        "&gt; <code>/tmoset</code> - Melihat/mengatur jadwal TMO (contoh: /tmoset Senin,Rabu 19:30-20:30)\n"
        "&gt; <code>/tmooff</code> - Menonaktifkan jadwal TMO\n"
        "&gt; <code>/closeautoset</code> - Melihat/mengatur hari tagall ditutup otomatis\n"
        "&gt; <code>/closeautooff</code> - Menonaktifkan penutupan otomatis\n"
        "&gt; <code>/tagall</code> - Tagall manual di grup publik dengan pilihan durasi (khusus admin)\n"
        "&gt; <code>/gcast</code> - Broadcast ke semua user yang pernah /start bot (khusus admin)\n"
        "&gt; <code>/ping</code> - Cek kecepatan respon bot (khusus admin)\n"
        "&gt; <code>/reload</code> - Muat ulang data bot tanpa restart (khusus admin)\n"
        "&gt; <code>/stats</code> - Statistik bot (khusus admin)\n"
        "&gt; <code>/riwayat</code> - Riwayat tagall terakhir (khusus admin)\n"
        "&gt; <code>/synchash</code> - Pulihkan access hash user dari anggota grup publik (khusus admin)\n"
        "&gt; <code>/typeeror</code> - Lihat penyebab error gcast terakhir (khusus admin)\n"
        "&gt; <code>/live</code> - Live chat ke admin lewat PM bot (balas pesan di grup live untuk membalas user)"
    )
    await reply_in_topic(event, commands_text)

# FITUR BACKUP DATABASE (SEMUA DATA)
BACKUP_FILES = [
    "partners_database.json", "bot_users.json", "bot_user_hashes.json",
    "tagall_history.json", "bot_stats.json", "tmo_schedule.json",
    "tagall_close_days.json", "live_map.json", "live_users.json", "gcast_errors.json"
]

def reload_all_data():
    global PARTNERS_DICT, TMO_SCHEDULE, CLOSE_AUTO_SCHEDULE, BOT_USERS, HISTORY, STATS
    PARTNERS_DICT = load_partners()
    TMO_SCHEDULE = load_tmo_schedule()
    CLOSE_AUTO_SCHEDULE = load_close_auto()
    BOT_USERS = load_users()
    h = _load_json(HISTORY_FILE, [])
    HISTORY = h if isinstance(h, list) else []
    s = _load_json(STATS_FILE, {})
    STATS = s if isinstance(s, dict) else {}
    for _k in ("gcast_runs", "gcast_sent", "gcast_failed"):
        STATS.setdefault(_k, 0)
    USER_HASH.clear()
    try:
        USER_HASH.update({int(k): int(v) for k, v in _load_json(HASH_FILE, {}).items()})
    except Exception:
        pass
    LIVE_MAP.clear()
    lm = _load_json(LIVE_MAP_FILE, {})
    if isinstance(lm, dict):
        LIVE_MAP.update(lm)
    LIVE_USERS.clear()
    lu = _load_json(LIVE_USERS_FILE, [])
    if isinstance(lu, list):
        LIVE_USERS.update(int(x) for x in lu)
    JOIN_CACHE.clear()

@bot.on(events.NewMessage(pattern=r'(?i)^/backup'))
async def backup_command(event):
    import zipfile
    if not event.is_private and event.chat_id != LOG_GROUP_ID: return
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID: return

    existing = [n for n in BACKUP_FILES if os.path.exists(os.path.join(DATA_DIR, n)) and os.path.getsize(os.path.join(DATA_DIR, n)) > 0]
    if not existing:
        return await reply_in_topic(event, "⚠️ <b>Database kosong atau tidak ditemukan!</b>")

    stamp = datetime.now(TZ).strftime("%Y%m%d_%H%M")
    zip_path = os.path.join(DATA_DIR, f"backup_bot_{stamp}.zip")
    try:
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for n in existing:
                z.write(os.path.join(DATA_DIR, n), arcname=n)
        await reply_in_topic(
            event,
            f"{E_CARD} <b>BACKUP DATABASE BOT</b>\n\n"
            f"&gt; {E_CAL} Backup lengkap ({len(existing)} file): partner, user PM, hash user, riwayat, statistik, jadwal, dan data live chat.\n"
            f"&gt; {E_ARROW} Pulihkan dengan reply file ini memakai <code>/restore</code>.\n"
            f"&gt; {E_TIME} File ini berisi data user, simpan dengan aman.",
            file=zip_path
        )
    except Exception as e:
        await reply_in_topic(event, f"❌ Gagal mengirim file backup: <code>{html.escape(str(e))}</code>")
    finally:
        if os.path.exists(zip_path):
            os.remove(zip_path)

# FITUR RESTORE DATABASE (ZIP LENGKAP ATAU JSON PARTNER LAMA)
@bot.on(events.NewMessage(pattern=r'(?i)^/restore'))
async def restore_command(event):
    import zipfile
    global PARTNERS_DICT
    if not event.is_private and event.chat_id != LOG_GROUP_ID: return
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID: return

    reply = await event.get_reply_message()
    if not reply or not reply.file:
        return await reply_in_topic(event, "⚠️ <b>Mohon reply (balas) file backup <code>.zip</code> atau <code>.json</code></b> yang ingin direstore menggunakan perintah <code>/restore</code>.")

    fname = (reply.file.name or "").lower()
    if not (fname.endswith('.zip') or fname.endswith('.json')):
        return await reply_in_topic(event, "⚠️ File yang direply harus berformat <code>.zip</code> atau <code>.json</code>!")

    download_path = os.path.join(DATA_DIR, "temp_restore" + (".zip" if fname.endswith('.zip') else ".json"))
    try:
        await reply.download_media(file=download_path)

        if fname.endswith('.zip'):
            restored = []
            with zipfile.ZipFile(download_path) as z:
                for n in z.namelist():
                    base = os.path.basename(n)
                    if base != n or base not in BACKUP_FILES:
                        continue
                    raw = z.read(n)
                    json.loads(raw.decode("utf-8"))
                    with open(os.path.join(DATA_DIR, base), "wb") as f:
                        f.write(raw)
                    restored.append(base)
            if not restored:
                os.remove(download_path)
                return await reply_in_topic(event, "⚠️ Tidak ada file data yang valid di dalam ZIP tersebut.")
            reload_all_data()
            os.remove(download_path)
            return await reply_in_topic(
                event,
                f"{E_SPARKLE} <b>RESTORE DATABASE BERHASIL!</b>\n\n"
                f"&gt; {E_CLOVER} Partner: <code>{len(PARTNERS_DICT)}</code> data\n"
                f"&gt; {E_CARD} User PM bot: <code>{len(BOT_USERS)}</code> user\n"
                f"&gt; {E_ARROW} File dipulihkan: <code>{', '.join(restored)}</code>"
            )

        with open(download_path, "r", encoding="utf-8") as f:
            new_data = json.load(f)

        if not isinstance(new_data, dict):
            if os.path.exists(download_path): os.remove(download_path)
            return await reply_in_topic(event, "⚠️ Format struktur data dalam file JSON tidak valid.")

        with open(FILE_DB, "w", encoding="utf-8") as f:
            json.dump(new_data, f, indent=4)

        PARTNERS_DICT = load_partners()
        if os.path.exists(download_path): os.remove(download_path)

        await reply_in_topic(
            event,
            f"{E_SPARKLE} <b>RESTORE DATABASE BERHASIL!</b>\n\n"
            f"&gt; {E_CLOVER} Total data partner yang dimuat ulang: <code>{len(PARTNERS_DICT)}</code> data.\n"
            f"&gt; {E_ARROW} Silakan cek kembali menggunakan <code>/lpt</code>."
        )
    except Exception as e:
        if os.path.exists(download_path): os.remove(download_path)
        await reply_in_topic(event, f"❌ Gagal memproses restore database: <code>{html.escape(str(e))}</code>")

@bot.on(events.CallbackQuery(pattern=r'^check_fsub$'))
async def callback_check_fsub(event):
    joined = await check_user_joined(event.sender_id)
    if joined:
        await event.answer("✅ Terverifikasi! Anda sudah bergabung. Silakan kirim ulang pesan tagall Anda.", alert=True)
        await event.edit(
            f"{E_SPARKLE} <b>VERIFIKASI BERHASIL!</b>\n\n"
            f"&gt; {E_ARROW} Akun Anda sudah terdeteksi bergabung di grup publik.\n"
            f"&gt; {E_CLOVER} Silakan kirim ulang pesan berisi link partner Anda untuk memulai tagall.",
            buttons=None,
            parse_mode='html'
        )
    else:
        await event.answer("❌ Anda belum terdeteksi bergabung di grup publik! Silakan klik tombol Join Grup terlebih dahulu.", alert=True)

@bot.on(events.CallbackQuery(pattern=r'^menu_.*'))
async def callback_menu(event):
    data = event.data.decode()
    if data == "menu_tagall":
        text = (
            f"{E_ARROW} <b>Cara Memulai Tagall:</b>\n\n"
            f"&gt; {E_SPARKLE} Pastikan Anda sudah bergabung ke <b>Grup Publik</b> resmi kami.\n"
            f"&gt; {E_CLOVER} Kirimkan pesan teks yang berisi <b>Link Partner/Grup</b> yang sudah terdaftar secara resmi di bot ini.\n"
            "&gt;\n"
            f"&gt; {E_TIME} Bot akan otomatis memverifikasi keanggotaan dan link tersebut lalu memasukkannya ke antrian."
        )
    elif data == "menu_mitra":
        text = (
            f"{E_CLOVER} <b>Pengajuan Kemitraan (PT-an):</b>\n\n"
            "&gt; Untuk mendaftarkan grup Anda sebagai partner resmi, silakan hubungi owner bot melalui username di bawah ini:\n"
            "&gt;\n"
            f"&gt; {E_BOT} <b>Owner:</b> @{OWNER_USERNAME}\n"
            "&gt;\n"
            f"&gt; {E_CARD} Kirimkan format pendaftaran kepada admin agar link Anda terdata di database sistem."
        )
    elif data == "menu_info":
        text = (
            f"{E_SPARKLE} <b>Informasi Bot &amp; Aturan:</b>\n\n"
            f"&gt; {E_BOT} Bot ini berjalan otomatis menggunakan sistem antrian (Queue).\n"
            f"&gt; {E_TIME} Setiap sesi tagall dibatasi durasi maksimal 5 menit demi keamanan grup.\n"
            f"&gt; {E_CAL} Pesan tagall sampah akan otomatis dibersihkan secara berkala oleh bot."
        )
    elif data == "menu_back":
        welcome_text = (
            f"{E_BOT} <b>Halo! Selamat datang di Bot Tagall Official</b> {E_SPARKLE}\n\n"
            f"&gt; {E_ARROW} Silakan pilih menu layanan di bawah ini untuk memulai atau mendapatkan informasi lebih lanjut:"
        )
        await event.edit(welcome_text, buttons=get_menu_buttons(), parse_mode='html')
        return
    await event.edit(text, buttons=[[Button.inline("🔙 Kembali", data="menu_back")]], parse_mode='html')

@bot.on(events.NewMessage(pattern=r'(?i)^/cancel'))
async def cancel_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID: return
    user_id = event.sender_id
    if user_id in add_pt_state:
        del add_pt_state[user_id]
        await reply_in_topic(event, "❌ <b>Proses penginputan/pengeditan data partner telah dibatalkan.</b>")
    else:
        await reply_in_topic(event, f"{E_TIME} Tidak ada proses penginputan partner yang sedang aktif.")

def build_partner_page(page=1):
    keys = list(PARTNERS_DICT.keys())
    total_items = len(keys)
    items_per_page = 10
    total_pages = (total_items + items_per_page - 1) // items_per_page
    if total_pages == 0: total_pages = 1
    
    if page < 1: page = 1
    if page > total_pages: page = total_pages
    
    start_idx = (page - 1) * items_per_page
    end_idx = start_idx + items_per_page
    page_keys = keys[start_idx:end_idx]
    
    if not keys:
        return (
            f"{E_CLOVER} <b>PANEL LAYANAN PARTNER</b>\n\n&gt; {E_CARD} Status database: Kosong!", 
            [[Button.inline("➕ Tambah PT Baru", data="pt_add_start")], [Button.inline("🔴 Tutup Panel", data="panel_close")]]
        )
    
    txt = (
        f"{E_CLOVER} <b>PANEL LAYANAN PARTNER</b>\n\n"
        f"&gt; {E_ARROW} Silakan pilih salah satu partner aktif dari list halaman <b>[{page}/{total_pages}]</b> di bawah ini untuk mengelola data:"
    )
    buttons = []
    
    for i, l in enumerate(page_keys, start=start_idx + 1):
        p_data = PARTNERS_DICT[l]
        n = p_data.get("nama", "Tanpa Nama") if isinstance(p_data, dict) else p_data
        buttons.append([Button.inline(f"{i}. {n.upper()}", data=f"pt_manage_{i-1}")])
        
    nav_row = []
    if page > 1:
        nav_row.append(Button.inline("◀️", data=f"pt_page_{page-1}"))
    else:
        nav_row.append(Button.inline("◀️", data="pt_page_noop"))
        
    nav_row.append(Button.inline(f"[{page}/{total_pages}]", data="pt_page_noop"))
    
    if page < total_pages:
        nav_row.append(Button.inline("▶️", data=f"pt_page_{page+1}"))
    else:
        nav_row.append(Button.inline("▶️", data="pt_page_noop"))
        
    buttons.append(nav_row)
    buttons.append([Button.inline("➕ Tambah PT", data="pt_add_start"),
                    Button.inline("🔴 Tutup", data="panel_close")])
    
    return txt, buttons

@bot.on(events.NewMessage(pattern=r'(?i)^/lpt'))
async def list_partner(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID: return
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID: return
    txt, buttons = build_partner_page(1)
    await reply_in_topic(event, txt, buttons=buttons, link_preview=False)

@bot.on(events.CallbackQuery(pattern=r'^pt_page_.*'))
async def callback_pt_page(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    parts = event.data.decode().split('_')
    data = parts[2]
    if data == "noop": return await event.answer()
    page = int(data)
    txt, buttons = build_partner_page(page)
    await event.edit(txt, buttons=buttons, link_preview=False, parse_mode='html')

@bot.on(events.CallbackQuery(pattern=r'^panel_close$'))
async def callback_panel_close(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    await event.edit(f"&gt; {E_BOT} <b>Panel layanan partner telah ditutup.</b>", buttons=None, parse_mode='html')

@bot.on(events.CallbackQuery(pattern=r'^pt_manage_\d+$'))
async def callback_manage_partner(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    parts = event.data.decode().split('_')
    idx = int(parts[2])
    keys = list(PARTNERS_DICT.keys())
    if 0 <= idx < len(keys):
        l = keys[idx]
        pd = PARTNERS_DICT[l]
        if not isinstance(pd, dict):
            pd = {"nama": pd, "bot": "-", "ch": "-", "pj1": "-", "pj2": "-"}
            
        txt = (
            f"{E_SPARKLE} <b>PILIH BAGIAN YANG INGIN DIUBAH:</b>\n\n"
            f"&gt; {E_CLOVER} <b>Nama GC :</b> {html.escape(str(pd.get('nama', '-')))}\n"
            f"&gt; {E_ARROW} <b>Link GC :</b> {html.escape(str(l))}\n"
            f"&gt; {E_BOT} <b>Nama Bot :</b> {html.escape(str(pd.get('bot', '-')))}\n"
            f"&gt; {E_CARD} <b>Link CH :</b> {html.escape(str(pd.get('ch', '-')))}\n"
            f"&gt; 👮 <b>PJ 1 :</b> {html.escape(str(pd.get('pj1', '-')))}\n"
            f"&gt; 👮 <b>PJ 2 :</b> {html.escape(str(pd.get('pj2', '-')))}"
        )
        buttons = [
            [Button.inline("✏️ Nama", data=f"pt_edit_nama_{idx}"),
             Button.inline("✏️ Link", data=f"pt_edit_link_{idx}"),
             Button.inline("✏️ Bot", data=f"pt_edit_bot_{idx}")],
            [Button.inline("✏️ CH", data=f"pt_edit_ch_{idx}"),
             Button.inline("✏️ PJ 1", data=f"pt_edit_pj1_{idx}"),
             Button.inline("✏️ PJ 2", data=f"pt_edit_pj2_{idx}")],
            [Button.inline("🗑 Hapus", data=f"pt_delconf_{idx}"),
             Button.inline("◀️ Kembali", data="pt_back_list"),
             Button.inline("🔴 Tutup", data="panel_close")]
        ]
        await event.edit(txt, buttons=buttons, link_preview=False, parse_mode='html')

@bot.on(events.CallbackQuery(pattern=r'^pt_back_list$'))
async def callback_pt_back_list(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    txt, buttons = build_partner_page(1)
    await event.edit(txt, buttons=buttons, link_preview=False, parse_mode='html')

@bot.on(events.CallbackQuery(pattern=r'^pt_delconf_\d+$'))
async def callback_delconf_partner(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    parts = event.data.decode().split('_')
    idx = int(parts[2])
    keys = list(PARTNERS_DICT.keys())
    if 0 <= idx < len(keys):
        l = keys[idx]
        p_data = PARTNERS_DICT[l]
        n = p_data.get("nama", p_data) if isinstance(p_data, dict) else p_data
        txt = (
            "⚠️ <b>KONFIRMASI PENGHAPUSAN</b>\n\n"
            f"&gt; Apakah Anda yakin ingin menghapus partner '<b>{html.escape(str(n).upper())}</b>' dari database secara permanen?"
        )
        buttons = [
            [Button.inline("✅ Ya, Hapus", data=f"pt_delfinal_{idx}"),
             Button.inline("❌ Batalkan", data=f"pt_manage_{idx}")]
        ]
        await event.edit(txt, buttons=buttons, parse_mode='html')

@bot.on(events.CallbackQuery(pattern=r'^pt_delfinal_\d+$'))
async def callback_delfinal_partner(event):
    global PARTNERS_DICT
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    parts = event.data.decode().split('_')
    idx = int(parts[2])
    keys = list(PARTNERS_DICT.keys())
    if 0 <= idx < len(keys):
        removed_name = PARTNERS_DICT[keys[idx]]
        if isinstance(removed_name, dict):
            removed_name = removed_name.get("nama", "Tanpa Nama")
        del PARTNERS_DICT[keys[idx]]
        save_partners(PARTNERS_DICT)
        await event.answer(f"🗑️ {removed_name.upper()} Berhasil Dihapus!", alert=True)
    txt, buttons = build_partner_page(1)
    await event.edit(txt, buttons=buttons, link_preview=False, parse_mode='html')

@bot.on(events.CallbackQuery(pattern=r'^pt_edit_(nama|link|bot|ch|pj1|pj2)_\d+$'))
async def callback_trigger_edit(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    parts = event.data.decode().split('_')
    tipe = parts[2]
    idx = int(parts[3])
    
    add_pt_state[event.sender_id] = {"step": f"edit_{tipe}", "idx": idx}
    
    field_labels = {
        'nama': 'Nama Grup (GC) baru',
        'link': 'Link Grup (GC) baru berawalan http/t.me',
        'bot': 'Nama Bot baru',
        'ch': 'Link Channel (CH) baru',
        'pj1': 'Username Penanggung Jawab 1 (PJ 1) baru',
        'pj2': 'Username Penanggung Jawab 2 (PJ 2) baru'
    }
    
    txt = (
        f"{E_CARD} <b>MODE EDIT DATA PARTNER</b>\n\n"
        f"&gt; {E_ARROW} Silakan kirimkan data <b>{field_labels[tipe]}</b> melalui pesan chat untuk memperbarui partner ini.\n"
        f"&gt; <i>Ketik /cancel jika ingin membatalkan.</i>"
    )
    msg = await event.get_message()
    reply_target = msg.reply_to_msg_id if (not event.is_private and msg) else None
    await bot.send_message(event.chat_id, txt, parse_mode='html', reply_to=reply_target)
    await event.answer()

@bot.on(events.CallbackQuery(pattern=r'^pt_add_start$'))
async def callback_add_start(event):
    if event.sender_id != OWNER_ID and event.chat_id != LOG_GROUP_ID:
        return await event.answer("⚠️ Tidak ada akses!", alert=True)
    add_pt_state[event.sender_id] = {"step": "input_nama"}
    txt = (
        f"{E_CLOVER} <b>TAMBAH PARTNER BARU (TAHAP 1/6)</b>\n\n"
        f"&gt; {E_ARROW} Silakan masukkan <b>Nama Partner (PT / Nama GC)</b>:\n"
        "&gt; <i>Ketik /cancel jika ingin membatalkan.</i>"
    )
    msg = await event.get_message()
    reply_target = msg.reply_to_msg_id if (not event.is_private and msg) else None
    await bot.send_message(event.chat_id, txt, parse_mode='html', reply_to=reply_target)
    await event.answer()

@bot.on(events.NewMessage(incoming=True))
async def handle_multistep_input(event):
    global PARTNERS_DICT
    if not event.is_private and event.chat_id != LOG_GROUP_ID: return
    user_id = event.sender_id
    if user_id not in add_pt_state: return
    
    user_text = event.text.strip()
    if user_text.startswith("/cancel"): return
    
    state = add_pt_state[user_id]
    step = state.get("step")
    
    if step == "input_nama":
        state["nama"] = user_text
        state["step"] = "input_link"
        txt = (
            f"{E_CLOVER} <b>TAMBAH PARTNER BARU (TAHAP 2/6)</b>\n\n"
            f"&gt; {E_ARROW} Masukkan <b>Link Partner (Link GC)</b> berawalan http atau t.me:"
        )
        await reply_in_topic(event, txt)
        
    elif step == "input_link":
        if not user_text.startswith(("http", "t.me")):
            return await reply_in_topic(event, "&gt; ⚠️ Link tidak valid! Harus diawali http atau t.me. Silakan kirim ulang:")
        if user_text in PARTNERS_DICT:
            return await reply_in_topic(event, "&gt; ⚠️ Link tersebut sudah terdaftar! Silakan kirim link lain:")
        state["link"] = user_text
        state["step"] = "input_bot"
        txt = (
            f"{E_CLOVER} <b>TAMBAH PARTNER BARU (TAHAP 3/6)</b>\n\n"
            f"&gt; {E_BOT} Masukkan <b>Nama Bot</b> pendukung:"
        )
        await reply_in_topic(event, txt)
        
    elif step == "input_bot":
        state["bot"] = user_text
        state["step"] = "input_ch"
        txt = (
            f"{E_CLOVER} <b>TAMBAH PARTNER BARU (TAHAP 4/6)</b>\n\n"
            f"&gt; {E_CARD} Masukkan <b>Link Channel (CH)</b>:"
        )
        await reply_in_topic(event, txt)
        
    elif step == "input_ch":
        state["ch"] = user_text
        state["step"] = "input_pj1"
        txt = (
            f"{E_CLOVER} <b>TAMBAH PARTNER BARU (TAHAP 5/6)</b>\n\n"
            "&gt; 👮 Masukkan Username <b>Penanggung Jawab 1 (PJ 1)</b>:"
        )
        await reply_in_topic(event, txt)
        
    elif step == "input_pj1":
        state["pj1"] = user_text
        state["step"] = "input_pj2"
        txt = (
            f"{E_CLOVER} <b>TAMBAH PARTNER BARU (TAHAP 6/6 - TERAKHIR)</b>\n\n"
            "&gt; 👮 Masukkan Username <b>Penanggung Jawab 2 (PJ 2)</b>:"
        )
        await reply_in_topic(event, txt)
        
    elif step == "input_pj2":
        state["pj2"] = user_text
        
        PARTNERS_DICT[state["link"]] = {
            "nama": state["nama"],
            "bot": state["bot"],
            "ch": state["ch"],
            "pj1": state["pj1"],
            "pj2": state["pj2"]
        }
        save_partners(PARTNERS_DICT)
        del add_pt_state[user_id]
        
        txt_done = (
            f"{E_SPARKLE} <b>PARTNER BERHASIL DITAMBAHKAN!</b>\n\n"
            f"&gt; {E_CLOVER} <b>Nama GC :</b> {html.escape(state['nama'])}\n"
            f"&gt; {E_ARROW} <b>Link GC :</b> {html.escape(state['link'])}\n"
            f"&gt; {E_BOT} <b>Bot :</b> {html.escape(state['bot'])}\n"
            f"&gt; {E_CARD} <b>CH :</b> {html.escape(state['ch'])}\n"
            f"&gt; 👮 <b>PJ 1 :</b> {html.escape(state['pj1'])}\n"
            f"&gt; 👮 <b>PJ 2 :</b> {html.escape(state['pj2'])}\n\n"
            "Silakan panggil kembali <code>/lpt</code> untuk melihat list."
        )
        await reply_in_topic(event, txt_done)

    elif step.startswith("edit_"):
        parts = step.split("_")
        tipe = parts[1]
        idx = state["idx"]
        keys = list(PARTNERS_DICT.keys())
        
        if 0 <= idx < len(keys):
            old_link = keys[idx]
            old_data = PARTNERS_DICT[old_link]
            
            if not isinstance(old_data, dict):
                old_data = {"nama": old_data, "bot": "-", "ch": "-", "pj1": "-", "pj2": "-"}
                
            if tipe == "link":
                if not user_text.startswith(("http", "t.me")):
                    return await reply_in_topic(event, "&gt; ⚠️ Link tidak valid! Harus diawali http atau t.me. Silakan kirim ulang:")
                if user_text != old_link and user_text in PARTNERS_DICT:
                    return await reply_in_topic(event, "&gt; ⚠️ Link tersebut sudah terdaftar! Silakan kirim link lain:")
                del PARTNERS_DICT[old_link]
                PARTNERS_DICT[user_text] = old_data
            else:
                old_data[tipe] = user_text
                PARTNERS_DICT[old_link] = old_data
                
            save_partners(PARTNERS_DICT)
            del add_pt_state[user_id]
            
            txt_success = (
                f"{E_SPARKLE} <b>PERUBAHAN BERHASIL DISIMPAN!</b>\n\n"
                f"&gt; {E_CARD} Data <b>{tipe.upper()}</b> berhasil dimodifikasi. Silakan panggil ulang perintah <code>/lpt</code> untuk melihat pembaruan."
            )
            await reply_in_topic(event, txt_success)

@bot.on(events.NewMessage(pattern=r'(?i)^/end(?:@\w+)?\s*$'))
async def end_tagall(event):
    global stop_current_tagall, is_processing
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    if not is_processing and MANUAL_STATE["running"] <= 0:
        return await reply_in_topic(event, f"&gt; {E_TIME} Tidak ada proses tagall yang sedang berjalan.")
    if is_processing:
        stop_current_tagall = True
    if MANUAL_STATE["running"] > 0:
        MANUAL_STATE["stop"] = True
    await reply_in_topic(event, "&gt; 🛑 Menghentikan proses tagall saat ini...")

@bot.on(events.NewMessage(pattern=r'(?i)^/ping(?:@\w+)?\s*$'))
async def ping_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    t0 = time.time()
    msg = await reply_in_topic(event, "🏓 Pong...")
    ms = int((time.time() - t0) * 1000)
    up = int(time.time() - START_TIME)
    d, rem = divmod(up, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    await bot.edit_message(
        event.chat_id, msg.id,
        f"🏓 <b>PONG!</b>\n\n"
        f"&gt; {E_TIME} <b>RESPON :</b> <code>{ms} ms</code>\n"
        f"&gt; {E_CAL} <b>UPTIME :</b> <code>{d}h {h}j {m}m {s}d</code>\n"
        f"&gt; {E_BOT} <b>ANTREAN :</b> <code>{tagall_queue.qsize()}</code>",
        parse_mode='html'
    )

@bot.on(events.NewMessage(pattern=r'(?i)^/reload(?:@\w+)?\s*$'))
async def reload_command(event):
    global PARTNERS_DICT, TMO_SCHEDULE, CLOSE_AUTO_SCHEDULE, BOT_USERS, HISTORY, STATS
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    PARTNERS_DICT = load_partners()
    TMO_SCHEDULE = load_tmo_schedule()
    CLOSE_AUTO_SCHEDULE = load_close_auto()
    BOT_USERS = load_users()
    h = _load_json(HISTORY_FILE, [])
    HISTORY = h if isinstance(h, list) else []
    s = _load_json(STATS_FILE, {})
    if isinstance(s, dict):
        STATS = s
        for _k in ("gcast_runs", "gcast_sent", "gcast_failed"):
            STATS.setdefault(_k, 0)
    JOIN_CACHE.clear()
    await reply_in_topic(
        event,
        f"{E_SPARKLE} <b>RELOAD BERHASIL!</b>\n\n"
        f"&gt; {E_CLOVER} <b>PARTNER :</b> <code>{len(PARTNERS_DICT)}</code>\n"
        f"&gt; {E_CARD} <b>USER BOT :</b> <code>{len(BOT_USERS)}</code>\n"
        f"&gt; {E_TIME} <b>TMO :</b> <code>{tmo_days_text(TMO_SCHEDULE['days']) if TMO_SCHEDULE['days'] else 'Nonaktif'}</code>\n"
        f"&gt; {E_CAL} <b>CLOSE AUTO :</b> <code>{close_auto_days_text(CLOSE_AUTO_SCHEDULE['days'])}</code>"
    )

@bot.on(events.NewMessage(pattern=r'(?i)^/stats(?:@\w+)?\s*$'))
async def stats_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    today = datetime.now(TZ).strftime("%Y-%m-%d")
    today_items = [x for x in HISTORY if str(x.get("ts", "")).startswith(today)]
    oto = sum(1 for x in today_items if x.get("jenis") == "otomatis")
    man = sum(1 for x in today_items if x.get("jenis") == "manual")
    up = int(time.time() - START_TIME)
    d, rem = divmod(up, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    active_tmo, tmo_end = tmo_status()
    tmo_txt = f"Aktif sampai {tmo_end.strftime('%H:%M')} WIB" if active_tmo else "Tidak aktif"
    close_txt = "Ditutup hari ini" if auto_tagall_closed() else "Dibuka"
    await reply_in_topic(
        event,
        f"{E_SPARKLE} <b>STATISTIK BOT</b>\n\n"
        f"&gt; {E_CARD} <b>USER BOT :</b> <code>{len(BOT_USERS)}</code>\n"
        f"&gt; {E_CLOVER} <b>PARTNER :</b> <code>{len(PARTNERS_DICT)}</code>\n"
        f"&gt; {E_ARROW} <b>TAGALL HARI INI :</b> <code>{len(today_items)}</code> (otomatis {oto}, manual {man})\n"
        f"&gt; {E_ARROW} <b>TOTAL RIWAYAT :</b> <code>{len(HISTORY)}</code>\n"
        f"&gt; {E_BOT} <b>GCAST :</b> <code>{STATS.get('gcast_runs', 0)}</code>x, terkirim <code>{STATS.get('gcast_sent', 0)}</code>, gagal <code>{STATS.get('gcast_failed', 0)}</code>\n"
        f"&gt; {E_TIME} <b>TMO :</b> {tmo_txt}\n"
        f"&gt; {E_CAL} <b>TAGALL OTOMATIS :</b> {close_txt}\n"
        f"&gt; {E_BOT} <b>ANTREAN :</b> <code>{tagall_queue.qsize()}</code>\n"
        f"&gt; {E_CAL} <b>UPTIME :</b> <code>{d}h {h}j {m}m {s}d</code>"
    )

@bot.on(events.NewMessage(pattern=r'(?i)^/riwayat(?:@\w+)?(?:\s+(\d+))?\s*$'))
async def riwayat_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    n = int(event.pattern_match.group(1) or 10)
    n = max(1, min(n, 30))
    items = HISTORY[-n:][::-1]
    if not items:
        return await reply_in_topic(event, f"&gt; {E_TIME} Belum ada riwayat tagall.")
    lines = []
    for i, x in enumerate(items, start=1):
        lines.append(
            f"<b>{i}. {html.escape(str(x.get('partner', '-')).upper())}</b> ({html.escape(str(x.get('jenis', '-')))})\n"
            f"&gt; {E_BOT} {html.escape(str(x.get('nama', '-')))} (<code>{x.get('user_id', '-')}</code>)\n"
            f"&gt; {E_CAL} {html.escape(str(x.get('ts', '-')))}\n"
            f"&gt; {E_CARD} Member: <code>{x.get('jumlah', 0)}</code> - {html.escape(str(x.get('status', '-')))}"
        )
    await reply_in_topic(event, f"{E_SPARKLE} <b>RIWAYAT TAGALL ({len(items)} TERAKHIR)</b>\n\n" + "\n\n".join(lines))

@bot.on(events.NewMessage(pattern=r"(?i)^/tmoset(?:\s+(.+))?$"))
async def tmo_set_command(event):
    global TMO_SCHEDULE
    if event.sender_id != OWNER_ID or (not event.is_private and event.chat_id != LOG_GROUP_ID):
        return
    raw = event.pattern_match.group(1)
    if not raw:
        return await reply_in_topic(
            event,
            "<b>JADWAL TMO</b>\n"
            f"&gt; Hari: <code>{tmo_days_text(TMO_SCHEDULE['days'])}</code>\n"
            f"&gt; Jam: <code>{TMO_SCHEDULE['start']}-{TMO_SCHEDULE['end']} WIB</code>\n\n"
            "Format ubah: <code>/tmoset Senin,Rabu,Kamis,Jumat 19:30-20:30</code>"
        )
    try:
        match = re.fullmatch(r"(.+?)\s+(\d{2}:\d{2})-(\d{2}:\d{2})", raw.strip(), re.I)
        if not match:
            raise ValueError
        day_tokens = [x.strip().lower() for x in re.split(r"[,; ]+", match.group(1)) if x.strip()]
        days = sorted(set(DAY_NAMES[x] for x in day_tokens))
        start, end = match.group(2), match.group(3)
        start_t, end_t = parse_hhmm(start), parse_hhmm(end)
        if start_t >= end_t:
            return await reply_in_topic(event, "⚠️ Jam mulai harus lebih awal dari jam selesai (jadwal melewati tengah malam belum didukung).")
        TMO_SCHEDULE = {"days": days, "start": start, "end": end}
        save_tmo_schedule(TMO_SCHEDULE)
        await reply_in_topic(event, f"✅ Jadwal TMO disimpan: <b>{tmo_days_text(days)}</b>, <code>{start}-{end} WIB</code>.")
    except (ValueError, KeyError):
        await reply_in_topic(event, "Format salah. Contoh: <code>/tmoset Senin,Rabu,Kamis,Jumat 19:30-20:30</code>")

@bot.on(events.NewMessage(pattern=r"(?i)^/tmooff$"))
async def tmo_off_command(event):
    global TMO_SCHEDULE
    if event.sender_id != OWNER_ID or (not event.is_private and event.chat_id != LOG_GROUP_ID):
        return
    TMO_SCHEDULE = {"days": [], "start": "19:30", "end": "20:30"}
    save_tmo_schedule(TMO_SCHEDULE)
    await reply_in_topic(event, "✅ Jadwal TMO dinonaktifkan.")

@bot.on(events.NewMessage(pattern=r"(?i)^/closeautoset(?:\s+(.+))?$"))
async def close_auto_set_command(event):
    global CLOSE_AUTO_SCHEDULE
    if event.sender_id != OWNER_ID or (not event.is_private and event.chat_id != LOG_GROUP_ID):
        return
    raw = event.pattern_match.group(1)
    if not raw:
        return await reply_in_topic(
            event,
            "<b>JADWAL CLOSE TAGALL OTOMATIS</b>\n"
            f"&gt; Hari ditutup: <code>{close_auto_days_text(CLOSE_AUTO_SCHEDULE['days'])}</code>\n\n"
            "Atur hari: <code>/closeautoset Selasa,Sabtu,Minggu</code>\n"
            "Hari tersebut semua permintaan tagall akan ditutup, bukan dimasukkan antrean."
        )
    try:
        day_tokens = [x.strip().lower() for x in re.split(r"[,; ]+", raw.strip()) if x.strip()]
        if not day_tokens:
            raise ValueError
        days = sorted(set(DAY_NAMES[x] for x in day_tokens))
        CLOSE_AUTO_SCHEDULE = {"days": days}
        save_close_auto(CLOSE_AUTO_SCHEDULE)
        await reply_in_topic(
            event,
            f"✅ Close tagall otomatis aktif pada: <b>{tmo_days_text(days)}</b>.\n"
            "Permintaan partner dan /tagall publik akan ditolak pada hari tersebut."
        )
    except (ValueError, KeyError):
        await reply_in_topic(event, "Format salah. Contoh: <code>/closeautoset Selasa,Sabtu,Minggu</code>")

@bot.on(events.NewMessage(pattern=r"(?i)^/closeautooff$"))
async def close_auto_off_command(event):
    global CLOSE_AUTO_SCHEDULE
    if event.sender_id != OWNER_ID or (not event.is_private and event.chat_id != LOG_GROUP_ID):
        return
    CLOSE_AUTO_SCHEDULE = {"days": []}
    save_close_auto(CLOSE_AUTO_SCHEDULE)
    await reply_in_topic(event, "✅ Close tagall otomatis dinonaktifkan.")

async def _process_queue_impl():
    global is_processing, stop_current_tagall
    is_processing = True
    while not tagall_queue.empty():
        task = await tagall_queue.get()
        await wait_until_tmo_ends()
        pemicu, teks, mitra, nama_pt, nama, user = task['p'], task['t'], task['m'], task['pt'], task['n'], task['u']
        v_bot, v_ch, v_pj1, v_pj2 = task['bot'], task['ch'], task['pj1'], task['pj2']
        
        stop_current_tagall = False
        try:
            await bot.send_message(pemicu, f"&gt; {E_ARROW} <b>GILIRAN ANDA DIMULAI!</b> {E_SPARKLE}", parse_mode='html')
        except: pass
        
        first_tag_id = None
        try:
            chat = await bot.get_entity(TARGET_GROUP_ID)
            i_msg = await bot.send_message(
                TARGET_GROUP_ID,
                f"{E_SPARKLE} <b>TAGALL DIMULAI</b> {E_CLOVER}\n{E_BOT} <b>GROUP:</b> {html.escape(chat.title)}",
                link_preview=False,
                parse_mode='html'
            )
            ids = [i_msg.id]
            first_tag_id = i_msg.id
        except:
            tagall_queue.task_done()
            continue
            
        w_start = datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S")
        log_start = build_log_start(nama, user, pemicu, w_start, mitra, teks)
        try:
            await send_to_log(log_start, link_preview=False)
        except: pass
        
        mentions = []
        try:
            async for u in bot.iter_participants(TARGET_GROUP_ID):
                if not u.bot:
                    prem_icon = random.choice(PREM_MENTION_EMOJIS)
                    mentions.append(f'<a href="tg://user?id={u.id}">{prem_icon}</a>')
        except: pass
        
        if not mentions:
            tagall_queue.task_done()
            continue
            
        chunks = [mentions[i:i + 10] for i in range(0, len(mentions), 10)]
        t_start = time.time()
        l_sent = False
        w_habis = False
        
        safe_teks = html.escape(teks)
        safe_pt = html.escape(nama_pt.upper())
        
        tmo_interrupted = False
        for chunk in chunks:
            if stop_current_tagall:
                break
            active_tmo, _ = tmo_status()
            if active_tmo:
                tmo_interrupted = True
                stop_current_tagall = True
                break
            selisih = int(time.time() - t_start)
            if selisih not in range(0, 300):
                w_habis = True
                break
            
            pesan_tagall = (
                f"{E_SPARKLE} <b>INFO PARTNER ({safe_pt})</b> {E_CLOVER}\n\n"
                f"{E_ARROW} {safe_teks}\n\n"
                + " ".join(chunk)
            )
            
            try:
                m_tag = await bot.send_message(TARGET_GROUP_ID, pesan_tagall, parse_mode='html', link_preview=False)
                ids.append(m_tag.id)
            except FloodWaitError as e:
                await asyncio.sleep(e.seconds + 1)
                try:
                    m_tag = await bot.send_message(TARGET_GROUP_ID, pesan_tagall, parse_mode='html', link_preview=False)
                    ids.append(m_tag.id)
                except: pass
            except: pass
            
            await asyncio.sleep(1.2)
            
            if selisih not in range(0, 60) and not l_sent:
                try:
                    await bot.send_message(pemicu, f"&gt; {E_TIME} <b>BERJALAN 1 MENIT!</b>", parse_mode='html')
                    l_sent = True
                except: pass
                
        w_end = datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S")
        t_txt = "Ditunda karena jadwal TMO" if tmo_interrupted else ("Dihentikan Paksa (/end)" if stop_current_tagall else ("Selesai (Limit 5m)" if w_habis else "Selesai"))
        
        try:
            s_msg = await bot.send_message(
                TARGET_GROUP_ID,
                f"{E_SPARKLE} <b>{t_txt}!</b> {E_TIME} Pesan sampah dihapus dalam 5 menit...",
                parse_mode='html'
            )
            ids.append(s_msg.id)
        except: pass
        
        log_done = build_log_done(nama, mitra, t_txt, w_end, teks)
        try:
            await send_to_log(log_done, link_preview=False)
        except: pass
        
        clean_group_id = str(TARGET_GROUP_ID).replace('-100', '')
        link_ke_grup_anda = f"https://t.me/c/{clean_group_id}/{first_tag_id}" if first_tag_id else mitra
        struk = build_struk(nama, nama_pt, mitra, len(mentions), v_pj1, v_pj2, v_bot, v_ch)
        try:
            await bot.send_message(
                pemicu, 
                struk, 
                parse_mode='html', 
                link_preview=True, 
                buttons=[
                    [Button.url("Lihat Hasil ↗️", url=link_ke_grup_anda)]
                ]
            )
        except: pass
        
        add_history("otomatis", pemicu, f"{nama} (@{user})", nama_pt, len(mentions), t_txt)
        tagall_queue.task_done()
        asyncio.create_task(clean_delayed(ids))
        if tmo_interrupted:
            await tagall_queue.put(task)
            await asyncio.sleep(1)
    is_processing = False

async def process_queue():
    global is_processing
    try:
        await _process_queue_impl()
    except Exception as e:
        is_processing = False
        await report_error("process_queue", e)

async def clean_delayed(ids):
    await asyncio.sleep(300)
    try:
        await bot.delete_messages(TARGET_GROUP_ID, ids)
        await send_to_log(f"&gt; {E_SPARKLE} <b>BERSIH:</b> {len(ids)} pesan sampah tagall telah dihapus!")
    except: pass

@bot.on(events.NewMessage(incoming=True))
async def handle_public_auto_tagall(event):
    if not event.is_private or event.text.startswith("/"): return
    await remember_user(event)
    if event.sender_id in LIVE_USERS: return
    if event.sender_id in add_pt_state: return
    
    urls = re.findall(r'(https?://\S+|t\.me/\S+)', event.text)
    if not urls: return

    if auto_tagall_closed():
        return await event.respond(
            "🔒 <b>TAGALL DITUTUP OTOMATIS</b>\n\n"
            "&gt; Hari ini layanan tagall sedang ditutup sesuai jadwal.\n"
            "&gt; Silakan ajukan kembali pada hari layanan dibuka.",
            parse_mode='html'
        )

    # Cek wajib join public grup terlebih dahulu
    is_joined = await check_user_joined(event.sender_id)
    if not is_joined:
        join_url = await get_public_join_url()
        return await event.respond(
            f"{E_BOT} <b>WAJIB JOIN GRUP TERLEBIH DAHULU</b> {E_SPARKLE}\n\n"
            f"&gt; {E_CLOVER} Maaf, untuk menggunakan layanan bot tagall, Anda diwajibkan bergabung ke grup publik resmi kami terlebih dahulu.\n"
            f"&gt; {E_ARROW} Silakan klik tombol <b>Join Grup</b> di bawah ini, lalu tekan <b>Cek Lagi</b> atau kirim ulang pesan tagall Anda.",
            buttons=[
                [Button.url("📢 Join Grup", url=join_url)],
                [Button.inline("🔄 Cek Lagi (Verifikasi)", data="check_fsub")]
            ],
            parse_mode='html'
        )

    v_link, v_name, v_bot, v_ch, v_pj1, v_pj2 = "", "", "", "", "", ""
    for url in urls:
        clean = url.strip().rstrip(".,;)")
        if clean in PARTNERS_DICT:
            v_link = clean
            pd = PARTNERS_DICT[clean]
            if isinstance(pd, dict):
                v_name = pd.get('nama', 'Tanpa Nama')
                v_bot = pd.get('bot', '-')
                v_ch = pd.get('ch', '-')
                v_pj1 = pd.get('pj1', '-')
                v_pj2 = pd.get('pj2', '-')
            else:
                v_name = pd
                v_bot, v_ch, v_pj1, v_pj2 = "-", "-", "-", "-"
            break
            
    if not v_link:
        return await event.respond(
            "❌ <b>LINK TIDAK TERDAFTAR</b>\n\n"
            f"&gt; {E_CLOVER} Mohon maaf, link yang Anda kirimkan belum terdata sebagai mitra resmi kami.",
            parse_mode='html'
        )
        
    s = await event.get_sender()
    n = s.first_name if s.first_name else "User"
    u = s.username if s.username else "tidak_ada"
    q_idx = tagall_queue.qsize()
    
    await tagall_queue.put({
        'p': event.sender_id, 't': event.text, 'm': v_link, 'pt': v_name, 'n': n, 'u': u,
        'bot': v_bot, 'ch': v_ch, 'pj1': v_pj1, 'pj2': v_pj2
    })
    
    active_tmo, tmo_end = tmo_status()
    if active_tmo:
        await event.respond(
            f"{E_TIME} <b>GC SEDANG TMO</b>\n\n"
            f"&gt; Grup sedang TMO sampai <b>{tmo_end.strftime('%H:%M')} WIB</b>.\n"
            f"&gt; Permintaan Anda tetap masuk antrean dan akan di-tagall setelah TMO selesai.",
            parse_mode='html'
        )
        if not is_processing:
            asyncio.create_task(process_queue())
    elif is_processing:
        await event.respond(
            f"{E_TIME} <b>ANTREAN DITERIMA</b>\n\n"
            f"&gt; {E_CAL} Permintaan Anda telah dimasukkan ke dalam barisan antrean nomor ke-<b>{q_idx + 1}</b>.",
            parse_mode='html'
        )
    else:
        await event.respond(
            f"{E_SPARKLE} <b>TERVERIFIKASI!</b>\n\n"
            f"&gt; {E_ARROW} Link valid! Memulai bot tagall...",
            parse_mode='html'
        )
        asyncio.create_task(process_queue())


MANUAL_TAGALL_COOLDOWN = {}

@bot.on(events.NewMessage(pattern=r"(?i)^/tagall(?:@\w+)?\s*$"))
async def public_tagall_command(event):
    if event.is_private:
        return
    if not await is_public_group(event.chat_id):
        return await reply_in_topic(event, f"⚠️ Grup ini bukan grup publik yang diatur. ID grup ini: <code>{event.chat_id}</code>")
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    now = time.time()
    last = MANUAL_TAGALL_COOLDOWN.get(event.sender_id, 0)
    if now - last < 60:
        return await reply_in_topic(event, "⏳ Tunggu 60 detik sebelum meminta tagall manual lagi.")
    MANUAL_TAGALL_COOLDOWN[event.sender_id] = now
    buttons = [
        [Button.inline("3m", data=f"mtag_{event.sender_id}_3"),
         Button.inline("5m", data=f"mtag_{event.sender_id}_5"),
         Button.inline("10m", data=f"mtag_{event.sender_id}_10"),
         Button.inline("15m", data=f"mtag_{event.sender_id}_15")],
        [Button.inline("30m", data=f"mtag_{event.sender_id}_30"),
         Button.inline("60m", data=f"mtag_{event.sender_id}_60"),
         Button.inline("90m", data=f"mtag_{event.sender_id}_90"),
         Button.inline("❌", data=f"mtag_cancel_{event.sender_id}")]
    ]
    await reply_in_topic(
        event,
        "📣 <b>TAGALL MANUAL</b>\n\nPilih waktu penyimpanan pesan tagall. Pesan juga bisa dihapus lebih cepat dengan tombol hapus.",
        buttons=buttons
    )

@bot.on(events.CallbackQuery(pattern=r"^mtag_cancel_(\d+)$"))
async def manual_tagall_cancel(event):
    owner_id = int(event.pattern_match.group(1))
    if event.sender_id != owner_id:
        return await event.answer("Tombol ini milik peminta tagall.", alert=True)
    await event.edit("❌ Permintaan tagall manual dibatalkan.", buttons=None)

@bot.on(events.CallbackQuery(pattern=r"^mtag_(\d+)_(3|5|10|15|30|60|90)$"))
async def manual_tagall_start(event):
    owner_id = int(event.pattern_match.group(1))
    duration = int(event.pattern_match.group(2))
    if event.sender_id != owner_id:
        return await event.answer("Tombol ini milik peminta tagall.", alert=True)
    if not await is_public_group(event.chat_id):
        return await event.answer("Fitur ini hanya untuk grup publik.", alert=True)
    if not await is_bot_admin(event.sender_id):
        return await event.answer("Khusus admin.", alert=True)
    await event.edit(f"📣 Tagall manual diproses. Pesan akan dihapus dalam {duration} menit.", buttons=None)
    asyncio.create_task(run_manual_tagall(event.chat_id, owner_id, duration))

async def run_manual_tagall(chat_id, owner_id, duration):
    message_ids = []
    if MANUAL_STATE["running"] <= 0:
        MANUAL_STATE["stop"] = False
    MANUAL_STATE["running"] += 1
    counted_done = [False]
    try:
        members = []
        async for user in bot.iter_participants(chat_id):
            if not user.bot:
                members.append(user.id)
        if not members:
            return
        for idx in range(0, len(members), 10):
            if MANUAL_STATE["stop"]:
                break
            chunk = members[idx:idx + 10]
            text = "📣 <b>TAGALL MANUAL</b>\n\n" + " ".join(
                f'<a href="tg://user?id={uid}">👤</a>' for uid in chunk
            )
            msg = await bot.send_message(chat_id, text, parse_mode="html")
            message_ids.append(msg.id)
            await asyncio.sleep(1.5)
        was_stopped = MANUAL_STATE["stop"]
        if not counted_done[0]:
            counted_done[0] = True
            MANUAL_STATE["running"] = max(0, MANUAL_STATE["running"] - 1)
            if MANUAL_STATE["running"] == 0:
                MANUAL_STATE["stop"] = False
        if not message_ids:
            return
        control = await bot.send_message(
            chat_id,
            f"✅ Tagall manual terkirim. Pesan akan dibersihkan dalam {duration} menit.",
            buttons=[[Button.inline("🗑 Hapus sekarang", data=f"mtagdel_{owner_id}_{message_ids[0]}")]],
            parse_mode="html"
        )
        message_ids.append(control.id)
        try:
            who = await bot.get_entity(owner_id)
            who_name = (who.first_name or "User") + (f" (@{who.username})" if getattr(who, "username", None) else "")
        except Exception:
            who_name = str(owner_id)
        add_history("manual", owner_id, who_name, "-", len(members), "Dihentikan (/end)" if was_stopped else "Selesai")
        MANUAL_TAGALL_IDS[message_ids[0]] = message_ids[:]
        await asyncio.sleep(duration * 60)
        try:
            await bot.delete_messages(chat_id, message_ids)
        except Exception:
            pass
        MANUAL_TAGALL_IDS.pop(message_ids[0], None)
    except FloodWaitError as e:
        await asyncio.sleep(e.seconds + 1)
    except Exception as e:
        print(f"[MANUAL TAGALL] {e}")
        await report_error("run_manual_tagall", e)
        try:
            await bot.send_message(chat_id, f"❌ Tagall manual gagal: <code>{html.escape(str(e))}</code>", parse_mode="html")
        except Exception:
            pass
    finally:
        if not counted_done[0]:
            counted_done[0] = True
            MANUAL_STATE["running"] = max(0, MANUAL_STATE["running"] - 1)
            if MANUAL_STATE["running"] == 0:
                MANUAL_STATE["stop"] = False

@bot.on(events.CallbackQuery(pattern=r"^mtagdel_(\d+)_(\d+)$"))
async def manual_tagall_delete(event):
    owner_id = int(event.pattern_match.group(1))
    first_id = int(event.pattern_match.group(2))
    if event.sender_id != owner_id and not await is_bot_admin(event.sender_id):
        return await event.answer("Tombol hapus ini khusus admin.", alert=True)
    try:
        ids = MANUAL_TAGALL_IDS.pop(first_id, [first_id])
        await bot.delete_messages(event.chat_id, ids)
        await event.answer("Semua pesan tagall manual dihapus.")
    except Exception:
        await event.answer("Tidak bisa menghapus pesan ini.", alert=True)


@bot.on(events.NewMessage(pattern=r"(?is)^/gcast(?:@\w+)?(?:\s+(.+))?$"))
async def gcast_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    reply = await event.get_reply_message()
    raw = event.pattern_match.group(1)
    if not reply and not raw:
        return await reply_in_topic(
            event,
            f"{E_BOT} <b>GCAST / BROADCAST</b>\n\n"
            "&gt; Kirim: <code>/gcast teks pesan</code>\n"
            "&gt; Atau reply pesan/media lalu ketik <code>/gcast</code>\n"
            f"&gt; Total penerima: <code>{len(BOT_USERS)}</code> user"
        )
    targets = list(BOT_USERS)
    if not targets:
        return await reply_in_topic(event, "⚠️ <b>Belum ada user yang pernah memulai bot.</b>")
    await reply_in_topic(event, f"{E_TIME} <b>Broadcast dimulai ke {len(targets)} user...</b>")
    asyncio.create_task(run_gcast(event, targets, reply, raw))

GCAST_ERR_FILE = os.path.join(DATA_DIR, "gcast_errors.json")
GCAST_ERR = _load_json(GCAST_ERR_FILE, {})
if not isinstance(GCAST_ERR, dict):
    GCAST_ERR = {}

async def _gcast_one(uid, reply, raw):
    target = gcast_target(uid)
    if reply:
        await bot.send_message(target, reply)
        return
    try:
        await bot.send_message(target, raw, parse_mode='html', link_preview=False)
    except (FloodWaitError, UserIsBlockedError, InputUserDeactivatedError, PeerIdInvalidError, ValueError):
        raise
    except Exception:
        await bot.send_message(target, raw, parse_mode=None, link_preview=False)

async def run_gcast(event, targets, reply, raw):
    try:
        await _run_gcast_impl(event, targets, reply, raw)
    except Exception as e:
        await report_error("run_gcast", e)

def _err_label(e):
    if isinstance(e, UserIsBlockedError):
        return "Memblokir bot"
    if isinstance(e, InputUserDeactivatedError):
        return "Akun dihapus"
    if isinstance(e, PeerIdInvalidError):
        return "ID tidak valid"
    if isinstance(e, ValueError):
        return "Entity user tidak ditemukan (belum ada access hash)"
    return type(e).__name__

async def _run_gcast_impl(event, targets, reply, raw):
    sent = 0
    failed_list = []
    errors = {}
    def note(uid, e):
        label = _err_label(e)
        failed_list.append((uid, label))
        d = errors.setdefault(label, {"type": type(e).__name__, "msg": str(e)[:200], "count": 0, "sample": []})
        d["count"] += 1
        if len(d["sample"]) < 5:
            d["sample"].append(uid)
    for uid in targets:
        try:
            await _gcast_one(uid, reply, raw)
            sent += 1
        except FloodWaitError as e:
            await asyncio.sleep(e.seconds + 1)
            try:
                await _gcast_one(uid, reply, raw)
                sent += 1
            except Exception as e2:
                note(uid, e2)
        except (UserIsBlockedError, InputUserDeactivatedError, PeerIdInvalidError) as e:
            note(uid, e)
            BOT_USERS.discard(uid)
        except Exception as e:
            note(uid, e)
        await asyncio.sleep(0.1)
    save_users()
    STATS["gcast_runs"] = STATS.get("gcast_runs", 0) + 1
    STATS["gcast_sent"] = STATS.get("gcast_sent", 0) + sent
    STATS["gcast_failed"] = STATS.get("gcast_failed", 0) + len(failed_list)
    _save_json(STATS_FILE, STATS)
    GCAST_ERR.clear()
    GCAST_ERR.update({
        "ts": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
        "total": len(targets), "sent": sent, "failed": len(failed_list), "errors": errors
    })
    _save_json(GCAST_ERR_FILE, GCAST_ERR)
    failed = len(failed_list)
    text = (
        f"{E_SPARKLE} <b>BROADCAST SELESAI</b>\n\n"
        f"&gt; {E_CARD} <b>TOTAL :</b> <code>{len(targets)}</code>\n"
        f"&gt; {E_ARROW} <b>TERKIRIM :</b> <code>{sent}</code>\n"
        f"&gt; ❌ <b>GAGAL :</b> <code>{failed}</code>"
    )
    if failed_list:
        shown = failed_list[:20]
        lines = "\n".join(
            f'&gt; <a href="tg://user?id={u}">{u}</a> - {html.escape(r)}' for u, r in shown
        )
        text += f"\n\n<b>USER GAGAL :</b>\n{lines}"
        if failed > 20:
            text += f"\n&gt; ... dan {failed - 20} lainnya (lihat file terlampir)"
        text += "\n\nKetik <code>/typeeror</code> untuk melihat detail penyebab."
    path = None
    if failed > 20:
        path = os.path.join(DATA_DIR, "gcast_gagal.txt")
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(f"{u} - {r}" for u, r in failed_list))
        except Exception:
            path = None
    try:
        await reply_in_topic(event, text, file=path)
    finally:
        if path and os.path.exists(path):
            os.remove(path)

@bot.on(events.NewMessage(pattern=r"(?i)^/typeeror(?:@\w+)?\s*$"))
async def typeerror_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    if not GCAST_ERR or not GCAST_ERR.get("errors"):
        return await reply_in_topic(event, f"&gt; {E_TIME} Belum ada data error gcast (belum pernah gcast, atau semua terkirim).")
    blocks = []
    for label, d in GCAST_ERR["errors"].items():
        samples = ", ".join(f"<code>{u}</code>" for u in d.get("sample", []))
        blocks.append(
            f"<b>{html.escape(label)}</b> - <code>{d.get('count', 0)}</code> user\n"
            f"&gt; <b>TIPE :</b> <code>{html.escape(str(d.get('type', '-')))}</code>\n"
            f"&gt; <b>PESAN :</b> <code>{html.escape(str(d.get('msg', '-')))}</code>\n"
            f"&gt; <b>CONTOH ID :</b> {samples}"
        )
    await reply_in_topic(
        event,
        f"{E_BOT} <b>DETAIL ERROR GCAST TERAKHIR</b>\n\n"
        f"&gt; {E_CAL} <b>WAKTU :</b> {GCAST_ERR.get('ts', '-')}\n"
        f"&gt; {E_CARD} <b>TOTAL :</b> <code>{GCAST_ERR.get('total', 0)}</code>, terkirim <code>{GCAST_ERR.get('sent', 0)}</code>, gagal <code>{GCAST_ERR.get('failed', 0)}</code>\n\n"
        + "\n\n".join(blocks)
    )

LIVE_MAP_FILE = os.path.join(DATA_DIR, "live_map.json")
LIVE_USERS_FILE = os.path.join(DATA_DIR, "live_users.json")
LIVE_MAP = _load_json(LIVE_MAP_FILE, {})
if not isinstance(LIVE_MAP, dict):
    LIVE_MAP = {}
_lu = _load_json(LIVE_USERS_FILE, [])
LIVE_USERS = set(int(x) for x in _lu) if isinstance(_lu, list) else set()

def live_save_map():
    while len(LIVE_MAP) > 3000:
        LIVE_MAP.pop(next(iter(LIVE_MAP)))
    _save_json(LIVE_MAP_FILE, LIVE_MAP)

def live_save_users():
    _save_json(LIVE_USERS_FILE, sorted(LIVE_USERS))

@bot.on(events.NewMessage(pattern=r"(?i)^/live(?:@\w+)?(?:\s+(on|off|stop|selesai))?\s*$"))
async def live_command(event):
    if not event.is_private:
        return
    if not LIVE_GROUP_ID:
        return await event.respond("⚠️ <b>Fitur live chat belum diaktifkan oleh owner.</b>", parse_mode='html')
    arg = (event.pattern_match.group(1) or "").lower()
    await remember_user(event)
    if arg in ("off", "stop", "selesai"):
        LIVE_USERS.discard(event.sender_id)
        live_save_users()
        return await event.respond("✅ <b>Live chat diakhiri.</b>", parse_mode='html')
    LIVE_USERS.add(event.sender_id)
    live_save_users()
    await event.respond(
        f"{E_SPARKLE} <b>LIVE CHAT AKTIF</b>\n\n"
        f"&gt; {E_ARROW} Kirim laporan atau pesan Anda sekarang, pesan akan diteruskan langsung ke admin.\n"
        f"&gt; {E_TIME} Balasan admin akan dikirim ke sini oleh bot.\n"
        f"&gt; {E_CLOVER} Ketik <code>/live off</code> atau tekan tombol di bawah untuk mengakhiri.",
        buttons=[[Button.inline("❌ Akhiri", data="live_off")]],
        parse_mode='html'
    )

@bot.on(events.CallbackQuery(pattern=r"^live_off$"))
async def live_off_callback(event):
    LIVE_USERS.discard(event.sender_id)
    live_save_users()
    await event.edit("✅ <b>Live chat diakhiri.</b>", buttons=None, parse_mode='html')

@bot.on(events.NewMessage(incoming=True))
async def live_user_message(event):
    if not event.is_private or event.sender_id not in LIVE_USERS or not LIVE_GROUP_ID:
        return
    if event.text and event.text.startswith("/"):
        return
    s = await event.get_sender()
    nama = html.escape(((s.first_name or "") + " " + (s.last_name or "")).strip() or "User")
    uname = f"@{html.escape(s.username)}" if getattr(s, "username", None) else "tidak ada"
    waktu = datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S")
    header = (
        f"{E_BOT} <b>LIVE CHAT</b>\n\n"
        f"&gt; {E_CLOVER} <b>NAMA :</b> {nama}\n"
        f"&gt; {E_CARD} <b>USER :</b> {uname}\n"
        f"&gt; {E_ARROW} <b>USER ID :</b> <code>{event.sender_id}</code>\n"
        f"&gt; {E_CAL} <b>WAKTU :</b> {waktu}\n\n"
        f'<a href="tg://user?id={event.sender_id}">Buka profil</a> - balas (reply) pesan ini untuk menjawab.'
    )
    topic = LIVE_TOPIC_ID if LIVE_TOPIC_ID > 0 else None
    h = await bot.send_message(LIVE_GROUP_ID, header, parse_mode='html', link_preview=False, reply_to=topic)
    c = await bot.send_message(LIVE_GROUP_ID, event.message, reply_to=h.id)
    LIVE_MAP[str(h.id)] = event.sender_id
    LIVE_MAP[str(c.id)] = event.sender_id
    live_save_map()

@bot.on(events.NewMessage(incoming=True))
async def live_admin_reply(event):
    if not LIVE_GROUP_ID or event.chat_id != LIVE_GROUP_ID or event.is_private:
        return
    if not event.is_reply:
        return
    if event.text and event.text.startswith("/"):
        return
    uid = LIVE_MAP.get(str(event.reply_to_msg_id))
    if not uid:
        return
    if not await is_bot_admin(event.sender_id):
        return
    try:
        await bot.send_message(uid, event.message)
        LIVE_MAP[str(event.id)] = uid
        live_save_map()
        await reply_in_topic(event, "✅ Terkirim ke user.")
    except (UserIsBlockedError, InputUserDeactivatedError, PeerIdInvalidError):
        LIVE_USERS.discard(uid)
        live_save_users()
        await reply_in_topic(event, "❌ Gagal: user memblokir bot atau akunnya tidak aktif.")


@bot.on(events.NewMessage(incoming=True))
async def capture_group_hash(event):
    if event.is_private or not event.sender_id:
        return
    if not await is_public_group(event.chat_id):
        return
    try:
        inp = await event.get_input_sender()
        h = getattr(inp, "access_hash", None)
        if h and USER_HASH.get(event.sender_id) != h:
            USER_HASH[event.sender_id] = h
            save_hashes()
    except Exception:
        pass

@bot.on(events.NewMessage(pattern=r"(?i)^/synchash(?:@\w+)?\s*$"))
async def synchash_command(event):
    if not event.is_private and event.chat_id != LOG_GROUP_ID and not await is_public_group(event.chat_id):
        return
    if not await is_bot_admin(event.sender_id):
        return await reply_in_topic(event, "⚠️ Perintah ini khusus admin.")
    await reply_in_topic(event, f"{E_TIME} <b>Menyinkronkan access hash dari anggota grup publik...</b>")
    found = 0
    fixed = 0
    try:
        entity = await get_public_group_entity()
        async for u in bot.iter_participants(entity):
            h = getattr(u, "access_hash", None)
            if not h or u.bot:
                continue
            found += 1
            if u.id in BOT_USERS and u.id not in USER_HASH:
                fixed += 1
            if USER_HASH.get(u.id) != h:
                USER_HASH[u.id] = h
        save_hashes()
    except Exception as e:
        await report_error("synchash", e)
        return await reply_in_topic(event, f"❌ Gagal sinkron: <code>{html.escape(str(e))}</code>")
    remaining = sum(1 for u in BOT_USERS if u not in USER_HASH)
    await reply_in_topic(
        event,
        f"{E_SPARKLE} <b>SINKRON HASH SELESAI</b>\n\n"
        f"&gt; {E_CARD} <b>ANGGOTA TERBACA :</b> <code>{found}</code>\n"
        f"&gt; {E_CLOVER} <b>USER BOT DIPULIHKAN :</b> <code>{fixed}</code>\n"
        f"&gt; {E_ARROW} <b>MASIH TANPA HASH :</b> <code>{remaining}</code> dari <code>{len(BOT_USERS)}</code> user"
    )


@bot.on(events.NewMessage(incoming=True))
async def capture_pm_user(event):
    if event.is_private and event.sender_id:
        await remember_user(event)

@bot.on(events.CallbackQuery())
async def capture_pm_callback(event):
    if event.is_private and event.sender_id:
        register_user(event.sender_id)


bot.run_until_disconnected()

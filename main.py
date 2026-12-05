import os, json, shutil, urllib.request, urllib.parse, flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Василий ИИ"
    page.bgcolor = "#0d0f15"
    page.theme_mode = ft.ThemeMode.DARK
    sb = os.path.join(os.getenv("FLET_APP_STORAGE_DATA") or os.path.expanduser("~"), "Vasya_Sandbox")
    try:
        os.makedirs(sb, exist_ok=True)
        if not os.listdir(sb): open(sb + "/readme.txt", "w", encoding="utf-8").write("Папка Василия")
    except Exception:
        sb = "/tmp/Vasya_Sandbox"; os.makedirs(sb, exist_ok=True)
    st = {"off": 0}
    chat = ft.ListView(expand=True, spacing=8, padding=10, auto_scroll=True)
    inp = ft.TextField(hint_text="Команда...", expand=True, border_radius=20, on_submit=lambda e: send(inp.value))
    ef = {"n": None}
    ed = ft.TextField(multiline=True, min_lines=10)
    def close_d(e=None): dlg.open = False; page.update()
    def save_d(e): open(sb + "/" + ef["n"], "w", encoding="utf-8").write(ed.value); close_d(); reply("✅ Сохранено")
    dlg = ft.AlertDialog(title=ft.Text("Файл"), content=ed, actions=[ft.ElevatedButton("Сохранить", on_click=save_d), ft.TextButton("Закрыть", on_click=close_d)])
    page.overlay.append(dlg)
    def open_f(fn):
        if fn.endswith(".zip"): reply("Архив в " + sb); return
        ef["n"] = fn; dlg.title = ft.Text(fn); ed.value = open(sb + "/" + fn, encoding="utf-8", errors="replace").read(); dlg.open = True; page.update()
    def reply(txt, files=None, chips=None):
        its = [ft.Text(txt, size=14)]
        if files: its.append(ft.Column([ft.ListTile(title=ft.Text("📄 " + f), on_click=lambda e, x=f: open_f(x)) for f in files]))
        if chips: its.append(ft.Row([ft.OutlinedButton(c, on_click=lambda e, x=c: send(x)) for c in chips], wrap=True))
        chat.controls.append(ft.Container(ft.Column(its), bgcolor="#161923", padding=10, border_radius=12))
        page.update()
    def send(raw):
        t = (raw or "").strip()
        if not t: return
        inp.value = ""
        chat.controls.append(ft.Container(ft.Text(t), bgcolor="#7c4dff", padding=10, border_radius=12))
        l = t.lower()
        if any(w in l for w in ("дурак", "тупой")): st["off"] += 1; reply(f"Обиделся ({st['off']})", chips=["Извини, Вася"]); return
        if any(w in l for w in ("извини", "прости")): st["off"] = 0; reply("Ладно, работаем!", chips=["Собери архив в папку", "Покажи файлы"]); return
        if any(w in l for w in ("архив", "собери", "в папку")):
            shutil.make_archive(sb + "_archive", "zip", sb)
            reply("Собрал все файлы в архив! Нажми для правки:", sorted(os.listdir(sb)), ["Создай файл план.txt"]); return
        if any(w in l for w in ("файл", "папк", "покажи")): reply("Файлы в папке:", sorted(os.listdir(sb)), ["Собери архив в папку", "Создай файл test.txt"]); return
        if "создай" in l:
            fn = next((w for w in t.split() if "." in w), f"note_{datetime.now().strftime('%H%M')}.txt")
            open(sb + "/" + fn, "w", encoding="utf-8").write("# " + fn); reply("Создан " + fn, sorted(os.listdir(sb))); return
        if any(w in l for w in ("найди", "погугли", "что такое")):
            q = t.split(" ", 1)[-1]
            try:
                u = "https://wikipedia.org" + urllib.parse.quote(q) + "&utf8=&format=json"
                d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "V/1"}), timeout=5).read())
                r = d["query"]["search"][0]
                reply("🌐 " + r["title"] + ": " + r["snippet"].replace('<span class="searchmatch">', "").replace("</span>", "")); return
            except Exception as e: reply("Ошибка сети: " + str(e)); return
        reply("Выбери действие:", chips=["Найди " + t, "Собери архив в папку", "Покажи файлы"])
    page.add(ft.Row([ft.Text("Василий ИИ", weight="bold"), ft.ElevatedButton("📁 Папка", on_click=lambda e: send("Покажи файлы"))], alignment="spaceBetween"), chat, ft.Row([inp, ft.IconButton(ft.Icons.SEND, on_click=lambda e: send(inp.value))]))
    reply("Привет! Я Василий. Выбери действие:", chips=["Собери архив в папку", "Покажи файлы", "Найди Сахалин"])

ft.run(main)

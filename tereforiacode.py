import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import json
import os
window = tk.Tk()
window.title("Main Menu")
window.geometry("2000x1000")
window.configure(bg="navy blue")
def mainmenu():
    label = tk.Label(text="Tereforia", width=100, font=("Helvetica", 12), bg="navy blue", fg="white")
    startbut = tk.Button(text="Start", width=20, height=2, bg="white", fg="navy blue", command=lambda: start_program())
    label.pack(pady=300)
    startbut.pack(pady=0)
    window.mainloop()
def breakingnews():
    breakingnewsscreen = tk.Tk()
    breakingnewsscreen.title("Breaking News")
    breakingnewsscreen.geometry("800x300")
    breakingnewsscreen.configure(bg="dark red")
    scenes = {
        "start": {
            "tekstas": "Breaking: Kelon has invited you to fly to mars. What do you do?",
            "pasirinkimai": {
                "Investigate": "tereforia",
            }
        },
        "tereforia": {
            "tekstas": "Opening Tereforia...",
            "pasirinkimai": {}
        },
        "end": {
            "tekstas": "You made your choice, story ends here.",
            "pasirinkimai": {}
        }
        ,
        "ice_discovery": {
            "tekstas": "BREAKING NEWS: Scientists have discovered how to make ice!",
            "pasirinkimai": {}
        },
        "auto_discovery": {
            "tekstas": "BREAKING NEWS: Scientists discover to make h2o ice automatically!",
            "pasirinkimai": {}
        },
        "water_discovery": {
            "tekstas": "BREAKING NEWS: Scientists discovered on how to get water!",
            "pasirinkimai": {}
        },
        "auto_water_discovery": {
            "tekstas": "BREAKING NEWS: Scientists discovered on how to automatically get water!",
            "pasirinkimai": {}
        },
        "t3_congrats": {
            "tekstas": "Congrats! you have made mars a terraformed paradise! Thanks for playing!",
            "pasirinkimai": {}
        },
        "land_discovery": {
            "tekstas": "BREAKING NEWS: We put land on mars!",
            "pasirinkimai": {}
        }
    }
    content_label = tk.Label(breakingnewsscreen, text="", wraplength=760, font=("Helvetica", 14), bg="dark red", fg="white")
    content_label.pack(pady=20)

    buttons_frame = tk.Frame(breakingnewsscreen, bg="dark red")
    buttons_frame.pack()

    global_dev_points = {"value": 0, "per_click": 1, "ice_count": 0, "hotkey_triggered": False, "auto_count": 0, "auto_water_count": 0, "water_count": 0, "land_count": 0, "last_terraform_stage": 'T-0', "upgrades_bought": []}

    SAVE_FILE = os.path.join(os.path.dirname(__file__), 'savegame.json')

    def load_state():
        try:
            if os.path.exists(SAVE_FILE):
                with open(SAVE_FILE, 'r') as f:
                    data = json.load(f)
                for k in ('value', 'per_click', 'ice_count', 'auto_count', 'water_count', 'auto_water_count', 'land_count', 'last_terraform_stage', 'upgrades_bought'):
                    if k in data:
                        global_dev_points[k] = data[k]
        except Exception:
            pass

    def save_state():
        try:
            data = {k: global_dev_points.get(k) for k in ('value', 'per_click', 'ice_count', 'auto_count', 'water_count', 'auto_water_count', 'land_count', 'last_terraform_stage', 'upgrades_bought')}
            with open(SAVE_FILE, 'w') as f:
                json.dump(data, f)
        except Exception:
            pass

    load_state()

    def _auto_tick():
        ice_cnt = global_dev_points.get('auto_count', 0)
        water_cnt = global_dev_points.get('auto_water_count', 0)
        gain = ice_cnt * 10 + water_cnt * 1000
        if gain > 0:
            global_dev_points['value'] = global_dev_points.get('value', 0) + gain
            try:
                if 'update_fn' in global_dev_points:
                    global_dev_points['update_fn']()
            except Exception:
                pass
            try:
                save_state()
            except Exception:
                pass
        breakingnewsscreen.after(1000, _auto_tick)

    breakingnewsscreen.after(1000, _auto_tick)

    def open_tereforia_window():
        dev_points = global_dev_points

        tereforia_win = tk.Toplevel(breakingnewsscreen)
        tereforia_win.title("Tereforia")
        tereforia_win.geometry("400x800")
        tereforia_win.configure(bg="#222233")

        points_label = tk.Label(tereforia_win, text=f"Development points: {dev_points['value']}",
                                font=("Helvetica", 14), bg="#222233", fg="white")
        points_label.pack(pady=20)
        terraform_frame = tk.Frame(tereforia_win, bg="#222233")
        terraform_frame.pack(pady=10)

        terraform_label = tk.Label(terraform_frame, text="Terraform to T-3: 0% — Stage: T-0", font=("Helvetica", 12), bg="#222233", fg="white")
        terraform_label.pack(pady=(0,5))

        terraform_canvas = tk.Canvas(terraform_frame, width=220, height=220, bg="#222233", highlightthickness=0)
        terraform_canvas.pack()

        def _draw_terraform(stage_level):
            """Draw three concentric rings. stage_level is 0..3 where 1 fills inner (T-1),
            2 fills middle (T-2) as well, and 3 fills outer (T-3)."""
            terraform_canvas.delete("all")
            cx, cy = 110, 110
            r_outer = 90
            r_mid = 60
            r_inner = 30

            terraform_canvas.create_oval(cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer, outline="#444", width=2, fill="#111")
            terraform_canvas.create_oval(cx - r_mid, cy - r_mid, cx + r_mid, cy + r_mid, outline="#444", width=2, fill="#111")
            terraform_canvas.create_oval(cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner, outline="#444", width=2, fill="#111")

            try:
                if stage_level >= 3:
                    terraform_canvas.create_oval(cx - r_outer + 6, cy - r_outer + 6, cx + r_outer - 6, cy + r_outer - 6, fill="#2ecc71", outline="")
                if stage_level >= 2:
                    terraform_canvas.create_oval(cx - r_mid + 6, cy - r_mid + 6, cx + r_mid - 6, cy + r_mid - 6, fill="#2ecc71", outline="")
                if stage_level >= 1:
                    terraform_canvas.create_oval(cx - r_inner + 6, cy - r_inner + 6, cx + r_inner - 6, cy + r_inner - 6, fill="#27ae60", outline="")
            except Exception:
                pass

            progress_percent = int((stage_level / 3.0) * 100)
            terraform_canvas.create_text(cx, cy, text=f"{progress_percent}%", fill="white", font=("Helvetica", 14, "bold"))

            terraform_canvas.create_text(cx + r_outer + 10, cy - 40, text="T3", fill="white", anchor="w", font=("Helvetica", 10, "bold"))
            terraform_canvas.create_text(cx + r_outer + 10, cy, text="T2", fill="white", anchor="w", font=("Helvetica", 10, "bold"))
            terraform_canvas.create_text(cx + r_outer + 10, cy + 40, text="T1", fill="white", anchor="w", font=("Helvetica", 10, "bold"))

        def update_points_label():
            val = dev_points['value']
            if isinstance(val, float) and val.is_integer():
                disp = int(val)
            else:
                disp = round(val, 1)
            points_label.config(text=f"Development points: {disp}")
            try:
                auto_ice_cnt = global_dev_points.get('auto_count', 0)
                water_cnt = global_dev_points.get('water_count', 0)
                auto_water_cnt = global_dev_points.get('auto_water_count', 0)
                land_cnt = global_dev_points.get('land_count', 0)

                ice_cnt = global_dev_points.get('ice_count', 0)
                auto_ice_cnt = global_dev_points.get('auto_count', 0)
                water_cnt = global_dev_points.get('water_count', 0)
                auto_water_cnt = global_dev_points.get('auto_water_count', 0)
                land_cnt = global_dev_points.get('land_count', 0)

                score = 0.0
                score += min(ice_cnt, 20) / 20.0
                score += min(auto_ice_cnt, 10) / 10.0
                score += min(water_cnt, 20) / 20.0
                score += min(auto_water_cnt, 10) / 10.0
                score += min(land_cnt, 20) / 20.0

                stage_value = (score / 5.0) * 3.0
                if stage_value >= 3.0:
                    stage_level = 3
                elif stage_value >= 2.0:
                    stage_level = 2
                elif stage_value >= 1.0:
                    stage_level = 1
                else:
                    stage_level = 0

                stage = f"T-{stage_level}"
                progress = int((stage_value / 3.0) * 100)
                terraform_label.config(text=f"Terraform progress: {progress}% — Stage: {stage}")
                _draw_terraform(stage_level)

                last = global_dev_points.get('last_terraform_stage')
                if stage != last:
                    global_dev_points['last_terraform_stage'] = stage
                    try:
                        if stage == 'T-1':
                            content_label.config(text=scenes.get('ice_discovery', {}).get('tekstas', 'T-1 reached'))
                        elif stage == 'T-2':
                            content_label.config(text=scenes.get('water_discovery', {}).get('tekstas', 'T-2 reached'))
                        elif stage == 'T-3':
                            content_label.config(text=scenes.get('t3_congrats', {}).get('tekstas', 'T-3 reached'))
                    except Exception:
                        pass
            except Exception:
                pass

        update_points_label()

        global_dev_points['update_fn'] = update_points_label
        global_dev_points['points_label_ref'] = points_label

        def add_point():
            dev_points['value'] += dev_points.get('per_click', 1)
            update_points_label()

        add_button = tk.Button(tereforia_win, text="Gain development point", width=30, height=2,
                               bg="#dcdcdc", fg="black", command=add_point)
        add_button.pack(pady=10)

        ICE_COST = 50

        def buy_ice():
            if dev_points['value'] >= ICE_COST:
                dev_points['value'] -= ICE_COST
                dev_points['per_click'] = dev_points.get('per_click', 1) + 0.3
                global_dev_points['ice_count'] = global_dev_points.get('ice_count', 0) + 1
                try:
                    global_dev_points['upgrades_bought'].append('ice')
                except Exception:
                    pass
                try:
                    save_state()
                except Exception:
                    pass
                try:
                    ice_button.config(text=f"Buy Ice ({ICE_COST} dev points) — Owned: {global_dev_points['ice_count']}")
                except Exception:
                    pass
                update_points_label()
                messagebox.showinfo("Purchased Ice", "You bought Ice. +0.3 development points per click.")
                try:
                    content_label.config(text=scenes['ice_discovery']['tekstas'])
                except Exception:
                    pass
                try:
                    if global_dev_points.get('ice_count', 0) >= 20:
                        auto_ice_button.config(state=tk.NORMAL)
                except Exception:
                    pass
            else:
                messagebox.showwarning("Not enough points", f"You need {ICE_COST} development points to buy Ice.")

        ice_button = tk.Button(tereforia_win, text=f"Buy Ice ({ICE_COST} dev points) — Owned: {global_dev_points.get('ice_count', 0)}", width=30, height=2,
                       bg="#aee7ff", fg="black", command=buy_ice)
        ice_button.pack(pady=5)
        AUTO_COST = 500

        def buy_auto_ice_maker():
            if global_dev_points.get('ice_count', 0) < 20:
                return
            if dev_points['value'] >= AUTO_COST:
                dev_points['value'] -= AUTO_COST
                global_dev_points['auto_count'] = global_dev_points.get('auto_count', 0) + 1
                try:
                    global_dev_points['upgrades_bought'].append('auto_ice')
                except Exception:
                    pass
                dev_points['per_click'] = dev_points.get('per_click', 1) + 2
                try:
                    save_state()
                except Exception:
                    pass
                try:
                    auto_ice_button.config(text=f"Auto Ice Maker ({AUTO_COST} dev points) — Owned: {global_dev_points['auto_count']}")
                except Exception:
                    pass
                try:
                    if global_dev_points.get('auto_count', 0) >= 10:
                        water_button.config(state=tk.NORMAL)
                except Exception:
                    pass
                update_points_label()
                messagebox.showinfo('Auto Ice Maker', f'You purchased an Auto Ice Maker for {AUTO_COST} dev points.')
                try:
                    content_label.config(text=scenes['auto_discovery']['tekstas'])
                except Exception:
                    pass
            else:
                messagebox.showwarning('Not enough points', f'You need {AUTO_COST} development points to buy Auto Ice Maker.')

        init_state = tk.NORMAL if global_dev_points.get('ice_count', 0) >= 20 else tk.DISABLED
        auto_ice_button = tk.Button(tereforia_win, text=f"Auto Ice Maker ({AUTO_COST} dev points)", width=30, height=2,
                                    bg="#ffdcae", fg="black", command=buy_auto_ice_maker, state=init_state)
        auto_ice_button.pack(pady=5)
        WATER_COST = 1000

        def buy_water():
            if global_dev_points.get('auto_count', 0) < 10:
                return
            if dev_points['value'] >= WATER_COST:
                dev_points['value'] -= WATER_COST
                global_dev_points['water_count'] = global_dev_points.get('water_count', 0) + 1
                try:
                    global_dev_points['upgrades_bought'].append('water')
                except Exception:
                    pass
                dev_points['per_click'] = dev_points.get('per_click', 1) + 100
                try:
                    save_state()
                except Exception:
                    pass
                try:
                    water_button.config(text=f"Buy Water ({WATER_COST} dev points) — Owned: {global_dev_points['water_count']}")
                except Exception:
                    pass
                update_points_label()
                messagebox.showinfo('Water', 'You purchased Water.')
                try:
                    content_label.config(text=scenes.get('water_discovery', {}).get('tekstas', 'You obtained water.'))
                except Exception:
                    pass
                try:
                    if global_dev_points.get('water_count', 0) >= 20:
                        auto_water_button.config(state=tk.NORMAL)
                except Exception:
                    pass
            else:
                messagebox.showwarning('Not enough points', f'You need {WATER_COST} development points to buy Water.')

        water_button_init_state = tk.NORMAL if global_dev_points.get('auto_count', 0) >= 10 else tk.DISABLED
        water_button = tk.Button(tereforia_win, text=f"Buy Water ({WATER_COST} dev points) — Owned: {global_dev_points.get('water_count', 0)}", width=30, height=2,
                                 bg="#aee7ff", fg="black", command=buy_water, state=water_button_init_state)
        water_button.pack(pady=5)

        AUTO_WATER_COST = 5000

        def buy_auto_water():
            if global_dev_points.get('water_count', 0) < 20:
                return
            if dev_points['value'] >= AUTO_WATER_COST:
                dev_points['value'] -= AUTO_WATER_COST
                global_dev_points['auto_water_count'] = global_dev_points.get('auto_water_count', 0) + 1
                try:
                    global_dev_points['upgrades_bought'].append('auto_water')
                except Exception:
                    pass
                try:
                    auto_water_button.config(text=f"Auto Water ({AUTO_WATER_COST} dev points) — Owned: {global_dev_points['auto_water_count']}")
                except Exception:
                    pass
                try:
                    save_state()
                except Exception:
                    pass
                update_points_label()
                messagebox.showinfo('Auto Water', f'You purchased an Auto Water for {AUTO_WATER_COST} dev points.')
                try:
                    if global_dev_points.get('auto_water_count', 0) >= 10:
                        land_button.config(state=tk.NORMAL)
                except Exception:
                    pass
            else:
                messagebox.showwarning('Not enough points', f'You need {AUTO_WATER_COST} development points to buy Auto Water.')

        auto_water_init = tk.NORMAL if global_dev_points.get('water_count', 0) >= 20 else tk.DISABLED
        auto_water_button = tk.Button(tereforia_win, text=f"Auto Water ({AUTO_WATER_COST} dev points)", width=30, height=2,
                                      bg="#ffd1e6", fg="black", command=buy_auto_water, state=auto_water_init)
        auto_water_button.pack(pady=5)

        LAND_COST = 20000

        def buy_land():
            if global_dev_points.get('auto_water_count', 0) < 10:
                return
            if dev_points['value'] >= LAND_COST:
                dev_points['value'] -= LAND_COST
                global_dev_points['land_count'] = global_dev_points.get('land_count', 0) + 1
                try:
                    global_dev_points['upgrades_bought'].append('land')
                except Exception:
                    pass
                dev_points['per_click'] = dev_points.get('per_click', 1) + 1000
                try:
                    save_state()
                except Exception:
                    pass
                try:
                    land_button.config(text=f"Buy Land ({LAND_COST} dev points) — Owned: {global_dev_points['land_count']}")
                except Exception:
                    pass
                update_points_label()
                messagebox.showinfo('Land', f'You purchased land for {LAND_COST} dev points.')
                try:
                    if global_dev_points.get('land_count', 0) >= 20:
                        global_dev_points['last_terraform_stage'] = 'T-3'
                        content_label.config(text=scenes.get('t3_congrats', {}).get('tekstas', 'breaking news: MARS HAS REACHED T-3 STATUS'))
                except Exception:
                    pass
            else:
                messagebox.showwarning('Not enough points', f'You need {LAND_COST} development points to buy Land.')

        land_init = tk.DISABLED
        land_button = tk.Button(tereforia_win, text=f"Buy Land ({LAND_COST} dev points)", width=30, height=2,
                                bg="#d3ffd1", fg="black", command=buy_land, state=land_init)
        land_button.pack(pady=5)
        def show_ad_in_breakingnews():
            for w in buttons_frame.winfo_children():
                w.destroy()

            ad_text = (
                "BREAKING NEWS: People don't know that you can fly to Mars. "
                "Will you invest in advertisement?"
            )
            content_label.config(text=ad_text)

            def invest():
                if dev_points['value'] >= 20:
                    dev_points['value'] -= 20
                    dev_points['per_click'] = 2
                    update_points_label()
                    messagebox.showinfo(
                        "Investment",
                        "You invested 20 development points. Clicks now grant 2 points each.",
                    )
                    content_label.config(text="")
                    try:
                        invest_btn.destroy()
                    except Exception:
                        pass
                else:
                    messagebox.showwarning(
                        "Not enough points",
                        "You need 20 development points to invest.",
                    )

            invest_btn = tk.Button(
                buttons_frame,
                text="Invest (20 development points)",
                width=30,
                height=2,
                bg="white",
                fg="black",
                command=invest,
            )
            invest_btn.pack(padx=5, pady=5)

        breakingnewsscreen.after(0, show_ad_in_breakingnews)

    pressed_keys = set()

    def _on_key_press(event):
        ks = event.keysym.lower()
        pressed_keys.add(ks)
        if 'space' in pressed_keys and 'q' in pressed_keys and not global_dev_points.get('hotkey_triggered', False):
            global_dev_points['value'] = global_dev_points.get('value', 0) + 1_000_000
            try:
                if 'update_fn' in global_dev_points:
                    global_dev_points['update_fn']()
            except Exception:
                pass
            try:
                save_state()
            except Exception:
                pass
            messagebox.showinfo('Hotkey', 'Gained 1,000,000 development points via Space+Q')
            global_dev_points['hotkey_triggered'] = True

    def _on_key_release(event):
        ks = event.keysym.lower()
        pressed_keys.discard(ks)
        if not ('space' in pressed_keys and 'q' in pressed_keys):
            global_dev_points['hotkey_triggered'] = False

    breakingnewsscreen.bind_all('<KeyPress>', _on_key_press)
    breakingnewsscreen.bind_all('<KeyRelease>', _on_key_release)

    def show_scene(key):
        for w in buttons_frame.winfo_children():
            w.destroy()
        scene = scenes[key]
        content_label.config(text=scene["tekstas"])
        if key == "tereforia":
            open_tereforia_window()

        for text, next_key in scene.get("pasirinkimai", {}).items():
            btn = tk.Button(buttons_frame, text=text, width=20, height=2, bg="white", fg="black",
                            command=lambda nk=next_key: show_scene(nk))
            btn.pack(padx=5, pady=5)

    show_scene("start")
    breakingnewsscreen.mainloop()

def start_program():
    try:
        window.destroy()
    except Exception:
        pass
    breakingnews()
mainmenu()
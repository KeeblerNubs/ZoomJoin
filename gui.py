import customtkinter as ctk
import threading
import os
import random
import sys
from datetime import datetime
from bot_logic import ZoomBot

# Set appearance and theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class ZoomJoinerGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("ZOOM JOINER PRO")
        self.geometry("1100x700")
        self.configure(fg_color="#0a0a0a")

        # Load Config
        self.config = self.load_config()
        self.bot = None

        # -- Layout --
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color="#111111")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(10, weight=1)

        # Logo Section
        self.logo_label = ctk.CTkLabel(self.sidebar, text="ZOOM JOINER PRO", 
                                      font=ctk.CTkFont(size=22, weight="bold"),
                                      text_color="#00ffcc")
        self.logo_label.grid(row=0, column=0, padx=20, pady=(30, 2))
        
        self.sub_label = ctk.CTkLabel(self.sidebar, text="ADVANCED AUTOMATION ENGINE", 
                                     font=ctk.CTkFont(size=10, weight="bold"),
                                     text_color="#555555")
        self.sub_label.grid(row=1, column=0, padx=20, pady=(0, 30))

        # Meeting Settings
        self.section_label(self.sidebar, "MEETING SETTINGS", 2)
        
        self.url_entry = self.create_input(self.sidebar, "Meeting URL / ID", "https://zoom.us/j/...", 3)
        self.pass_entry = self.create_input(self.sidebar, "Passcode (Optional)", "Leave blank if none", 5)
        
        self.inst_entry = self.create_input(self.sidebar, "Number of Instances", "1", 7)
        self.inst_entry.insert(0, "1")

        # Join Options
        self.section_label(self.sidebar, "JOIN OPTIONS", 9)
        self.headless_var = ctk.BooleanVar(value=True)
        self.headless_check = ctk.CTkCheckBox(self.sidebar, text="Invisible (Headless)", variable=self.headless_var, 
                                             text_color="#aaaaaa", hover_color="#00ffcc")
        self.headless_check.grid(row=10, column=0, padx=25, pady=5, sticky="w")

        self.random_name_var = ctk.BooleanVar(value=True)
        self.random_name_check = ctk.CTkCheckBox(self.sidebar, text="Use Random Names", variable=self.random_name_var, 
                                                text_color="#aaaaaa", hover_color="#00ffcc")
        self.random_name_check.grid(row=11, column=0, padx=25, pady=5, sticky="w")

        self.name_entry = self.create_input(self.sidebar, "Custom Display Name", "Username...", 12)
        self.name_entry.insert(0, "ZoomGuest")

        # Sidebar Footer
        self.status_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.status_frame.grid(row=15, column=0, padx=20, pady=20, sticky="sw")
        
        self.status_dot = ctk.CTkLabel(self.status_frame, text="●", text_color="#ff4444", font=("Arial", 14))
        self.status_dot.pack(side="left", padx=(0, 5))
        self.status_text = ctk.CTkLabel(self.status_frame, text="ENGINE OFFLINE", font=ctk.CTkFont(size=11, weight="bold"))
        self.status_text.pack(side="left")

        # --- Main Content ---
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(2, weight=1)

        # Header with Stats (Optional placeholder for now)
        self.header_frame = ctk.CTkFrame(self.main_container, height=60, fg_color="#181818", corner_radius=10)
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        self.header_label = ctk.CTkLabel(self.header_frame, text="SYSTEM COMMAND CENTER", 
                                        font=ctk.CTkFont(size=14, weight="bold"), text_color="#eeeeee")
        self.header_label.place(relx=0.5, rely=0.5, anchor="center")

        # Chat Control
        self.chat_frame = ctk.CTkFrame(self.main_container, corner_radius=15, fg_color="#111111", border_width=1, border_color="#222222")
        self.chat_frame.grid(row=1, column=0, sticky="ew", pady=10)
        self.chat_frame.grid_columnconfigure((0,1,2), weight=1)

        self.msg_entry = self.create_input(self.chat_frame, "SPAM MESSAGE", "Hello from Zoom Joiner Pro!", 0, sub=True)
        self.cnt_entry = self.create_input(self.chat_frame, "BURST COUNT", "1", 2, sub=True, col=1)
        self.delay_entry = self.create_input(self.chat_frame, "INTERVAL (SEC)", "0.5", 2, sub=True, col=2)

        # Log Terminal
        self.log_textbox = ctk.CTkTextbox(self.main_container, corner_radius=15, 
                                        font=ctk.CTkFont(family="Consolas", size=13),
                                        fg_color="#050505", border_width=1, border_color="#1a1a1a",
                                        text_color="#00ddff")
        self.log_textbox.grid(row=2, column=0, sticky="nsew", pady=10)
        self.log_textbox.insert("1.0", f"[{datetime.now().strftime('%H:%M:%S')}] SYSTEM INITIALIZED. AWAITING COMMANDS...\n")

        # Control Buttons
        self.btn_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.btn_frame.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        self.btn_frame.grid_columnconfigure((0,1), weight=1)

        self.start_btn = ctk.CTkButton(self.btn_frame, text="INITIALIZE PROTOCOL", 
                                      font=ctk.CTkFont(weight="bold", size=14), 
                                      fg_color="#0066ff", hover_color="#0055dd", 
                                      command=self.start_bot, height=50, corner_radius=10)
        self.start_btn.grid(row=0, column=0, padx=(0, 10), sticky="ew")

        self.stop_btn = ctk.CTkButton(self.btn_frame, text="TERMINATE ALL", 
                                     font=ctk.CTkFont(weight="bold", size=14),
                                     fg_color="#333333", hover_color="#cc0000", 
                                     command=self.stop_bot, state="disabled", height=50, corner_radius=10)
        self.stop_btn.grid(row=0, column=1, padx=(10, 0), sticky="ew")

    def section_label(self, parent, text, row):
        lbl = ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#444444")
        lbl.grid(row=row, column=0, padx=20, pady=(20, 5), sticky="w")

    def create_input(self, parent, label, placeholder, row, sub=False, col=0):
        if not sub:
            lbl = ctk.CTkLabel(parent, text=label, font=ctk.CTkFont(size=12))
            lbl.grid(row=row, column=0, padx=25, pady=(10, 0), sticky="w")
            entry = ctk.CTkEntry(parent, placeholder_text=placeholder, height=35, fg_color="#181818", border_color="#333333")
            entry.grid(row=row+1, column=0, padx=20, pady=(0, 5), sticky="ew")
        else:
            frame = ctk.CTkFrame(parent, fg_color="transparent")
            frame.grid(row=0 if col == 0 else 2, column=col if col > 0 else 0, 
                       columnspan=3 if col == 0 else 1, padx=15, pady=10, sticky="ew")
            lbl = ctk.CTkLabel(frame, text=label, font=ctk.CTkFont(size=10, weight="bold"), text_color="#888888")
            lbl.pack(anchor="w")
            entry = ctk.CTkEntry(frame, placeholder_text=placeholder, height=35, fg_color="#181818", border_color="#222222")
            entry.pack(fill="x", pady=(2, 0))
        return entry


    def load_config(self):
        try:
            with open(resource_path('config.json'), 'r') as f:
                return json.load(f)
        except:
            return {"api": "false", "media.default_audio_capture_device": "false"}

    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        msg = f"[{timestamp}] {message}\n"
        def _update():
            self.log_textbox.insert("end", msg)
            self.log_textbox.see("end")
        self.after(0, _update)

    def get_names(self, count, random_enabled=True, custom_name="ZoomGuest"):
        if random_enabled:
            names_path = resource_path("names.txt")
            if os.path.exists(names_path):
                with open(names_path, "r") as f:
                    name_list = [l.strip() for l in f.readlines() if l.strip()]
                    if name_list:
                        return [random.choice(name_list) for _ in range(count)]
            return [f"ZoomGuest_{i}" for i in range(count)]
        else:
            # User confirmed: DO NOT NUMBER if custom name is used
            return [custom_name for _ in range(count)]

    def start_bot(self):
        url = self.url_entry.get().strip()
        if not url:
            self.log("ERROR: NO TARGET URL SPECIFIED.")
            return

        self.start_btn.configure(state="disabled", text="RUNNING...", fg_color="#1a1a1a")
        self.stop_btn.configure(state="normal", fg_color="#aa0000")
        self.status_dot.configure(text_color="#00ff44")
        self.status_text.configure(text="ENGINE ACTIVE")
        
        try:
            instances = int(self.inst_entry.get() or 1)
            config = {
                'url': url,
                'passcode': self.pass_entry.get().strip(),
                'instances': instances,
                'headless': self.headless_var.get(),
                'message': self.msg_entry.get().strip(),
                'count': int(self.cnt_entry.get() or 1),
                'delay': float(self.delay_entry.get() or 0.5),
                'audio_device': self.config.get('media.default_audio_capture_device', 'false'),
                'video_device': self.config.get('media.default_video_capture_Device', 'false'),
                'names': self.get_names(instances, self.random_name_var.get(), self.name_entry.get().strip())
            }

            self.bot = ZoomBot(log_callback=self.log)
            threading.Thread(target=self.bot.run, args=(config,), daemon=True).start()
            self.log(f"LAUNCHING PROTOCOL WITH {instances} INSTANCE(S)...")

        except Exception as e:
            self.log(f"SYSTEM OVERLOAD: {e}")
            self.stop_bot()

    def stop_bot(self):
        if self.bot:
            self.bot.stop_all()
        self.start_btn.configure(state="normal", text="INITIALIZE PROTOCOL", fg_color="#0066ff")
        self.stop_btn.configure(state="disabled", fg_color="#333333")
        self.status_dot.configure(text_color="#ff4444")
        self.status_text.configure(text="ENGINE OFFLINE")
        self.log("ALL SESSIONS TERMINATED SUCCESSFULLY.")

if __name__ == "__main__":
    app = ZoomJoinerGUI()
    app.mainloop()

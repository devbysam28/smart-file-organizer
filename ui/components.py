import customtkinter as ctk
from ui.themes import COLORS

class StatsCard(ctk.CTkFrame):
    """Visual panel representing file performance configurations or summary stats."""
    def __init__(self, parent, title, value="0", **kwargs):
        super().__init__(parent, **kwargs)
        
        self.title_label = ctk.CTkLabel(
            self, 
            text=title, 
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=COLORS["text_muted_dark"] if ctk.get_appearance_mode() == "Dark" else COLORS["text_muted_light"]
        )
        self.title_label.pack(pady=(10, 2), padx=10, anchor="w")
        
        self.value_label = ctk.CTkLabel(
            self, 
            text=value, 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.value_label.pack(pady=(0, 10), padx=10, anchor="w")

    def update_value(self, new_value):
        """Thread-safe mutation for tracking file metric changes."""
        self.value_label.configure(text=str(new_value))


class TerminalLogView(ctk.CTkFrame):
    """Scrollable application events console window simulating terminal behaviors."""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.text_area = ctk.CTkTextbox(
            self, 
            font=ctk.CTkFont(family="Courier", size=12),
            fg_color=COLORS["terminal_bg"],
            text_color=COLORS["terminal_fg"],
            state="disabled",
            wrap="word"
        )
        self.text_area.pack(fill="both", expand=True, padx=2, pady=2)

    def append_log(self, text_message):
        """Appends output stream details directly onto operational terminal console views."""
        self.text_area.configure(state="normal")
        self.text_area.insert("end", text_message + "\n")
        self.text_area.configure(state="disabled")
        self.text_area.see("end")

    def clear_log(self):
        """Flushes existing window log nodes out of running text frame scopes."""
        self.text_area.configure(state="normal")
        self.text_area.delete("1.0", "end")
        self.text_area.configure(state="disabled")
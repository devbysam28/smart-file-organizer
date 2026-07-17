import os
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk

from ui.themes import THEME_CONFIG, COLORS
from ui.components import StatsCard, TerminalLogView
from core.organizer import FileOrganizer
from utils.logger import logger

# Establish appearance properties globally
ctk.set_appearance_mode(THEME_CONFIG["mode"])
ctk.set_default_color_theme(THEME_CONFIG["color_theme"])

class SmartOrganizerApp(ctk.CTk):
    """Main Application view class responsible for controlling application layouts."""
    def __init__(self):
        super().__init__()
        
        self.organizer = FileOrganizer()
        self.selected_path = ""
        
        # Track entry path using a StringVar to prevent read-only updates from being blocked
        self.path_var = ctk.StringVar(value="No target folder directory selected...")
        
        # Configure Window Properties
        self.title("Smart File Organizer")
        self.geometry("850x600")
        self.minsize(700, 500)
        
        self._build_ui()
        
        # Wire global logger down to live UI logging framework interface components
        logger.set_ui_callback(self.log_terminal.append_log)
        logger.log("Smart File Organizer Initialized. Choose a target directory path context.", "INFO")

    def _build_ui(self):
        # Configure Grid Layout Weightings
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)  # Expandable log zone row space
        
        # ----------------- TOP PANEL: Directory Selector -----------------
        self.top_panel = ctk.CTkFrame(self, corner_radius=8)
        self.top_panel.grid(row=0, column=0, padx=15, pady=15, sticky="ew")
        self.top_panel.grid_columnconfigure(1, weight=1)
        
        self.btn_browse = ctk.CTkButton(self.top_panel, text="Select Folder", command=self._browse_folder, width=140)
        self.btn_browse.grid(row=0, column=0, padx=10, pady=15, sticky="w")
        
        self.entry_path = ctk.CTkEntry(self.top_panel, textvariable=self.path_var, state="readonly")
        self.entry_path.grid(row=0, column=1, padx=(0, 10), pady=15, sticky="ew")
        
        # ----------------- MIDDLE PANEL: Control Options & Dashboard Statistics -----------------
        self.middle_panel = ctk.CTkFrame(self, fg_color="transparent")
        self.middle_panel.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="nsew")
        self.middle_panel.grid_columnconfigure(0, weight=1)
        self.middle_panel.grid_rowconfigure(1, weight=1)
        
        # Action Control Panel Row
        self.action_bar = ctk.CTkFrame(self.middle_panel, fg_color="transparent")
        self.action_bar.grid(row=0, column=0, columnspan=2, pady=(0, 10), sticky="ew")
        
        self.btn_organize = ctk.CTkButton(
            self.action_bar, 
            text="Organize Files", 
            command=self._execute_organization, 
            fg_color=COLORS["accent_success"], 
            hover_color="#27ae60",
            state="disabled"
        )
        self.btn_organize.pack(side="left", padx=(0, 10))
        
        self.btn_undo = ctk.CTkButton(
            self.action_bar, 
            text="Undo Operation", 
            command=self._execute_undo, 
            fg_color="#e74c3c", 
            hover_color="#c0392b",
            state="disabled"
        )
        self.btn_undo.pack(side="left")
        
        # Main Work Split Area: Dashboard Analytics Metrics Left, Log Output Terminal Right
        self.workspace_splitter = ctk.CTkFrame(self.middle_panel, fg_color="transparent")
        self.workspace_splitter.grid(row=1, column=0, columnspan=2, sticky="nsew")
        self.workspace_splitter.grid_columnconfigure(1, weight=3)
        self.workspace_splitter.grid_rowconfigure(0, weight=1)
        
        # Analytics Telemetry Cards Grid Layout Zone
        self.stats_container = ctk.CTkScrollableFrame(self.workspace_splitter, width=200, label_text="Session Metrics Data")
        self.stats_container.grid(row=0, column=0, padx=(0, 10), sticky="nsew")
        
        self.card_total = StatsCard(self.stats_container, title="TOTAL MOVED", value="0")
        self.card_total.pack(fill="x", pady=5, padx=2)
        
        self.category_cards = {}
        from config.extensions import EXTENSION_MAPS, DEFAULT_OTHER_DIR
        for cat in list(EXTENSION_MAPS.keys()) + [DEFAULT_OTHER_DIR]:
            card = StatsCard(self.stats_container, title=f"{cat.upper()} MOVED", value="0")
            card.pack(fill="x", pady=5, padx=2)
            self.category_cards[cat] = card

        # Operational Live Trace Log Window Target Framework Console
        self.log_terminal = TerminalLogView(self.workspace_splitter)
        self.log_terminal.grid(row=0, column=1, sticky="nsew")

    def _browse_folder(self):
        target = filedialog.askdirectory(title="Select Folder to Smart Organize")
        if target:
            self.selected_path = os.path.normpath(target)
            
            # Safely push structural changes directly via our linked StringVar data model
            self.path_var.set(self.selected_path)
            
            self.btn_organize.configure(state="normal")
            logger.log(f"Target system node updated down onto tracking sequence paths: {self.selected_path}", "INFO")

    def _execute_organization(self):
        if not self.selected_path or not os.path.exists(self.selected_path):
            messagebox.showerror("Error Path Target", "The selected directory execution target location resolves invalid.")
            return
            
        self.btn_organize.configure(state="disabled")
        self.update_idletasks()
        
        result = self.organizer.organize_directory(self.selected_path)
        
        if result["status"] == "success":
            self.card_total.update_value(result["moved"])
            for category, total in result["breakdown"].items():
                if category in self.category_cards:
                    self.category_cards[category].update_value(total)
            self.btn_undo.configure(state="normal")
            messagebox.showinfo("Execution Complete", f"Successfully structured directory items! Processed: {result['moved']} flat files.")
        elif result["status"] == "empty":
            messagebox.showinfo("Scan Completed", "No isolated standalone directory flat file objects located for translation routines.")
        else:
            messagebox.showwarning("Incomplete Execution Run", "An exception disrupted or blocked parts of the layout sorting engine processing chains.")
            
        self.btn_organize.configure(state="normal")

    def _execute_undo(self):
        self.btn_undo.configure(state="disabled")
        success = self.organizer.undo_last_operation()
        
        if success:
            # Clear metrics on complete undo action
            self.card_total.update_value("0")
            for card in self.category_cards.values():
                card.update_value("0")
            messagebox.showinfo("Undo Completed", "Directory contents successfully reverted to their original structure configurations.")
        else:
            messagebox.showwarning("Undo Blocked", "Could not execute rollback. The history stack is empty or files were altered outside the app.")
import json
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox

# Resolve data path dynamically
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "astrology_data.json")

class AstrologyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Astrology Data Manager - Offline JSON Edition")
        self.root.geometry("1050x680")
        self.root.minsize(850, 550)
        
        # Load window icon if available
        ico_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "astrology_app.ico")
        if os.path.exists(ico_file):
            try:
                self.root.iconbitmap(ico_file)
            except Exception:
                pass
                
        # Data storage
        self.records = []
        self.filtered_records = []
        
        # Setup styling
        self.setup_styles()
        
        # Load initial data
        self.load_data()
        
        # Build UI layout
        self.create_widgets()
        
        # Center application window on screen
        self.center_window()
        
        # Initial search refresh
        self.on_search()

    def center_window(self):
        self.root.update_idletasks()
        width = 1050
        height = 680
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        x = max(0, (screen_width - width) // 2)
        # Offset upwards by 40px to account for Windows taskbar at bottom and titlebar
        y = max(0, ((screen_height - height) // 2) - 40)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Main colors
        PRIMARY = "#2563eb"       # Blue
        PRIMARY_HOVER = "#1d4ed8"
        HEADER_BG = "#1e293b"     # Dark Slate
        BG_COLOR = "#f8fafc"      # Very Light Gray
        CARD_BG = "#ffffff"
        TEXT_MAIN = "#0f172a"
        TEXT_MUTED = "#64748b"
        BORDER_COLOR = "#cbd5e1"

        self.root.configure(bg=BG_COLOR)
        
        # General Styles
        self.style.configure(".", background=BG_COLOR, foreground=TEXT_MAIN, font=("Segoe UI", 10))
        
        # Notebook / Tabs
        self.style.configure("TNotebook", background=BG_COLOR, borderwidth=0)
        self.style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[16, 8], background="#e2e8f0", foreground=TEXT_MAIN)
        self.style.map("TNotebook.Tab", 
                       background=[("selected", PRIMARY)], 
                       foreground=[("selected", "#ffffff")])
        
        # Buttons
        self.style.configure("Primary.TButton", font=("Segoe UI", 10, "bold"), background=PRIMARY, foreground="#ffffff", borderwidth=0, padding=[14, 8])
        self.style.map("Primary.TButton", background=[("active", PRIMARY_HOVER)])
        
        self.style.configure("Secondary.TButton", font=("Segoe UI", 10), background="#e2e8f0", foreground=TEXT_MAIN, borderwidth=0, padding=[10, 6])
        self.style.map("Secondary.TButton", background=[("active", "#cbd5e1")])
        
        # Treeview (Table)
        self.style.configure("Treeview", 
                             background="#ffffff", 
                             foreground=TEXT_MAIN, 
                             fieldbackground="#ffffff", 
                             rowheight=28, 
                             font=("Segoe UI", 9), 
                             borderwidth=1, 
                             relief="solid")
        self.style.configure("Treeview.Heading", 
                             font=("Segoe UI", 10, "bold"), 
                             background="#f1f5f9", 
                             foreground=TEXT_MAIN, 
                             padding=[8, 6], 
                             relief="flat")
        self.style.map("Treeview", 
                       background=[("selected", "#3b82f6")], 
                       foreground=[("selected", "#ffffff")])

    def load_data(self):
        """Loads records from astrology_data.json"""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    self.records = json.load(f)
            except Exception as e:
                messagebox.showerror("Error Loading JSON", f"Failed to read {DATA_FILE}:\n{str(e)}")
                self.records = []
        else:
            self.records = []
            self.save_data()

    def save_data(self):
        """Saves current records back to astrology_data.json"""
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.records, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            messagebox.showerror("Error Saving JSON", f"Failed to write to {DATA_FILE}:\n{str(e)}")
            return False

    def create_widgets(self):
        # 1. Header Frame
        header_frame = tk.Frame(self.root, bg="#1e293b", height=70)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="✨ Astrology Clients Manager", font=("Segoe UI", 16, "bold"), fg="#ffffff", bg="#1e293b")
        title_label.pack(side=tk.LEFT, padx=20, pady=12)
        
        subtitle_label = tk.Label(header_frame, text="Offline JSON Database", font=("Segoe UI", 9, "italic"), fg="#94a3b8", bg="#1e293b")
        subtitle_label.pack(side=tk.LEFT, pady=16)

        self.stats_header_var = tk.StringVar(value="Total Records: 0")
        stats_label = tk.Label(header_frame, textvariable=self.stats_header_var, font=("Segoe UI", 10, "bold"), fg="#38bdf8", bg="#1e293b")
        stats_label.pack(side=tk.RIGHT, padx=20, pady=16)

        # 2. Main Container / Notebook
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tab 1: Search & View
        self.search_tab = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.search_tab, text=" 🔍 Search Clients ")
        
        # Tab 2: Add New Client
        self.append_tab = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.append_tab, text=" ➕ Add New Record ")

        # Build tabs
        self.build_search_tab()
        self.build_append_tab()
        
        # 3. Status Bar
        status_bar = tk.Frame(self.root, bg="#e2e8f0", height=28)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_var = tk.StringVar(value="Ready. Data File: " + DATA_FILE)
        status_label = tk.Label(status_bar, textvariable=self.status_var, font=("Segoe UI", 9), fg="#475569", bg="#e2e8f0", anchor="w")
        status_label.pack(side=tk.LEFT, padx=12, pady=4)

    def build_search_tab(self):
        # Top Search Bar Controls
        search_card = tk.Frame(self.search_tab, bg="#ffffff", bd=1, relief="solid", highlightbackground="#cbd5e1")
        search_card.pack(fill=tk.X, padx=10, pady=10)
        
        inner_search = tk.Frame(search_card, bg="#ffffff")
        inner_search.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(inner_search, text="Live Search:", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#0f172a").pack(side=tk.LEFT, padx=(5, 8))
        
        # Live search entry
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.on_search())
        
        self.search_entry = tk.Entry(inner_search, textvariable=self.search_var, font=("Segoe UI", 10), width=35, bd=1, relief="solid")
        self.search_entry.pack(side=tk.LEFT, padx=5, ipady=4)
        self.search_entry.focus_set()

        # Clear Search button
        clear_btn = ttk.Button(inner_search, text="Clear", style="Secondary.TButton", command=self.clear_search)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # Filter Field Combobox
        tk.Label(inner_search, text="In Field:", font=("Segoe UI", 9), bg="#ffffff", fg="#64748b").pack(side=tk.LEFT, padx=(15, 5))
        self.filter_field_var = tk.StringVar(value="All Fields")
        filter_combo = ttk.Combobox(inner_search, textvariable=self.filter_field_var, values=["All Fields", "Name", "Date of Birth", "Time of Birth", "Place of Birth"], state="readonly", width=14)
        filter_combo.pack(side=tk.LEFT, padx=5)
        filter_combo.bind("<<ComboboxSelected>>", lambda e: self.on_search())

        # Live Results Count Indicator
        self.results_count_var = tk.StringVar(value="Showing 0 records")
        tk.Label(inner_search, textvariable=self.results_count_var, font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#2563eb").pack(side=tk.RIGHT, padx=10)

        # Middle Content Area (Split View: Treeview Table + Details Panel)
        content_frame = tk.Frame(self.search_tab, bg="#f8fafc")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Left: Treeview Table
        table_frame = tk.Frame(content_frame, bg="#ffffff", bd=1, relief="solid")
        table_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        columns = ("id", "name", "dob", "tob", "pob")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")
        
        self.tree.heading("id", text="ID", command=lambda: self.sort_tree("id", False))
        self.tree.heading("name", text="Name", command=lambda: self.sort_tree("name", False))
        self.tree.heading("dob", text="Date of Birth", command=lambda: self.sort_tree("dob", False))
        self.tree.heading("tob", text="Time of Birth", command=lambda: self.sort_tree("tob", False))
        self.tree.heading("pob", text="Place of Birth", command=lambda: self.sort_tree("pob", False))

        self.tree.column("id", width=75, minwidth=65, anchor="center")
        self.tree.column("name", width=220, minwidth=150)
        self.tree.column("dob", width=110, minwidth=90, anchor="center")
        self.tree.column("tob", width=100, minwidth=80, anchor="center")
        self.tree.column("pob", width=180, minwidth=120)

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<<TreeviewSelect>>", self.on_record_select)

        # Right: Detail Card Panel
        detail_frame = tk.Frame(content_frame, bg="#ffffff", bd=1, relief="solid", width=280)
        detail_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 0))
        detail_frame.pack_propagate(False)

        detail_title = tk.Label(detail_frame, text="Client Summary", font=("Segoe UI", 11, "bold"), bg="#f1f5f9", fg="#0f172a", anchor="w", padx=10, pady=8)
        detail_title.pack(fill=tk.X)

        self.detail_container = tk.Frame(detail_frame, bg="#ffffff")
        self.detail_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.lbl_det_id = tk.Label(self.detail_container, text="Select a client row to view details.", font=("Segoe UI", 9), fg="#64748b", bg="#ffffff", wraplength=240, justify="left")
        self.lbl_det_id.pack(anchor="w", pady=5)

        self.lbl_det_name = tk.Label(self.detail_container, text="", font=("Segoe UI", 12, "bold"), fg="#0f172a", bg="#ffffff", wraplength=240, justify="left")
        self.lbl_det_name.pack(anchor="w", pady=(10, 2))

        self.lbl_det_dob = tk.Label(self.detail_container, text="", font=("Segoe UI", 9), fg="#334155", bg="#ffffff", wraplength=240, justify="left")
        self.lbl_det_dob.pack(anchor="w", pady=2)

        self.lbl_det_tob = tk.Label(self.detail_container, text="", font=("Segoe UI", 9), fg="#334155", bg="#ffffff", wraplength=240, justify="left")
        self.lbl_det_tob.pack(anchor="w", pady=2)

        self.lbl_det_pob = tk.Label(self.detail_container, text="", font=("Segoe UI", 9), fg="#334155", bg="#ffffff", wraplength=240, justify="left")
        self.lbl_det_pob.pack(anchor="w", pady=2)

        self.copy_btn = ttk.Button(self.detail_container, text="📋 Copy Client Info", style="Secondary.TButton", command=self.copy_selected_info)
        self.copy_btn.pack(anchor="w", pady=(15, 0))
        self.copy_btn.pack_forget() # Hidden until selection

        # Delete Client Button with Red Border
        self.delete_btn = tk.Button(
            self.detail_container,
            text="🗑️ Delete Client",
            font=("Segoe UI", 9, "bold"),
            fg="#dc2626",
            bg="#fef2f2",
            activeforeground="#991b1b",
            activebackground="#fee2e2",
            bd=1,
            relief="solid",
            highlightbackground="#dc2626",
            highlightcolor="#dc2626",
            highlightthickness=1,
            cursor="hand2",
            padx=10,
            pady=5,
            command=self.delete_selected_client
        )
        self.delete_btn.pack(anchor="w", pady=(8, 0))
        self.delete_btn.pack_forget() # Hidden until selection

    def build_append_tab(self):
        # Card Container for Append Form
        form_card = tk.Frame(self.append_tab, bg="#ffffff", bd=1, relief="solid", width=550)
        form_card.pack(pady=30, padx=20)
        
        card_header = tk.Label(form_card, text="Register New Client Record", font=("Segoe UI", 13, "bold"), bg="#f1f5f9", fg="#0f172a", anchor="w", padx=15, pady=12)
        card_header.pack(fill=tk.X)
        
        form_body = tk.Frame(form_card, bg="#ffffff")
        form_body.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)

        # Name Input
        tk.Label(form_body, text="Full Name *", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#1e293b").pack(anchor="w", pady=(5, 2))
        self.entry_name = tk.Entry(form_body, font=("Segoe UI", 10), width=45, bd=1, relief="solid")
        self.entry_name.pack(anchor="w", fill=tk.X, ipady=4, pady=(0, 15))

        # Date of Birth Input
        tk.Label(form_body, text="Date of Birth (e.g. 18-03-2004)", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#1e293b").pack(anchor="w", pady=(0, 2))
        self.entry_dob = tk.Entry(form_body, font=("Segoe UI", 10), width=45, bd=1, relief="solid")
        self.entry_dob.pack(anchor="w", fill=tk.X, ipady=4, pady=(0, 15))

        # Time of Birth Input
        tk.Label(form_body, text="Time of Birth (e.g. 5.30pm)", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#1e293b").pack(anchor="w", pady=(0, 2))
        self.entry_tob = tk.Entry(form_body, font=("Segoe UI", 10), width=45, bd=1, relief="solid")
        self.entry_tob.pack(anchor="w", fill=tk.X, ipady=4, pady=(0, 15))

        # Place of Birth Input
        tk.Label(form_body, text="Place of Birth (e.g. Bangalore)", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#1e293b").pack(anchor="w", pady=(0, 2))
        self.entry_pob = tk.Entry(form_body, font=("Segoe UI", 10), width=45, bd=1, relief="solid")
        self.entry_pob.pack(anchor="w", fill=tk.X, ipady=4, pady=(0, 20))

        # Action Buttons
        btn_frame = tk.Frame(form_body, bg="#ffffff")
        btn_frame.pack(anchor="w", fill=tk.X)

        save_btn = ttk.Button(btn_frame, text="💾 Save Record to JSON", style="Primary.TButton", command=self.append_record)
        save_btn.pack(side=tk.LEFT, padx=(0, 10))

        clear_form_btn = ttk.Button(btn_frame, text="Reset Form", style="Secondary.TButton", command=self.clear_append_form)
        clear_form_btn.pack(side=tk.LEFT)

        # Feedback notification message
        self.append_msg_var = tk.StringVar()
        self.lbl_append_msg = tk.Label(form_body, textvariable=self.append_msg_var, font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#16a34a")
        self.lbl_append_msg.pack(anchor="w", pady=(15, 0))

    def on_search(self):
        """Dynamically filters and displays records as the user types"""
        query = self.search_var.get().strip().lower()
        field_filter = self.filter_field_var.get()

        self.filtered_records = []
        for r in self.records:
            if not query:
                self.filtered_records.append(r)
            else:
                if field_filter == "Name":
                    match = query in r["name"].lower()
                elif field_filter == "Date of Birth":
                    match = query in r["dob"].lower()
                elif field_filter == "Time of Birth":
                    match = query in r["tob"].lower()
                elif field_filter == "Place of Birth":
                    match = query in r["pob"].lower()
                else: # All Fields
                    match = (query in r["name"].lower() or 
                             query in r["dob"].lower() or 
                             query in r["tob"].lower() or 
                             query in r["pob"].lower() or
                             query in r["id"].lower())
                if match:
                    self.filtered_records.append(r)

        # Repopulate treeview
        self.tree.delete(*self.tree.get_children())
        for idx, rec in enumerate(self.filtered_records):
            tag = "even" if idx % 2 == 0 else "odd"
            self.tree.insert("", tk.END, values=(rec["id"], rec["name"], rec["dob"], rec["tob"], rec["pob"]), tags=(tag,))
        
        self.tree.tag_configure("even", background="#ffffff")
        self.tree.tag_configure("odd", background="#f8fafc")

        # Update indicators
        total = len(self.records)
        shown = len(self.filtered_records)
        self.stats_header_var.set(f"Total Records: {total}")
        self.results_count_var.set(f"Showing {shown} of {total} records")
        self.status_var.set(f"Loaded {total} total records | Active filter: {shown} matching records.")

    def clear_search(self):
        self.search_var.set("")
        self.filter_field_var.set("All Fields")
        self.search_entry.focus_set()

    def clear_details(self):
        self.lbl_det_id.config(text="Select a client row to view details.", fg="#64748b")
        self.lbl_det_name.config(text="")
        self.lbl_det_dob.config(text="")
        self.lbl_det_tob.config(text="")
        self.lbl_det_pob.config(text="")
        self.copy_btn.pack_forget()
        self.delete_btn.pack_forget()

    def on_record_select(self, event):
        selected_items = self.tree.selection()
        if not selected_items:
            return
        
        item = selected_items[0]
        values = self.tree.item(item, "values")
        if values:
            rec_id, name, dob, tob, pob = values
            self.lbl_det_id.config(text=f"ID: {rec_id}", fg="#2563eb")
            self.lbl_det_name.config(text=name)
            self.lbl_det_dob.config(text=f"📅 Date of Birth:\n   {dob if dob else 'N/A'}")
            self.lbl_det_tob.config(text=f"⏰ Time of Birth:\n   {tob if tob else 'N/A'}")
            self.lbl_det_pob.config(text=f"📍 Place of Birth:\n   {pob if pob else 'N/A'}")
            self.copy_btn.pack(anchor="w", pady=(15, 0))
            self.delete_btn.pack(anchor="w", pady=(8, 0))

    def copy_selected_info(self):
        selected_items = self.tree.selection()
        if selected_items:
            item = selected_items[0]
            v = self.tree.item(item, "values")
            info_str = f"Client ID: {v[0]}\nName: {v[1]}\nDate of Birth: {v[2]}\nTime of Birth: {v[3]}\nPlace of Birth: {v[4]}"
            self.root.clipboard_clear()
            self.root.clipboard_append(info_str)
            self.status_var.set(f"Copied client details for '{v[1]}' to clipboard!")

    def delete_selected_client(self):
        selected_items = self.tree.selection()
        if not selected_items:
            return
        
        item = selected_items[0]
        values = self.tree.item(item, "values")
        if values:
            rec_id, name = values[0], values[1]
            confirm = messagebox.askyesno(
                "Confirm Deletion",
                f"Are you sure you want to delete this client record?\n\nClient: {name} ({rec_id})\n\nThis action will remove the record from JSON database.",
                icon="warning"
            )
            if confirm:
                self.records = [r for r in self.records if r["id"] != rec_id]
                if self.save_data():
                    self.on_search()
                    self.clear_details()
                    self.status_var.set(f"Deleted record '{name}' ({rec_id}) from JSON database.")

    def append_record(self):
        name = self.entry_name.get().strip()
        dob = self.entry_dob.get().strip()
        tob = self.entry_tob.get().strip()
        pob = self.entry_pob.get().strip()

        if not name:
            self.lbl_append_msg.config(text="⚠️ Error: Name field is required!", fg="#dc2626")
            self.entry_name.focus_set()
            return

        # Generate unique ID
        next_num = len(self.records) + 1
        new_id = f"AST-{next_num:04d}"

        new_record = {
            "id": new_id,
            "name": name,
            "dob": dob,
            "tob": tob,
            "pob": pob
        }

        self.records.append(new_record)
        
        if self.save_data():
            self.lbl_append_msg.config(text=f"✅ Successfully added '{name}' ({new_id}) to JSON!", fg="#16a34a")
            self.clear_append_form(reset_msg=False)
            self.on_search() # Refresh search tab
            
            # Switch back to search tab after 1 second or let user see
            self.root.after(1200, lambda: self.lbl_append_msg.config(text=""))

    def clear_append_form(self, reset_msg=True):
        self.entry_name.delete(0, tk.END)
        self.entry_dob.delete(0, tk.END)
        self.entry_tob.delete(0, tk.END)
        self.entry_pob.delete(0, tk.END)
        if reset_msg:
            self.append_msg_var.set("")
        self.entry_name.focus_set()

    def sort_tree(self, col, reverse):
        l = [(self.tree.set(k, col), k) for k in self.tree.get_children('')]
        l.sort(reverse=reverse)
        for index, (val, k) in enumerate(l):
            self.tree.move(k, '', index)
        self.tree.heading(col, command=lambda: self.sort_tree(col, not reverse))


def main():
    root = tk.Tk()
    app = AstrologyApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

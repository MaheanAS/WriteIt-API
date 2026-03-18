import customtkinter as ctk
import requests

# Your API base URL - change this if you deploy later
BASE_URL = "http://127.0.0.1:8000"

# App appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class WriteItApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("WriteIt")
        self.geometry("900x600")
        self.resizable(False, False)
        
        # This stores the JWT token after login
        self.token = None
        self.current_note_id = None
        
        # Start with login screen
        self.show_login_screen()

    # ─────────────────────────────────────────
    # LOGIN SCREEN
    # ─────────────────────────────────────────
    def show_login_screen(self):
        self.clear_screen()
        
        # Center frame
        frame = ctk.CTkFrame(self, width=400, height=400)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        ctk.CTkLabel(
            frame, 
            text="WriteIt", 
            font=ctk.CTkFont(size=32, weight="bold")
        ).pack(pady=(40, 5))
        
        ctk.CTkLabel(
            frame, 
            text="Your personal notes", 
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(pady=(0, 30))
        
        # Email field
        ctk.CTkLabel(frame, text="Email").pack(anchor="w", padx=40)
        self.email_entry = ctk.CTkEntry(
            frame, width=320, placeholder_text="Enter your email"
        )
        self.email_entry.pack(pady=(4, 16), padx=40)
        
        # Password field
        ctk.CTkLabel(frame, text="Password").pack(anchor="w", padx=40)
        self.password_entry = ctk.CTkEntry(
            frame, width=320, placeholder_text="Enter your password", show="*"
        )
        self.password_entry.pack(pady=(4, 24), padx=40)
        
        # Error label
        self.login_error = ctk.CTkLabel(frame, text="", text_color="red")
        self.login_error.pack()
        
        # Login button
        ctk.CTkButton(
            frame, text="Login", width=320, command=self.handle_login
        ).pack(pady=(8, 12), padx=40)
        
        # Register button
        ctk.CTkButton(
            frame, text="Create account", width=320,
            fg_color="transparent", border_width=1,
            command=self.show_register_screen
        ).pack(padx=40, pady=(0, 40))

    # ─────────────────────────────────────────
    # REGISTER SCREEN
    # ─────────────────────────────────────────
    def show_register_screen(self):
        self.clear_screen()
        
        frame = ctk.CTkFrame(self, width=400, height=460)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(
            frame,
            text="Create account",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(pady=(40, 30))
        
        # Name field
        ctk.CTkLabel(frame, text="Name").pack(anchor="w", padx=40)
        self.reg_name = ctk.CTkEntry(
            frame, width=320, placeholder_text="Your name"
        )
        self.reg_name.pack(pady=(4, 16), padx=40)
        
        # Email field
        ctk.CTkLabel(frame, text="Email").pack(anchor="w", padx=40)
        self.reg_email = ctk.CTkEntry(
            frame, width=320, placeholder_text="Your email"
        )
        self.reg_email.pack(pady=(4, 16), padx=40)
        
        # Password field
        ctk.CTkLabel(frame, text="Password").pack(anchor="w", padx=40)
        self.reg_password = ctk.CTkEntry(
            frame, width=320, placeholder_text="Your password", show="*"
        )
        self.reg_password.pack(pady=(4, 24), padx=40)
        
        # Error label
        self.reg_error = ctk.CTkLabel(frame, text="", text_color="red")
        self.reg_error.pack()
        
        # Register button
        ctk.CTkButton(
            frame, text="Register", width=320, command=self.handle_register
        ).pack(pady=(8, 12), padx=40)
        
        # Back to login
        ctk.CTkButton(
            frame, text="Back to login", width=320,
            fg_color="transparent", border_width=1,
            command=self.show_login_screen
        ).pack(padx=40, pady=(0, 40))

    # ─────────────────────────────────────────
    # NOTES SCREEN
    # ─────────────────────────────────────────
    def show_notes_screen(self):
        self.clear_screen()
        
        # Left sidebar — notes list
        sidebar = ctk.CTkFrame(self, width=280, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        
        # Sidebar header
        header = ctk.CTkFrame(sidebar, fg_color="transparent")
        header.pack(fill="x", padx=16, pady=16)
        
        ctk.CTkLabel(
            header, text="WriteIt",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(side="left")
        
        ctk.CTkButton(
            header, text="+ New", width=70,
            command=self.new_note
        ).pack(side="right")
        
        # Notes list
        self.notes_list_frame = ctk.CTkScrollableFrame(sidebar)
        self.notes_list_frame.pack(fill="both", expand=True, padx=8, pady=8)
        
        # Logout button at bottom
        ctk.CTkButton(
            sidebar, text="Logout",
            fg_color="transparent", border_width=1,
            command=self.handle_logout
        ).pack(padx=16, pady=16, fill="x")
        
        # Right side — note editor
        editor_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        editor_frame.pack(side="right", fill="both", expand=True)
        
        # Title field
        self.title_entry = ctk.CTkEntry(
            editor_frame,
            placeholder_text="Note title",
            font=ctk.CTkFont(size=20, weight="bold"),
            border_width=0,
            fg_color="transparent"
        )
        self.title_entry.pack(fill="x", padx=24, pady=(24, 8))
        
        # Content field
        self.content_text = ctk.CTkTextbox(
            editor_frame,
            font=ctk.CTkFont(size=14),
            border_width=0,
            fg_color="transparent"
        )
        self.content_text.pack(fill="both", expand=True, padx=24, pady=8)
        
        # Bottom buttons
        btn_frame = ctk.CTkFrame(editor_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=24, pady=16)
        
        ctk.CTkButton(
            btn_frame, text="Save note",
            command=self.save_note
        ).pack(side="left")
        
        ctk.CTkButton(
            btn_frame, text="Delete note",
            fg_color="red", hover_color="#cc0000",
            command=self.delete_note
        ).pack(side="right")
        
        # Status label
        self.status_label = ctk.CTkLabel(
            btn_frame, text="", text_color="gray"
        )
        self.status_label.pack(side="left", padx=16)
        
        # Load notes from API
        self.load_notes()

    # ─────────────────────────────────────────
    # API CALLS
    # ─────────────────────────────────────────
    def handle_login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()
        
        if not email or not password:
            self.login_error.configure(text="Please fill in all fields")
            return
        
        try:
            response = requests.post(
                f"{BASE_URL}/auth/login",
                data={"username": email, "password": password}
            )
            if response.status_code == 200:
                self.token = response.json()["access_token"]
                self.show_notes_screen()
            else:
                self.login_error.configure(text="Invalid email or password")
        except requests.exceptions.ConnectionError:
            self.login_error.configure(text="Cannot connect to server. Is it running?")

    def handle_register(self):
        name = self.reg_name.get()
        email = self.reg_email.get()
        password = self.reg_password.get()
        
        if not name or not email or not password:
            self.reg_error.configure(text="Please fill in all fields")
            return
        
        try:
            response = requests.post(
                f"{BASE_URL}/auth/register",
                json={"name": name, "email": email, "password": password}
            )
            if response.status_code == 200:
                self.show_login_screen()
            else:
                self.reg_error.configure(text="Email already registered")
        except requests.exceptions.ConnectionError:
            self.reg_error.configure(text="Cannot connect to server")

    def load_notes(self):
        try:
            response = requests.get(
                f"{BASE_URL}/notes/",
                headers={"Authorization": f"Bearer {self.token}"}
            )
            if response.status_code == 200:
                notes = response.json()
                self.render_notes_list(notes)
        except requests.exceptions.ConnectionError:
            pass

    def render_notes_list(self, notes):
        # Clear existing list
        for widget in self.notes_list_frame.winfo_children():
            widget.destroy()
        
        if not notes:
            ctk.CTkLabel(
                self.notes_list_frame,
                text="No notes yet.\nClick + New to start.",
                text_color="gray"
            ).pack(pady=20)
            return
        
        for note in notes:
            btn = ctk.CTkButton(
                self.notes_list_frame,
                text=note["title"],
                anchor="w",
                fg_color="transparent",
                hover_color=("gray85", "gray25"),
                command=lambda n=note: self.open_note(n)
            )
            btn.pack(fill="x", pady=2)

    def open_note(self, note):
        self.current_note_id = note["note_id"]
        self.title_entry.delete(0, "end")
        self.title_entry.insert(0, note["title"])
        self.content_text.delete("1.0", "end")
        self.content_text.insert("1.0", note["content"])
        self.status_label.configure(text="")

    def new_note(self):
        self.current_note_id = None
        self.title_entry.delete(0, "end")
        self.content_text.delete("1.0", "end")
        self.title_entry.focus()
        self.status_label.configure(text="")

    def save_note(self):
        title = self.title_entry.get()
        content = self.content_text.get("1.0", "end").strip()
        
        if not title or not content:
            self.status_label.configure(text="Title and content required", text_color="red")
            return
        
        headers = {"Authorization": f"Bearer {self.token}"}
        
        try:
            if self.current_note_id:
                # Update existing note
                response = requests.patch(
                    f"{BASE_URL}/notes/{self.current_note_id}",
                    json={"title": title, "content": content},
                    headers=headers
                )
            else:
                # Create new note
                response = requests.post(
                    f"{BASE_URL}/notes/",
                    json={"title": title, "content": content},
                    headers=headers
                )
                if response.status_code == 200:
                    self.current_note_id = response.json().get("note_id")
            
            if response.status_code == 200:
                self.status_label.configure(text="Saved", text_color="green")
                self.load_notes()
            else:
                self.status_label.configure(text="Failed to save", text_color="red")
        except requests.exceptions.ConnectionError:
            self.status_label.configure(text="Connection error", text_color="red")

    def delete_note(self):
        if not self.current_note_id:
            self.status_label.configure(text="No note selected", text_color="red")
            return
        
        try:
            response = requests.delete(
                f"{BASE_URL}/notes/{self.current_note_id}",
                headers={"Authorization": f"Bearer {self.token}"}
            )
            if response.status_code == 200:
                self.current_note_id = None
                self.title_entry.delete(0, "end")
                self.content_text.delete("1.0", "end")
                self.status_label.configure(text="Deleted", text_color="gray")
                self.load_notes()
        except requests.exceptions.ConnectionError:
            self.status_label.configure(text="Connection error", text_color="red")

    def handle_logout(self):
        self.token = None
        self.current_note_id = None
        self.show_login_screen()

    # ─────────────────────────────────────────
    # UTILITY
    # ─────────────────────────────────────────
    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    app = WriteItApp()
    app.mainloop()



import customtkinter as ctk

# --- Core Application Configuration ---
ctk.set_appearance_mode("System")  # Respects macOS Dark/Light mode automatically
ctk.set_default_color_theme("blue")  # Options: "blue", "green", "dark-blue"


class MinecraftControlPanel(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("Minecraft Server Control Panel")
        self.geometry("900x600")
        self.minsize(800, 500)

        # --- Grid Layout Configuration ---
        # A 1x2 grid: Left sidebar for navigation/status, Right main frame for controls
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # --- UI Elements ---
        self.create_sidebar()
        self.create_main_frame()

    def create_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Admin Dashboard",
                                       font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

    def create_main_frame(self):
        self.main_frame = ctk.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.welcome_label = ctk.CTkLabel(self.main_frame, text="Server Properties Engine Unloaded",
                                          font=ctk.CTkFont(size=16))
        self.welcome_label.pack(pady=20)


if __name__ == "__main__":
    app = MinecraftControlPanel()
    app.mainloop()
import tkinter as tk
from tkinter import ttk, font, messagebox, Menu, filedialog

# --- Kamus Morse ---
TEXT_TO_MORSE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----', ',': '--..--', '.': '.-.-.-', '?': '..--..',
    ' ': '/'
}

MORSE_TO_TEXT = {value: key for key, value in TEXT_TO_MORSE.items()}

# --- Kelas Utama Aplikasi ---
class CompleteMorseConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Morse Code Converter Lengkap")
        self.root.geometry("600x550")
        self.root.resizable(False, False)

        # --- Palet Warna & Font ---
        self.BG_COLOR = "#282c34"
        self.WIDGET_COLOR = "#3c4049"
        self.TEXT_COLOR = "#abb2bf"
        self.ACCENT_COLOR = "#61afef"
        self.SUCCESS_COLOR = "#98c379"
        self.BUTTON_TEXT_COLOR = "#ffffff"
        
        self.default_font = font.Font(family="Segoe UI", size=11)
        self.mono_font = font.Font(family="Consolas", size=11)
        self.title_font = font.Font(family="Segoe UI", size=12, weight="bold")
        
        self.style = ttk.Style(self.root)
        self.style.theme_use('clam')
        self.configure_styles()
        
        self.current_mode = "text_to_morse"
        
        self.create_menu()
        self.create_widgets()
        self.create_context_menu()
        self.update_ui_for_mode()

    def configure_styles(self):
        self.root.config(bg=self.BG_COLOR)
        self.style.configure('TFrame', background=self.BG_COLOR)
        self.style.configure('TLabel', background=self.BG_COLOR, foreground=self.TEXT_COLOR, font=self.default_font)
        self.style.configure('Title.TLabel', font=self.title_font, foreground=self.BUTTON_TEXT_COLOR)
        self.style.configure('TButton', background=self.ACCENT_COLOR, foreground=self.BUTTON_TEXT_COLOR,
                             font=("Segoe UI", 10, "bold"), borderwidth=0, padding=8)
        self.style.map('TButton', background=[('active', '#5294cf')])
        self.style.configure('Success.TButton', background=self.SUCCESS_COLOR, foreground=self.BUTTON_TEXT_COLOR)
        self.style.map('Success.TButton', background=[('active', self.SUCCESS_COLOR)])
        # Style untuk Treeview/Tabel
        self.style.configure("Treeview", background=self.WIDGET_COLOR, foreground=self.TEXT_COLOR,
                             fieldbackground=self.WIDGET_COLOR, rowheight=25)
        self.style.configure("Treeview.Heading", background=self.BG_COLOR, foreground=self.BUTTON_TEXT_COLOR,
                             font=("Segoe UI", 10, "bold"))
        self.style.map("Treeview.Heading", background=[('active', self.WIDGET_COLOR)])

    def create_menu(self):
        menubar = Menu(self.root)
        self.root.config(menu=menubar)

        # Menu File
        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Buka File...", command=self.open_file)
        file_menu.add_command(label="Simpan Hasil...", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Keluar", command=self.root.quit)

        # Menu Edit
        edit_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Salin Hasil", command=self.copy_to_clipboard)

        # Menu Mode
        mode_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Mode", menu=mode_menu)
        mode_menu.add_command(label="Teks ke Morse", command=lambda: self.set_mode("text_to_morse"))
        mode_menu.add_command(label="Morse ke Teks", command=lambda: self.set_mode("morse_to_text"))

        # Menu Bantuan
        help_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Bantuan", menu=help_menu)
        help_menu.add_command(label="Tabel Kode Morse", command=self.show_reference_table)

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_rowconfigure(4, weight=1)

        self.input_label = ttk.Label(main_frame, style='Title.TLabel')
        self.input_label.grid(row=0, column=0, sticky="w", pady=(0, 5))
        
        self.input_text = tk.Text(main_frame, height=6, bg=self.WIDGET_COLOR, fg=self.TEXT_COLOR,
                                  font=self.default_font, relief="flat", borderwidth=5,
                                  insertbackground=self.BUTTON_TEXT_COLOR)
        self.input_text.grid(row=1, column=0, sticky="nsew")

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, pady=20)
        
        self.convert_button = ttk.Button(button_frame, text="Konversi", command=self.perform_conversion)
        self.convert_button.pack(side=tk.LEFT, padx=5)
        self.swap_button = ttk.Button(button_frame, text="Tukar Mode", command=self.swap_modes)
        self.swap_button.pack(side=tk.LEFT, padx=5)
        self.copy_button = ttk.Button(button_frame, text="Salin Hasil", command=self.copy_to_clipboard)
        self.copy_button.pack(side=tk.LEFT, padx=5)
        self.clear_button = ttk.Button(button_frame, text="Bersihkan", command=self.clear_fields)
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        self.output_label = ttk.Label(main_frame, style='Title.TLabel')
        self.output_label.grid(row=3, column=0, sticky="w", pady=(0, 5))

        self.output_text = tk.Text(main_frame, height=6, bg=self.WIDGET_COLOR, fg=self.TEXT_COLOR,
                                   font=self.mono_font, relief="flat", borderwidth=5, state="disabled")
        self.output_text.grid(row=4, column=0, sticky="nsew")

    def create_context_menu(self):
        self.context_menu = Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Salin", command=self.copy_to_clipboard)
        self.output_text.bind("<Button-3>", self.show_context_menu)

    def show_context_menu(self, event):
        self.context_menu.post(event.x_root, event.y_root)

    def set_mode(self, mode):
        self.current_mode = mode
        self.update_ui_for_mode()

    def update_ui_for_mode(self):
        if self.current_mode == "text_to_morse":
            self.input_label.config(text="Teks Biasa")
            self.output_label.config(text="Kode Morse")
        else:
            self.input_label.config(text="Kode Morse")
            self.output_label.config(text="Teks Biasa")
        self.clear_fields()

    def swap_modes(self):
        self.current_mode = "morse_to_text" if self.current_mode == "text_to_morse" else "text_to_morse"
        self.update_ui_for_mode()

    def clear_fields(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state="disabled")

    def perform_conversion(self):
        input_data = self.input_text.get("1.0", tk.END).strip()
        if not input_data: return
        result = ""
        try:
            if self.current_mode == "text_to_morse":
                result = ' '.join(TEXT_TO_MORSE[char.upper()] for char in input_data)
            else:
                result = ''.join(MORSE_TO_TEXT[code] for code in input_data.split(' ') if code)
        except KeyError as e:
            messagebox.showerror("Input Tidak Valid", f"Karakter atau kode '{e.args[0]}' tidak dikenali.")
            return
        
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", result)
        self.output_text.config(state="disabled")

    def copy_to_clipboard(self):
        text_to_copy = self.output_text.get("1.0", tk.END).strip()
        if text_to_copy:
            self.root.clipboard_clear()
            self.root.clipboard_append(text_to_copy)
            original_text = self.copy_button.cget("text")
            self.copy_button.config(text="Tersalin!", style="Success.TButton")
            self.root.after(1500, lambda: self.copy_button.config(text=original_text, style="TButton"))

    # --- FITUR BARU ---
    def open_file(self):
        try:
            filepath = filedialog.askopenfilename(
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            if not filepath:
                return
            
            with open(filepath, "r", encoding="utf-8") as file:
                text_content = file.read()
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", text_content)
        except Exception as e:
            messagebox.showerror("Gagal Membuka File", f"Terjadi kesalahan: {e}")

    def save_file(self):
        text_to_save = self.output_text.get("1.0", tk.END).strip()
        if not text_to_save:
            messagebox.showwarning("Tidak Ada Hasil", "Kotak hasil masih kosong, tidak ada yang bisa disimpan.")
            return
        try:
            filepath = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            if not filepath:
                return
                
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(text_to_save)
        except Exception as e:
            messagebox.showerror("Gagal Menyimpan File", f"Terjadi kesalahan: {e}")
            
    def show_reference_table(self):
        # Membuat jendela baru (Toplevel)
        ref_window = tk.Toplevel(self.root)
        ref_window.title("Tabel Referensi Kode Morse")
        ref_window.geometry("300x500")
        ref_window.resizable(False, True)
        ref_window.configure(bg=self.BG_COLOR)
        ref_window.transient(self.root) # Membuat jendela ini selalu di atas jendela utama
        ref_window.grab_set() # Modal: Mencegah interaksi dengan jendela utama

        # Membuat Treeview untuk tabel
        columns = ('char', 'morse')
        tree = ttk.Treeview(ref_window, columns=columns, show='headings')
        
        tree.heading('char', text='Karakter')
        tree.heading('morse', text='Kode Morse')
        tree.column('char', width=100, anchor=tk.CENTER)
        tree.column('morse', width=150, anchor=tk.W)

        # Memasukkan data dari kamus ke tabel
        sorted_morse = sorted(TEXT_TO_MORSE.items()) # Urutkan berdasarkan abjad
        for char, morse_code in sorted_morse:
            display_char = f"'{char}'" if char != ' ' else "'Spasi'"
            tree.insert('', tk.END, values=(display_char, morse_code))
            
        # Scrollbar jika daftar panjang
        scrollbar = ttk.Scrollbar(ref_window, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

if __name__ == "__main__":
    root = tk.Tk()
    app = CompleteMorseConverter(root)
    root.mainloop()
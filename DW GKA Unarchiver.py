import os
import zipfile
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class GKAExtractorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GKA Archive Extractor")
        self.root.geometry("900x500")

        self.input_dir = ""
        self.output_dir = ""

        # Maps listbox index → (zip_path, gka_name)
        self.gka_index = []

        self.build_ui()

    def build_ui(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill="both", expand=True)

        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill="x")

        ttk.Button(btn_frame, text="Select Input Folder", command=self.select_input).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Select Output Folder", command=self.select_output).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Unarchive Selected GKA(s)", command=self.extract_selected).pack(side="right", padx=5)

        # Listbox
        self.listbox = tk.Listbox(frame, selectmode=tk.EXTENDED)
        self.listbox.pack(fill="both", expand=True, pady=10)

        scrollbar = ttk.Scrollbar(self.listbox, orient="vertical", command=self.listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.listbox.config(yscrollcommand=scrollbar.set)

    def select_input(self):
        path = filedialog.askdirectory(title="Select Root Folder (e.g. VMT auto / 2026 / 1)")
        if not path:
            return

        self.input_dir = path
        self.scan_for_gkas()

    def select_output(self):
        path = filedialog.askdirectory(title="Select Output Folder")
        if path:
            self.output_dir = path

    def scan_for_gkas(self):
        self.listbox.delete(0, tk.END)
        self.gka_index.clear()

        if not os.path.isdir(self.input_dir):
            return

        for root, _, files in os.walk(self.input_dir):
            for file in files:
                if file.lower().endswith(".zip"):
                    zip_path = os.path.join(root, file)
                    try:
                        with zipfile.ZipFile(zip_path, "r") as z:
                            for name in z.namelist():
                                if name.lower().endswith(".gka"):
                                    self.gka_index.append((zip_path, name))
                    except zipfile.BadZipFile:
                        continue

        # Sort by GKA filename (timestamp-first naming assumed)
        self.gka_index.sort(key=lambda x: os.path.basename(x[1]))

        for zip_path, gka_name in self.gka_index:
            display = f"{os.path.basename(gka_name)}  [{os.path.basename(zip_path)}]"
            self.listbox.insert(tk.END, display)

        messagebox.showinfo("Scan Complete", f"Found {len(self.gka_index)} GKA file(s).")

    def extract_selected(self):
        if not self.output_dir:
            messagebox.showerror("Error", "Please select an output folder.")
            return

        selections = self.listbox.curselection()
        if not selections:
            messagebox.showwarning("No Selection", "Select at least one GKA file.")
            return

        extracted = 0

        for idx in selections:
            zip_path, gka_name = self.gka_index[idx]
            try:
                with zipfile.ZipFile(zip_path, "r") as z:
                    out_path = os.path.join(self.output_dir, os.path.basename(gka_name))
                    with z.open(gka_name) as src, open(out_path, "wb") as dst:
                        dst.write(src.read())
                extracted += 1
            except Exception as e:
                messagebox.showerror("Extraction Error", str(e))
                return

        messagebox.showinfo("Done", f"Extracted {extracted} GKA file(s).")

if __name__ == "__main__":
    root = tk.Tk()
    app = GKAExtractorApp(root)
    root.mainloop()

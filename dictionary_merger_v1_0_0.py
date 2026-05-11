"""
================================================================================
 Dictionary Merger
================================================================================
 Version  : 1.0.0
 Released : 2025
 Author   : Krystian Zarzecki
 Brand    : Laboratorium Elektroniki (Wezafon Sp. z o.o.)
 Role     : Court-Appointed Expert in Digital Forensics & Teleinformatics
            District Court in Tarnobrzeg, Poland
 Web      : https://laboratorium-elektroniki.pl
 GitHub   : https://github.com/studiogsm
 Facebook : https://facebook.com/LaboratoriumElektroniki
--------------------------------------------------------------------------------
 Purpose  : Simple GUI tool for merging multiple .txt dictionary / wordlist
            files into one combined wordlist (for bruteforce / password
            recovery in digital forensics workflows).
 Default UI language: ENGLISH   (switchable to Polish from the menu)
--------------------------------------------------------------------------------
 Requirements:
     pip install tkinterdnd2     # optional, enables drag and drop
 Build to standalone EXE:
     pip install pyinstaller
     pyinstaller --onefile --windowed --name "DictionaryMerger_v1_0_0" ^
                 --collect-all tkinterdnd2 dictionary_merger_v1_0_0.py
--------------------------------------------------------------------------------
 (c) 2025 Krystian Zarzecki / Laboratorium Elektroniki.
 For authorized forensic use only.
================================================================================
"""

import os
import sys
import json
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

# Optional drag-and-drop support
try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
    DND_AVAILABLE = True
except ImportError:
    DND_AVAILABLE = False


# ============================================================================
# Application metadata
# ============================================================================
APP_NAME      = "Dictionary Merger"
APP_VERSION   = "1.0.0"
APP_BUILD     = "2025"

AUTHOR_NAME   = "Krystian Zarzecki"
AUTHOR_BRAND  = "Laboratorium Elektroniki"
AUTHOR_LEGAL  = "Wezafon Sp. z o.o."
AUTHOR_ROLE   = "Court-Appointed Expert in Digital Forensics & Teleinformatics"
AUTHOR_COURT  = "District Court in Tarnobrzeg, Poland"
AUTHOR_WEB    = "https://laboratorium-elektroniki.pl"
AUTHOR_GH     = "https://github.com/studiogsm"
AUTHOR_FB     = "https://facebook.com/LaboratoriumElektroniki"

CONFIG_FILE   = Path.home() / ".dictionary_merger_config.json"


# ============================================================================
# Translations
# ============================================================================
TR = {
    "EN": {
        "title":            "Dictionary Merger",
        "menu_file":        "File",
        "menu_lang":        "Language",
        "menu_help":        "Help",
        "menu_about":       "About",
        "menu_exit":        "Exit",
        "lang_en":          "English",
        "lang_pl":          "Polski",
        "section_files":    " Wordlist files (drag and drop or add manually) ",
        "section_output":   " Output file ",
        "hint_dnd_on":      "Drop .txt files on the list, or use the buttons below.",
        "hint_dnd_off":     "Drag and drop unavailable (install tkinterdnd2). Use the buttons below.",
        "btn_add":          "+ Add files",
        "btn_remove":       "- Remove selected",
        "btn_clear":        "Clear list",
        "btn_up":           "Move up",
        "btn_down":         "Move down",
        "count":            "Files: {n}",
        "lbl_folder":       "Folder:",
        "lbl_name":         "Name:",
        "btn_browse":       "Browse...",
        "btn_merge":        "MERGE FILES",
        "status_ready":     "Ready.",
        "status_added":     "Files added: {n}",
        "status_merging":   "Merging [{i}/{n}]: {name}",
        "status_done":      "Done. Output saved: {path}",
        "status_error":     "Error during merge.",
        "dlg_pick_files":   "Select wordlist files",
        "dlg_pick_dir":     "Select output folder",
        "ft_txt":           "Text files",
        "ft_all":           "All files",
        "warn_no_files":    "Please add at least one wordlist file.",
        "warn_no_files_t":  "No files",
        "err_bad_dir":      "Please choose a valid output folder.",
        "err_bad_dir_t":    "Invalid folder",
        "err_bad_name":     "Please enter an output file name.",
        "err_bad_name_t":   "Invalid name",
        "ask_overwrite_t":  "File exists",
        "ask_overwrite":    "File already exists:\n{path}\n\nOverwrite?",
        "err_write_t":      "Write error",
        "err_write":        "Could not write output file:\n{err}",
        "done_t":           "Finished",
        "done_msg":         ("Merged {n} files.\n\n"
                             "File: {path}\n"
                             "Lines (approx): {lines}\n"
                             "Size: {size:.2f} MB\n"
                             "Author: {author} - {brand}"),
        "errors_section":   "\n\nErrors:\n{errs}",
        "errors_more":      "\n... and {n} more.",
        "default_outname":  "merged_wordlist.txt",
        "about_title":      "About Dictionary Merger",
        "about_body":       ("{app} v{ver} (build {build})\n\n"
                             "Author: {author}\n"
                             "Brand:  {brand} ({legal})\n"
                             "Role:   {role}\n"
                             "        {court}\n\n"
                             "Web:    {web}\n"
                             "GitHub: {gh}\n"
                             "FB:     {fb}\n\n"
                             "For authorized forensic use only.\n"
                             "(c) 2025 {author} / {brand}"),
        "footer":           "v{ver}  |  (c) {brand}  |  {web}",
    },
    "PL": {
        "title":            "Dictionary Merger",
        "menu_file":        "Plik",
        "menu_lang":        "Jezyk",
        "menu_help":        "Pomoc",
        "menu_about":       "O programie",
        "menu_exit":        "Zakoncz",
        "lang_en":          "English",
        "lang_pl":          "Polski",
        "section_files":    " Pliki slownikowe (przeciagnij i upusc lub dodaj recznie) ",
        "section_output":   " Plik wynikowy ",
        "hint_dnd_on":      "Przeciagnij pliki .txt na liste lub uzyj przyciskow ponizej.",
        "hint_dnd_off":     "Drag-and-drop niedostepny (zainstaluj tkinterdnd2). Uzyj przyciskow ponizej.",
        "btn_add":          "+ Dodaj pliki",
        "btn_remove":       "- Usun zaznaczone",
        "btn_clear":        "Wyczysc liste",
        "btn_up":           "W gore",
        "btn_down":         "W dol",
        "count":            "Plikow: {n}",
        "lbl_folder":       "Folder:",
        "lbl_name":         "Nazwa:",
        "btn_browse":       "Wybierz...",
        "btn_merge":        "POLACZ PLIKI",
        "status_ready":     "Gotowy.",
        "status_added":     "Dodano plikow: {n}",
        "status_merging":   "Laczenie [{i}/{n}]: {name}",
        "status_done":      "Zakonczono. Zapisano: {path}",
        "status_error":     "Blad podczas laczenia.",
        "dlg_pick_files":   "Wybierz pliki slownikowe",
        "dlg_pick_dir":     "Wybierz folder wynikowy",
        "ft_txt":           "Pliki tekstowe",
        "ft_all":           "Wszystkie pliki",
        "warn_no_files":    "Dodaj przynajmniej jeden plik slownika.",
        "warn_no_files_t":  "Brak plikow",
        "err_bad_dir":      "Wybierz poprawny folder wynikowy.",
        "err_bad_dir_t":    "Bledny folder",
        "err_bad_name":     "Podaj nazwe pliku wynikowego.",
        "err_bad_name_t":   "Bledna nazwa",
        "ask_overwrite_t":  "Plik istnieje",
        "ask_overwrite":    "Plik juz istnieje:\n{path}\n\nNadpisac?",
        "err_write_t":      "Blad zapisu",
        "err_write":        "Nie udalo sie zapisac pliku wynikowego:\n{err}",
        "done_t":           "Gotowe",
        "done_msg":         ("Polaczono {n} plikow.\n\n"
                             "Plik: {path}\n"
                             "Linii (orientacyjnie): {lines}\n"
                             "Rozmiar: {size:.2f} MB\n"
                             "Autor: {author} - {brand}"),
        "errors_section":   "\n\nBledy:\n{errs}",
        "errors_more":      "\n... oraz {n} wiecej.",
        "default_outname":  "slownik_polaczony.txt",
        "about_title":      "O programie Dictionary Merger",
        "about_body":       ("{app} v{ver} (build {build})\n\n"
                             "Autor: {author}\n"
                             "Marka: {brand} ({legal})\n"
                             "Funkcja: {role}\n"
                             "         {court}\n\n"
                             "WWW:    {web}\n"
                             "GitHub: {gh}\n"
                             "FB:     {fb}\n\n"
                             "Wylacznie do uprawnionych badan kryminalistycznych.\n"
                             "(c) 2025 {author} / {brand}"),
        "footer":           "v{ver}  |  (c) {brand}  |  {web}",
    },
}


# ============================================================================
# Application
# ============================================================================
class DictionaryMergerApp:
    def __init__(self, root):
        self.root = root
        self.lang = self._load_lang()           # default: EN
        self.files = []
        self.output_dir = tk.StringVar(value=str(Path.home()))
        self.output_name = tk.StringVar(value=self.t("default_outname"))

        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry("760x620")
        self.root.minsize(680, 520)

        self._build_menu()
        self._build_ui()

    # ---------- language ----------
    def t(self, key, **kw):
        s = TR.get(self.lang, TR["EN"]).get(key, key)
        return s.format(**kw) if kw else s

    def _load_lang(self):
        try:
            if CONFIG_FILE.exists():
                data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                return data.get("lang", "EN") if data.get("lang") in TR else "EN"
        except Exception:
            pass
        return "EN"

    def _save_lang(self):
        try:
            CONFIG_FILE.write_text(json.dumps({"lang": self.lang}), encoding="utf-8")
        except Exception:
            pass

    def _set_language(self, lang):
        if lang == self.lang or lang not in TR:
            return
        # remember default name only if user did not customize it
        prev_default = TR[self.lang]["default_outname"]
        if self.output_name.get().strip() == prev_default:
            self.output_name.set(TR[lang]["default_outname"])
        self.lang = lang
        self._save_lang()
        self._refresh_texts()

    # ---------- menu ----------
    def _build_menu(self):
        menubar = tk.Menu(self.root)

        self.menu_file = tk.Menu(menubar, tearoff=0)
        self.menu_file.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=self.menu_file)

        self.menu_lang = tk.Menu(menubar, tearoff=0)
        self.menu_lang.add_radiobutton(label="English",
                                       command=lambda: self._set_language("EN"))
        self.menu_lang.add_radiobutton(label="Polski",
                                       command=lambda: self._set_language("PL"))
        menubar.add_cascade(label="Language", menu=self.menu_lang)

        self.menu_help = tk.Menu(menubar, tearoff=0)
        self.menu_help.add_command(label="About", command=self._show_about)
        menubar.add_cascade(label="Help", menu=self.menu_help)

        self.root.config(menu=menubar)
        self.menubar = menubar

    def _refresh_menu(self):
        self.menubar.entryconfig(1, label=self.t("menu_file"))
        self.menubar.entryconfig(2, label=self.t("menu_lang"))
        self.menubar.entryconfig(3, label=self.t("menu_help"))
        self.menu_file.entryconfig(0, label=self.t("menu_exit"))
        self.menu_lang.entryconfig(0, label=self.t("lang_en"))
        self.menu_lang.entryconfig(1, label=self.t("lang_pl"))
        self.menu_help.entryconfig(0, label=self.t("menu_about"))

    # ---------- UI ----------
    def _build_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#2b3a55", height=64)
        header.pack(fill="x")
        header.pack_propagate(False)

        self.lbl_title = tk.Label(
            header, text=APP_NAME,
            font=("Segoe UI", 16, "bold"),
            fg="white", bg="#2b3a55",
        )
        self.lbl_title.pack(side="left", padx=15, pady=10)

        self.lbl_subtitle = tk.Label(
            header,
            text=f"{AUTHOR_BRAND}   |   v{APP_VERSION}",
            font=("Segoe UI", 9),
            fg="#c8d2e0", bg="#2b3a55",
        )
        self.lbl_subtitle.pack(side="right", padx=15)

        # Files section
        self.files_frame = tk.LabelFrame(self.root, font=("Segoe UI", 10, "bold"),
                                         padx=10, pady=10)
        self.files_frame.pack(fill="both", expand=True, padx=12, pady=(12, 6))

        list_container = tk.Frame(self.files_frame)
        list_container.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(
            list_container, selectmode=tk.EXTENDED,
            yscrollcommand=scrollbar.set,
            font=("Consolas", 10),
            bg="#fafbfc", activestyle="dotbox",
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)

        if DND_AVAILABLE:
            self.listbox.drop_target_register(DND_FILES)
            self.listbox.dnd_bind("<<Drop>>", self._on_drop)

        self.lbl_hint = tk.Label(self.files_frame,
                                 font=("Segoe UI", 8, "italic"),
                                 fg="#5a6478")
        self.lbl_hint.pack(anchor="w", pady=(6, 0))

        btn_row = tk.Frame(self.files_frame)
        btn_row.pack(fill="x", pady=(8, 0))

        self.btn_add    = tk.Button(btn_row, width=16, command=self._add_files)
        self.btn_remove = tk.Button(btn_row, width=18, command=self._remove_selected)
        self.btn_clear  = tk.Button(btn_row, width=14, command=self._clear_list)
        self.btn_up     = tk.Button(btn_row, width=10, command=lambda: self._move(-1))
        self.btn_down   = tk.Button(btn_row, width=10, command=lambda: self._move(1))

        self.btn_add.pack(side="left", padx=(0, 5))
        self.btn_remove.pack(side="left", padx=5)
        self.btn_clear.pack(side="left", padx=5)
        self.btn_up.pack(side="left", padx=5)
        self.btn_down.pack(side="left", padx=5)

        self.count_label = tk.Label(btn_row, font=("Segoe UI", 9, "bold"),
                                    fg="#2b3a55")
        self.count_label.pack(side="right")

        # Output section
        self.out_frame = tk.LabelFrame(self.root, font=("Segoe UI", 10, "bold"),
                                       padx=10, pady=10)
        self.out_frame.pack(fill="x", padx=12, pady=6)

        row1 = tk.Frame(self.out_frame)
        row1.pack(fill="x", pady=3)
        self.lbl_folder = tk.Label(row1, width=10, anchor="w")
        self.lbl_folder.pack(side="left")
        tk.Entry(row1, textvariable=self.output_dir).pack(side="left", fill="x",
                                                          expand=True, padx=5)
        self.btn_browse = tk.Button(row1, command=self._choose_folder)
        self.btn_browse.pack(side="right")

        row2 = tk.Frame(self.out_frame)
        row2.pack(fill="x", pady=3)
        self.lbl_name = tk.Label(row2, width=10, anchor="w")
        self.lbl_name.pack(side="left")
        tk.Entry(row2, textvariable=self.output_name).pack(side="left", fill="x",
                                                           expand=True, padx=5)

        # Action area
        action_frame = tk.Frame(self.root)
        action_frame.pack(fill="x", padx=12, pady=(6, 4))

        self.merge_btn = tk.Button(
            action_frame, font=("Segoe UI", 11, "bold"),
            bg="#2b7a4b", fg="white", height=2, command=self._merge,
        )
        self.merge_btn.pack(fill="x")

        self.progress = ttk.Progressbar(action_frame, mode="determinate")
        self.progress.pack(fill="x", pady=(8, 0))

        self.status = tk.Label(action_frame, font=("Segoe UI", 9),
                               fg="#3a4358", anchor="w")
        self.status.pack(fill="x", pady=(4, 0))

        # Footer with author info
        self.footer = tk.Label(
            self.root,
            font=("Segoe UI", 8),
            fg="#6b7385", bg="#eef0f4", anchor="center",
        )
        self.footer.pack(fill="x", side="bottom")

        # Apply texts
        self._refresh_texts()

    # ---------- (re)apply texts ----------
    def _refresh_texts(self):
        self._refresh_menu()
        self.root.title(f"{self.t('title')} v{APP_VERSION}")
        self.files_frame.config(text=self.t("section_files"))
        self.out_frame.config(text=self.t("section_output"))
        self.lbl_hint.config(text=self.t("hint_dnd_on" if DND_AVAILABLE else "hint_dnd_off"))
        self.btn_add.config(text=self.t("btn_add"))
        self.btn_remove.config(text=self.t("btn_remove"))
        self.btn_clear.config(text=self.t("btn_clear"))
        self.btn_up.config(text=self.t("btn_up"))
        self.btn_down.config(text=self.t("btn_down"))
        self.lbl_folder.config(text=self.t("lbl_folder"))
        self.lbl_name.config(text=self.t("lbl_name"))
        self.btn_browse.config(text=self.t("btn_browse"))
        self.merge_btn.config(text=self.t("btn_merge"))
        self.status.config(text=self.t("status_ready"))
        self.footer.config(text=self.t("footer", ver=APP_VERSION,
                                       brand=AUTHOR_BRAND, web=AUTHOR_WEB))
        self._update_count()

    # ---------- about ----------
    def _show_about(self):
        body = self.t("about_body",
                      app=APP_NAME, ver=APP_VERSION, build=APP_BUILD,
                      author=AUTHOR_NAME, brand=AUTHOR_BRAND, legal=AUTHOR_LEGAL,
                      role=AUTHOR_ROLE, court=AUTHOR_COURT,
                      web=AUTHOR_WEB, gh=AUTHOR_GH, fb=AUTHOR_FB)
        messagebox.showinfo(self.t("about_title"), body)

    # ---------- file list ----------
    def _add_files(self):
        paths = filedialog.askopenfilenames(
            title=self.t("dlg_pick_files"),
            filetypes=[(self.t("ft_txt"), "*.txt"), (self.t("ft_all"), "*.*")],
        )
        self._add_paths(paths)

    def _on_drop(self, event):
        self._add_paths(self._parse_dnd_paths(event.data))

    @staticmethod
    def _parse_dnd_paths(data: str):
        paths, buf, in_brace = [], "", False
        for ch in data:
            if ch == "{":
                in_brace, buf = True, ""
            elif ch == "}":
                in_brace = False
                paths.append(buf); buf = ""
            elif ch == " " and not in_brace:
                if buf:
                    paths.append(buf); buf = ""
            else:
                buf += ch
        if buf:
            paths.append(buf)
        return paths

    def _add_paths(self, paths):
        added = 0
        for p in paths:
            p = p.strip()
            if p and os.path.isfile(p) and p not in self.files:
                self.files.append(p)
                self.listbox.insert(tk.END, p)
                added += 1
        if added:
            self._update_count()
            self._set_status(self.t("status_added", n=added))

    def _remove_selected(self):
        for idx in reversed(list(self.listbox.curselection())):
            del self.files[idx]
            self.listbox.delete(idx)
        self._update_count()

    def _clear_list(self):
        self.files.clear()
        self.listbox.delete(0, tk.END)
        self._update_count()

    def _move(self, delta):
        sel = list(self.listbox.curselection())
        if not sel:
            return
        if delta < 0:
            order = sel
        else:
            order = list(reversed(sel))
        new_sel = []
        for idx in order:
            new_idx = idx + delta
            if new_idx < 0 or new_idx >= len(self.files):
                new_sel.append(idx); continue
            self.files[idx], self.files[new_idx] = self.files[new_idx], self.files[idx]
            item = self.listbox.get(idx)
            self.listbox.delete(idx)
            self.listbox.insert(new_idx, item)
            new_sel.append(new_idx)
        self.listbox.selection_clear(0, tk.END)
        for i in new_sel:
            self.listbox.selection_set(i)

    def _update_count(self):
        self.count_label.config(text=self.t("count", n=len(self.files)))

    def _choose_folder(self):
        folder = filedialog.askdirectory(title=self.t("dlg_pick_dir"),
                                         initialdir=self.output_dir.get())
        if folder:
            self.output_dir.set(folder)

    def _set_status(self, msg, color="#3a4358"):
        self.status.config(text=msg, fg=color)
        self.root.update_idletasks()

    # ---------- merge ----------
    def _merge(self):
        if not self.files:
            messagebox.showwarning(self.t("warn_no_files_t"),
                                   self.t("warn_no_files"))
            return

        out_dir = self.output_dir.get().strip()
        out_name = self.output_name.get().strip()

        if not out_dir or not os.path.isdir(out_dir):
            messagebox.showerror(self.t("err_bad_dir_t"), self.t("err_bad_dir"))
            return
        if not out_name:
            messagebox.showerror(self.t("err_bad_name_t"), self.t("err_bad_name"))
            return
        if not out_name.lower().endswith(".txt"):
            out_name += ".txt"

        out_path = os.path.join(out_dir, out_name)

        if os.path.exists(out_path):
            if not messagebox.askyesno(self.t("ask_overwrite_t"),
                                       self.t("ask_overwrite", path=out_path)):
                return

        self.merge_btn.config(state="disabled")
        self.progress["value"] = 0
        self.progress["maximum"] = len(self.files)

        total_lines = 0
        total_bytes = 0
        errors = []

        try:
            with open(out_path, "wb") as out_f:
                for idx, src in enumerate(self.files, start=1):
                    self._set_status(self.t("status_merging", i=idx,
                                            n=len(self.files),
                                            name=os.path.basename(src)))
                    try:
                        with open(src, "rb") as in_f:
                            last_byte = None
                            while True:
                                chunk = in_f.read(1024 * 1024)
                                if not chunk:
                                    break
                                out_f.write(chunk)
                                total_bytes += len(chunk)
                                total_lines += chunk.count(b"\n")
                                last_byte = chunk[-1:]
                            if last_byte and last_byte not in (b"\n", b"\r"):
                                out_f.write(b"\n")
                                total_bytes += 1
                                total_lines += 1
                    except Exception as e:
                        errors.append(f"{src}: {e}")

                    self.progress["value"] = idx
                    self.root.update_idletasks()
        except Exception as e:
            self.merge_btn.config(state="normal")
            messagebox.showerror(self.t("err_write_t"),
                                 self.t("err_write", err=str(e)))
            self._set_status(self.t("status_error"), color="#a83232")
            return

        self.merge_btn.config(state="normal")

        size_mb = total_bytes / (1024 * 1024)
        msg = self.t("done_msg",
                     n=len(self.files), path=out_path,
                     lines=f"{total_lines:,}", size=size_mb,
                     author=AUTHOR_NAME, brand=AUTHOR_BRAND)
        if errors:
            msg += self.t("errors_section", errs="\n".join(errors[:10]))
            if len(errors) > 10:
                msg += self.t("errors_more", n=len(errors) - 10)

        self._set_status(self.t("status_done", path=out_path), color="#2b7a4b")
        messagebox.showinfo(self.t("done_t"), msg)


def main():
    root = TkinterDnD.Tk() if DND_AVAILABLE else tk.Tk()
    DictionaryMergerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

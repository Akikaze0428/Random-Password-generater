import tkinter as tk
from tkinter import messagebox
import string
import random
import pyperclip

def generate_password():
    length = int(length_var.get())
    chars = ""
    if use_lower.get():
        chars += string.ascii_lowercase
    if use_upper.get():
        chars += string.ascii_uppercase
    if use_digits.get():
        chars += string.digits
    if use_symbols.get():
        chars += string.punctuation

    if not chars:
        messagebox.showwarning("⚠️", "最低1つは文字種を選んでください。")
        return

    password = ''.join(random.choices(chars, k=length))
    result_var.set(password)

def copy_to_clipboard():
    pyperclip.copy(result_var.get())
    messagebox.showinfo("✔", "パスワードをコピーしました！")

# GUIセットアップ
root = tk.Tk()
root.title("🔐 パスワード生成アプリ")
root.geometry("450x400")
root.configure(bg="#f4f4f4")

font_title = ("Helvetica", 16, "bold")
font_label = ("Helvetica", 12)
font_result = ("Courier", 14, "bold")

# タイトル
tk.Label(root, text="パスワードジェネレーター", font=font_title, bg="#f4f4f4", fg="#333").pack(pady=15)

# パスワード長
tk.Label(root, text="パスワードの長さ", font=font_label, bg="#f4f4f4").pack()
length_var = tk.IntVar(value=12)
tk.Scale(root, from_=4, to=32, orient='horizontal', variable=length_var, bg="#f4f4f4").pack()

# チェックボックス
use_lower = tk.BooleanVar(value=True)
use_upper = tk.BooleanVar(value=True)
use_digits = tk.BooleanVar(value=True)
use_symbols = tk.BooleanVar(value=False)

frame_checks = tk.Frame(root, bg="#f4f4f4")
frame_checks.pack(pady=10)
tk.Checkbutton(frame_checks, text="小文字 (a-z)", variable=use_lower, bg="#f4f4f4").grid(row=0, column=0, padx=10)
tk.Checkbutton(frame_checks, text="大文字 (A-Z)", variable=use_upper, bg="#f4f4f4").grid(row=0, column=1, padx=10)
tk.Checkbutton(frame_checks, text="数字 (0-9)", variable=use_digits, bg="#f4f4f4").grid(row=1, column=0, padx=10, pady=5)
tk.Checkbutton(frame_checks, text="記号 (!@#)", variable=use_symbols, bg="#f4f4f4").grid(row=1, column=1, padx=10, pady=5)

# 生成ボタン
tk.Button(root, text="🔁 パスワード生成", command=generate_password, bg="#4CAF50", fg="white", font=font_label, width=20).pack(pady=10)

# 結果表示
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, font=font_result, justify="center", width=30, relief="solid").pack(pady=10)

# コピー
tk.Button(root, text="📋 コピーする", command=copy_to_clipboard, bg="#2196F3", fg="white", font=font_label, width=20).pack(pady=5)

root.mainloop()


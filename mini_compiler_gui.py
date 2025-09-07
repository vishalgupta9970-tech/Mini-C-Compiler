import tkinter as tk
from tkinter import ttk
from lexer import lexer
from parser import parse_input
from semantic import semantic_analysis
from icg import generate_intermediate_code

def run_compiler():
    input_code = text_area.get("1.0", tk.END).strip()

    tokens = list(lexer(input_code))
    lexer_output.config(state=tk.NORMAL)
    lexer_output.delete(1.0, tk.END)
    lexer_output.insert(tk.END, f"💠 Tokens:\n{tokens}")
    lexer_output.config(state=tk.DISABLED)

    parsed_tree = parse_input(tokens)
    parser_output.config(state=tk.NORMAL)
    parser_output.delete(1.0, tk.END)
    parser_output.insert(tk.END, f"🌲 Parsed Tree:\n{parsed_tree}")
    parser_output.config(state=tk.DISABLED)

    semantic_analysis(parsed_tree)
    semantic_output.config(state=tk.NORMAL)
    semantic_output.delete(1.0, tk.END)
    semantic_output.insert(tk.END, "✅ Semantic analysis passed successfully.")
    semantic_output.config(state=tk.DISABLED)

    intermediate_code = generate_intermediate_code(parsed_tree)
    icg_output.config(state=tk.NORMAL)
    icg_output.delete(1.0, tk.END)
    icg_output.insert(tk.END, f"⚙️ Intermediate Code:\n{intermediate_code}")
    icg_output.config(state=tk.DISABLED)

# Setup
root = tk.Tk()
root.title("🌌 Neo Compiler Studio")
root.geometry("900x750")
root.configure(bg="#121212")

style = ttk.Style()
style.theme_use('default')
style.configure("TLabel", foreground="#00FFC6", background="#121212", font=('JetBrains Mono', 13, 'bold'))
style.configure("TButton", foreground="#121212", background="#00FFC6", font=('JetBrains Mono', 12, 'bold'), padding=8)
style.map("TButton", background=[('active', '#1de9b6')])

def create_output_frame(parent, label_text):
    outer_frame = tk.Frame(parent, bg="#1e1e1e", bd=2, relief=tk.RIDGE)
    label = tk.Label(outer_frame, text=label_text, bg="#1e1e1e", fg="#00FFC6", font=('JetBrains Mono', 12, 'bold'))
    label.pack(anchor='w', padx=5, pady=(5, 0))

    text_widget = tk.Text(outer_frame, height=6, bg="#191919", fg="#ffffff", insertbackground='white',
                          font=('JetBrains Mono', 11), wrap=tk.WORD, bd=0)
    scrollbar = ttk.Scrollbar(outer_frame, command=text_widget.yview)
    text_widget.config(yscrollcommand=scrollbar.set, state=tk.DISABLED)
    text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0), pady=5)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=5)
    outer_frame.pack(fill=tk.BOTH, padx=12, pady=10, expand=True)
    return text_widget

# Input Area
input_frame = tk.Frame(root, bg="#1e1e1e", bd=2, relief=tk.RIDGE)
tk.Label(input_frame, text="💻 Enter your code:", bg="#1e1e1e", fg="#00FFC6",
         font=('JetBrains Mono', 12, 'bold')).pack(anchor='w', padx=5, pady=(5, 0))
text_area = tk.Text(input_frame, height=8, bg="#191919", fg="white", insertbackground='white',
                    font=('JetBrains Mono', 11), wrap=tk.WORD, bd=0)
text_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
input_frame.pack(fill=tk.BOTH, padx=12, pady=10, expand=True)

# Run Button
button_style = ttk.Style()
button_style.configure("Run.TButton", background="#00FFC6", foreground="#121212")
ttk.Button(root, text="🚀 Run Compiler", command=run_compiler, style="Run.TButton").pack(pady=10)

# Output Frames
lexer_output = create_output_frame(root, "📄 Lexer Output")
parser_output = create_output_frame(root, "🌳 Parser Output")
semantic_output = create_output_frame(root, "🔍 Semantic Analysis")
icg_output = create_output_frame(root, "🧠 Intermediate Code")

root.mainloop()

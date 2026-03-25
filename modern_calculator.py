import tkinter as tk
from tkinter import messagebox

class ModernCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator with History")
        self.root.geometry("650x550")
        self.root.resizable(False, False)
        # Main background color (Dark Mode)
        self.root.configure(bg="#202124")
        
        self.expression = ""
        
        # --- Main Layout ---
        # Calculator Container (Left)
        calc_container = tk.Frame(self.root, bg="#202124", width=350)
        calc_container.pack(side="left", fill="both", expand=True)

        # History Container (Right)
        history_container = tk.Frame(self.root, bg="#282A2D", width=300)
        history_container.pack(side="right", fill="both", expand=True)
        # Prevent auto resize
        calc_container.pack_propagate(False)
        history_container.pack_propagate(False)

        # --- History UI ---
        history_label = tk.Label(history_container, text="History", bg="#282A2D", fg="#8AB4F8", font=("Segoe UI", 16, "bold"))
        history_label.pack(pady=(20, 10))

        # Listbox for history
        self.history_list = tk.Listbox(history_container, bg="#282A2D", fg="#E8EAED", 
                                       font=("Segoe UI", 14), bd=0, highlightthickness=0, selectbackground="#5F6368")
        self.history_list.pack(fill="both", expand=True, padx=20, pady=10)

        # Clear History Button
        clear_hist_btn = tk.Button(history_container, text="Clear History", bg="#5F6368", fg="#E8EAED",
                                   font=("Segoe UI", 12), bd=0, activebackground="#757B80", activeforeground="#E8EAED",
                                   command=self.clear_history, cursor="hand2")
        clear_hist_btn.pack(pady=15, padx=20, fill="x")

        # --- Calculator UI ---
        # Display Area
        display_frame = tk.Frame(calc_container, bg="#202124", bd=0)
        display_frame.pack(expand=True, fill="both", padx=10, pady=20)
        
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        # Display Label
        display_label = tk.Label(display_frame, textvariable=self.display_var, anchor="e", 
                                 bg="#202124", fg="#E8EAED", font=("Segoe UI", 48, "bold"), padx=10, pady=10)
        display_label.pack(expand=True, fill="both")
        
        # Button Area
        button_frame = tk.Frame(calc_container, bg="#202124")
        button_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Color Palette
        num_bg = "#3C4043"
        num_fg = "#E8EAED"
        num_hover = "#4A4D50"
        
        op_bg = "#8AB4F8"
        op_fg = "#202124"
        op_hover = "#AECBFA"
        
        clr_bg = "#F28B82"
        clr_fg = "#202124"
        clr_hover = "#F6AEA9"
        
        special_bg = "#5F6368"
        special_fg = "#E8EAED"
        special_hover = "#757B80"
        
        # Button configurations
        buttons = [
            ("C", clr_bg, clr_fg, clr_hover), ("±", special_bg, special_fg, special_hover), ("%", special_bg, special_fg, special_hover), ("/", special_bg, special_fg, special_hover),
            ("7", num_bg, num_fg, num_hover), ("8", num_bg, num_fg, num_hover), ("9", num_bg, num_fg, num_hover), ("*", special_bg, special_fg, special_hover),
            ("4", num_bg, num_fg, num_hover), ("5", num_bg, num_fg, num_hover), ("6", num_bg, num_fg, num_hover), ("-", special_bg, special_fg, special_hover),
            ("1", num_bg, num_fg, num_hover), ("2", num_bg, num_fg, num_hover), ("3", num_bg, num_fg, num_hover), ("+", special_bg, special_fg, special_hover),
            ("0", num_bg, num_fg, num_hover), (".", num_bg, num_fg, num_hover), ("=", op_bg, op_fg, op_hover)
        ]
        
        row_val = 0
        col_val = 0
        
        for btn in buttons:
            text, bg_color, fg_color, active_color = btn
            
            action = lambda x=text: self.on_button_click(x)
            
            b = tk.Button(button_frame, text=text, font=("Segoe UI", 18), bg=bg_color, fg=fg_color,
                          activebackground=active_color, activeforeground=fg_color,
                          bd=0, relief="flat", command=action, cursor="hand2")
            
            # Hover effects
            b.bind("<Enter>", lambda e, button=b, color=active_color: button.config(bg=color))
            b.bind("<Leave>", lambda e, button=b, color=bg_color: button.config(bg=color))
            
            if text == "0":
                b.grid(row=row_val, column=0, columnspan=2, sticky="nsew", padx=4, pady=4)
                col_val += 1
            else:
                b.grid(row=row_val, column=col_val, sticky="nsew", padx=4, pady=4)
            
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1
                
        # Make grid responsive
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)

    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.display_var.set("0")
        elif char == "=":
            try:
                if not self.expression:
                    return
                # Handle trailing operators
                if self.expression[-1] in ('+', '-', '*', '/'):
                    self.expression = self.expression[:-1]
                    
                original_exp = self.expression
                exp = self.expression.replace('%', '/100')
                result_val = eval(exp)
                
                if isinstance(result_val, float) and result_val.is_integer():
                    result_val = int(result_val)
                    
                result_str = str(result_val)
                if len(result_str) > 12:
                    if 'e' in result_str or "." not in result_str:
                        result_str = result_str[:12]
                    else:
                        result_str = str(round(result_val, 8))
                        
                self.display_var.set(result_str)
                
                # Add to history listbox
                history_entry = f"{original_exp} = {result_str}"
                self.history_list.insert(tk.END, history_entry)
                self.history_list.yview(tk.END)
                
                self.expression = result_str
            except Exception:
                self.display_var.set("Error")
                self.expression = ""
        elif char == "±":
            if self.expression and self.expression != "0":
                if self.expression.startswith("-"):
                    self.expression = self.expression[1:]
                else:
                    self.expression = "-" + self.expression
                self.display_var.set(self.expression)
        else:
            if self.expression == "0" and char not in (".", "+", "-", "*", "/"):
                self.expression = str(char)
            else:
                self.expression += str(char)
            
            display_text = self.expression
            if len(display_text) > 15:
                display_text = display_text[-15:]
            self.display_var.set(display_text)
            
    def clear_history(self):
        self.history_list.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernCalculator(root)
    root.mainloop()

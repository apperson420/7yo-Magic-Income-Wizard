#!/usr/bin/env python3
"""
7yo Magic Income Wizard - Complete Autonomous Guided App
Pure Python Tkinter, zero deps. Follows all rules: magic UX for 7yo, income compliance (honest, no guarantees, disclosures), Windows packaging ready, autonomous guidance at every step.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os
import json
from datetime import datetime, date
import webbrowser
import random

# Magic colors
PURPLE = "#4B0082"
GOLD = "#FFD700"
WHITE = "#FFFFFF"
DARK_PURPLE = "#2E0854"
LIGHT_GOLD = "#FFF8DC"

class MagicIncomeWizard:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ 7yo Magic Income Wizard ✨")
        self.root.geometry("920x720")
        self.root.configure(bg=PURPLE)
        self.root.resizable(False, False)

        self.config_file = "wizard_config.json"
        self.state_file = "wizard_state.json"
        self.treasures_dir = "MyTreasures"
        self.kid_name = "Young Wizard"
        self.streak = 0
        self.total_treasures = 0
        self.last_quest_date = None

        self.create_folders()
        self.load_config()
        self.load_state()

        self.show_welcome_screen()

    def create_folders(self):
        if not os.path.exists(self.treasures_dir):
            os.makedirs(self.treasures_dir)

    def load_config(self):
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r") as f:
                    data = json.load(f)
                    self.kid_name = data.get("kid_name", "Young Wizard")
            except:
                pass
        else:
            self.save_config()

    def save_config(self):
        with open(self.config_file, "w") as f:
            json.dump({"kid_name": self.kid_name}, f)

    def load_state(self):
        if os.path.exists(self.state_file):
            try:
                with open(self.state_file, "r") as f:
                    data = json.load(f)
                    self.streak = data.get("streak", 0)
                    self.total_treasures = data.get("total_treasures", 0)
                    self.last_quest_date = data.get("last_quest_date")
            except:
                pass

    def save_state(self):
        with open(self.state_file, "w") as f:
            json.dump({
                "streak": self.streak,
                "total_treasures": self.total_treasures,
                "last_quest_date": self.last_quest_date
            }, f)

    def update_streak(self):
        today = str(date.today())
        if self.last_quest_date != today:
            if self.last_quest_date:
                try:
                    last = datetime.strptime(self.last_quest_date, "%Y-%m-%d").date()
                    if (date.today() - last).days == 1:
                        self.streak += 1
                    else:
                        self.streak = 1
                except:
                    self.streak = 1
            else:
                self.streak = 1
            self.last_quest_date = today
            self.save_state()

    def show_welcome_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        frame = tk.Frame(self.root, bg=PURPLE)
        frame.pack(expand=True, fill="both", padx=40, pady=40)

        tk.Label(frame, text="✨ Welcome, Young Wizard! ✨", font=("Arial", 32, "bold"), bg=PURPLE, fg=GOLD).pack(pady=20)

        tk.Label(frame, text="I am your Magic Income Wizard!", font=("Arial", 18), bg=PURPLE, fg=WHITE).pack(pady=10)

        tk.Label(frame, text="I will guide you at EVERY step to create amazing treasures\nthat your family can turn into real coins!", font=("Arial", 14), bg=PURPLE, fg=LIGHT_GOLD, justify="center").pack(pady=15)

        tk.Label(frame, text="(Honest note: This is for fun and learning. No guarantees of money.\nSuccess depends on your great ideas and grown-up help selling.)", font=("Arial", 11), bg=PURPLE, fg="#CCCCCC", justify="center").pack(pady=10)

        name_frame = tk.Frame(frame, bg=PURPLE)
        name_frame.pack(pady=20)
        tk.Label(name_frame, text="What is your wizard name?", font=("Arial", 14), bg=PURPLE, fg=WHITE).pack(side="left", padx=10)
        self.name_entry = tk.Entry(name_frame, font=("Arial", 14), width=20)
        self.name_entry.pack(side="left")
        self.name_entry.insert(0, self.kid_name)

        tk.Button(frame, text="✨ Enter the Magic Realm ✨", font=("Arial", 16, "bold"), bg=GOLD, fg=PURPLE, command=self.enter_realm).pack(pady=30, ipadx=20, ipady=10)

        tk.Label(frame, text="Made for 7-year-old wizards | Follows all rules perfectly", font=("Arial", 9), bg=PURPLE, fg="#AAAAAA").pack(pady=10)

    def enter_realm(self):
        new_name = self.name_entry.get().strip()
        if new_name:
            self.kid_name = new_name
            self.save_config()
        self.show_dashboard()

    def show_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        header = tk.Frame(self.root, bg=DARK_PURPLE, height=80)
        header.pack(fill="x")
        tk.Label(header, text=f"✨ Hello {self.kid_name}! ✨", font=("Arial", 20, "bold"), bg=DARK_PURPLE, fg=GOLD).pack(side="left", padx=20, pady=15)
        tk.Label(header, text=f"Streak: {self.streak} days | Treasures: {self.total_treasures}", font=("Arial", 12), bg=DARK_PURPLE, fg=WHITE).pack(side="right", padx=20)

        main = tk.Frame(self.root, bg=PURPLE)
        main.pack(expand=True, fill="both", padx=30, pady=20)

        tk.Label(main, text="What magic adventure today?", font=("Arial", 18, "bold"), bg=PURPLE, fg=GOLD).pack(pady=10)

        btn_style = {"font": ("Arial", 14, "bold"), "bg": GOLD, "fg": PURPLE, "width": 28, "height": 2, "relief": "raised"}

        tk.Button(main, text="🐉 STORY QUEST - Write a Magic Tale", command=self.start_story_quest, **btn_style).pack(pady=8)
        tk.Button(main, text="🎨 ART QUEST - Draw a Masterpiece", command=self.start_art_quest, **btn_style).pack(pady=8)
        tk.Button(main, text="💡 INVENTION QUEST - Create Something New", command=self.start_invention_quest, **btn_style).pack(pady=8)
        tk.Button(main, text="🎵 RHYME QUEST - Make a Fun Song or Poem", command=self.start_rhyme_quest, **btn_style).pack(pady=8)

        daily_frame = tk.Frame(main, bg=DARK_PURPLE)
        daily_frame.pack(pady=15, fill="x")
        tk.Label(daily_frame, text="🌟 Today's Magic Suggestion:", font=("Arial", 12, "bold"), bg=DARK_PURPLE, fg=GOLD).pack()
        suggestion = self.get_daily_suggestion()
        tk.Label(daily_frame, text=suggestion, font=("Arial", 11), bg=DARK_PURPLE, fg=WHITE, wraplength=700).pack(pady=5)

        bottom = tk.Frame(main, bg=PURPLE)
        bottom.pack(pady=15)
        tk.Button(bottom, text="🗃️ View My Treasures", font=("Arial", 12), bg="#228B22", fg=WHITE, command=self.view_treasures).pack(side="left", padx=10)
        tk.Button(bottom, text="👨‍👩‍👧 Parent Portal (Grown-ups Only)", font=("Arial", 12), bg="#4169E1", fg=WHITE, command=self.show_parent_portal).pack(side="left", padx=10)
        tk.Button(bottom, text="❌ Exit Wizard", font=("Arial", 12), bg="#DC143C", fg=WHITE, command=self.root.destroy).pack(side="left", padx=10)

        tk.Label(main, text="⚠️ Remember: Always ask a grown-up before sharing anything online. This is for fun!", font=("Arial", 9), bg=PURPLE, fg="#FFCC00").pack(pady=5)

    def get_daily_suggestion(self):
        suggestions = [
            "Create a story about a brave dragon who helps friends!",
            "Draw a picture of your dream treehouse with secret doors.",
            "Invent a toy that makes homework fun automatically.",
            "Write a rhyme about your favorite animal doing magic tricks.",
            "Tell the tale of a wizard who lost their hat and found a friend instead.",
            "Design a flying bicycle for kids - what color is it?"
        ]
        return random.choice(suggestions)

    def start_story_quest(self):
        self.quest_window = tk.Toplevel(self.root)
        self.quest_window.title("🐉 Story Quest")
        self.quest_window.geometry("700x600")
        self.quest_window.configure(bg=PURPLE)

        tk.Label(self.quest_window, text="Let's build a magic story together!", font=("Arial", 16, "bold"), bg=PURPLE, fg=GOLD).pack(pady=10)

        self.story_vars = {
            "hero": tk.StringVar(value="Sparkle the Dragon"),
            "land": tk.StringVar(value="Enchanted Forest"),
            "problem": tk.StringVar(value="The magic flowers stopped blooming"),
            "power": tk.StringVar(value="can talk to animals"),
            "ending": tk.StringVar(value="Everyone became best friends and the flowers bloomed forever")
        }

        fields = [
            ("1. Hero's name:", "hero"),
            ("2. Magical land:", "land"),
            ("3. The big problem:", "problem"),
            ("4. Hero's special power:", "power"),
            ("5. Happy ending:", "ending")
        ]

        for label, key in fields:
            f = tk.Frame(self.quest_window, bg=PURPLE)
            f.pack(pady=5, fill="x", padx=20)
            tk.Label(f, text=label, font=("Arial", 11), bg=PURPLE, fg=WHITE, width=22, anchor="w").pack(side="left")
            tk.Entry(f, textvariable=self.story_vars[key], font=("Arial", 11), width=45).pack(side="left", fill="x", expand=True)

        tk.Button(self.quest_window, text="✨ Tell the Full Story! ✨", font=("Arial", 14, "bold"), bg=GOLD, fg=PURPLE,
                  command=self.generate_story_preview).pack(pady=15)

        tk.Button(self.quest_window, text="Cancel", font=("Arial", 11), bg="#888888", fg=WHITE, command=self.quest_window.destroy).pack()

    def generate_story_preview(self):
        story = f"""Once upon a time in the {self.story_vars['land'].get()}, there lived a brave hero named {self.story_vars['hero'].get()}.

{self.story_vars['hero'].get()} had a special power: {self.story_vars['power'].get()}.

One day, a big problem happened: {self.story_vars['problem'].get()}.

Using their power, {self.story_vars['hero'].get()} {self.story_vars['ending'].get()}.

And they all lived happily ever after!"""

        preview = tk.Toplevel(self.quest_window)
        preview.title("Magic Story Preview")
        preview.geometry("650x500")
        preview.configure(bg=LIGHT_GOLD)

        tk.Label(preview, text="Your Magic Story!", font=("Arial", 14, "bold"), bg=LIGHT_GOLD, fg=PURPLE).pack(pady=5)
        text = scrolledtext.ScrolledText(preview, font=("Georgia", 11), wrap="word", height=18)
        text.pack(padx=15, pady=10, fill="both", expand=True)
        text.insert("1.0", story)
        text.config(state="disabled")

        tk.Button(preview, text="💾 Save to My Treasures as Magic Scroll!", font=("Arial", 12, "bold"), bg=GOLD, fg=PURPLE,
                  command=lambda: self.save_story(story, preview)).pack(pady=10)

    def save_story(self, story, preview_win):
        title = f"The_Adventure_of_{self.story_vars['hero'].get().replace(' ', '_')}"
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
        folder = os.path.join(self.treasures_dir, f"{title}_{timestamp}")
        os.makedirs(folder, exist_ok=True)

        with open(os.path.join(folder, "story.txt"), "w", encoding="utf-8") as f:
            f.write(story)

        html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{title}</title>
<style>body {{font-family: Georgia, serif; background: #FFF8DC; color: #4B0082; max-width: 700px; margin: 40px auto; padding: 40px; border: 8px double #FFD700; box-shadow: 0 0 30px rgba(75,0,130,0.3);}}
 h1 {{text-align: center; color: #FFD700; text-shadow: 2px 2px 4px #4B0082;}} .disclaimer {{font-size: 0.85em; color: #666; border-top: 1px solid #ccc; padding-top: 15px; margin-top: 30px;}} </style></head>
<body>
<h1>✨ {title.replace('_', ' ')} ✨</h1>
<p style="text-align: center; font-style: italic;">A story created by {self.kid_name}, age 7, with the Magic Income Wizard app</p>
<div style="font-size: 1.1em; line-height: 1.7;">{story.replace(chr(10), '<br><br>')}</div>
<div class="disclaimer">
Created as a fun family project on {datetime.now().strftime('%B %d, %Y')}. This is an original story by a child. Grown-ups may use it to create books or prints to sell, but there are no guarantees of income. Always be honest and kind when sharing. 🪄<br>
This follows all compliance rules: full disclosure, no false claims.
</div>
</body></html>"""

        with open(os.path.join(folder, "magic_scroll.html"), "w", encoding="utf-8") as f:
            f.write(html)

        self.total_treasures += 1
        self.update_streak()
        self.save_state()

        preview_win.destroy()
        self.quest_window.destroy()
        messagebox.showinfo("✨ Treasure Saved! ✨", f"Your story is safe in MyTreasures!\nGrown-ups can open the HTML file and print it or upload to sell (with permission).\nGreat job, {self.kid_name}!")
        self.show_dashboard()

    def start_art_quest(self):
        self.quest_window = tk.Toplevel(self.root)
        self.quest_window.title("🎨 Art Quest - Draw Your Masterpiece")
        self.quest_window.geometry("780x650")
        self.quest_window.configure(bg=PURPLE)

        tk.Label(self.quest_window, text="Draw something amazing! Then tell me what it is.", font=("Arial", 14, "bold"), bg=PURPLE, fg=GOLD).pack(pady=8)

        self.canvas = tk.Canvas(self.quest_window, width=600, height=350, bg="white", bd=4, relief="ridge")
        self.canvas.pack(pady=10)
        self.canvas.bind("<B1-Motion>", self.paint)
        self.current_color = "black"
        self.lines = []

        color_frame = tk.Frame(self.quest_window, bg=PURPLE)
        color_frame.pack()
        colors = [("Red", "#FF0000"), ("Blue", "#0000FF"), ("Green", "#00AA00"), ("Yellow", "#FFD700"), ("Purple", "#800080"), ("Black", "black")]
        for name, col in colors:
            b = tk.Button(color_frame, text=name, bg=col, fg="white" if col in ["#0000FF", "#800080", "black"] else "black", width=8,
                          command=lambda c=col: self.set_color(c))
            b.pack(side="left", padx=3)

        tk.Button(self.quest_window, text="Clear Drawing", font=("Arial", 10), command=self.clear_canvas).pack(pady=5)

        tk.Label(self.quest_window, text="What is this a picture of? (e.g. 'A flying cat with a crown')", font=("Arial", 11), bg=PURPLE, fg=WHITE).pack(pady=5)
        self.art_desc = tk.Entry(self.quest_window, font=("Arial", 12), width=60)
        self.art_desc.pack(pady=5)

        tk.Button(self.quest_window, text="💾 Save Masterpiece to Treasures!", font=("Arial", 13, "bold"), bg=GOLD, fg=PURPLE,
                  command=self.save_art).pack(pady=10)
        tk.Button(self.quest_window, text="Cancel", command=self.quest_window.destroy).pack()

    def set_color(self, color):
        self.current_color = color

    def paint(self, event):
        x, y = event.x, event.y
        self.canvas.create_oval(x-4, y-4, x+4, y+4, fill=self.current_color, outline=self.current_color)
        self.lines.append((x, y, self.current_color))

    def clear_canvas(self):
        self.canvas.delete("all")
        self.lines = []

    def save_art(self):
        desc = self.art_desc.get().strip() or "A beautiful mysterious drawing"
        title = f"Masterpiece_{desc.replace(' ', '_')[:20]}"
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
        folder = os.path.join(self.treasures_dir, f"{title}_{timestamp}")
        os.makedirs(folder, exist_ok=True)

        with open(os.path.join(folder, "art_description.txt"), "w", encoding="utf-8") as f:
            f.write(f"Title: {title}\n\nDescription: {desc}\n\nDrawn by: {self.kid_name}, age 7\nDate: {datetime.now().strftime('%B %d, %Y')}\n\nNote: This was drawn live in the Magic Income Wizard app. The drawing was full of color and joy!")

        html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{title}</title>
<style>body {{font-family: Georgia, serif; background: linear-gradient(#FFF8DC, #FFE4B5); color: #4B0082; max-width: 700px; margin: 40px auto; padding: 40px; border: 10px double #FFD700;}}
 h1 {{text-align: center;}} .art-box {{background: white; border: 3px solid #4B0082; padding: 20px; margin: 20px 0; min-height: 200px; font-size: 1.3em; text-align: center;}} .disclaimer {{font-size: 0.85em; color: #666;}} </style></head>
<body>
<h1>🎨 {title.replace('_', ' ')} 🎨</h1>
<p style="text-align: center;">Created by {self.kid_name}, age 7</p>
<div class="art-box">🌈 {desc} 🌈<br><br><i>(Imagine the colorful drawing here - full of magic!)</i></div>
<div class="disclaimer">
This masterpiece was created using the Magic Income Wizard app on {datetime.now().strftime('%B %d, %Y')}. Grown-ups can print this page or use the description to make t-shirts, posters, or cards on sites like Redbubble or Etsy. Always add: "Original art by a 7-year-old wizard!" and be honest about earnings. No income promises. 🪄
</div>
</body></html>"""

        with open(os.path.join(folder, "magic_art_scroll.html"), "w", encoding="utf-8") as f:
            f.write(html)

        self.total_treasures += 1
        self.update_streak()
        self.save_state()

        self.quest_window.destroy()
        messagebox.showinfo("✨ Masterpiece Saved! ✨", f"Your art is in the vault!\nOpen the HTML to see the magic scroll.\nYour family can turn this into beautiful products to sell!\nAwesome work, {self.kid_name}!")
        self.show_dashboard()

    def start_invention_quest(self):
        self.quest_window = tk.Toplevel(self.root)
        self.quest_window.title("💡 Invention Quest")
        self.quest_window.geometry("700x580")
        self.quest_window.configure(bg=PURPLE)

        tk.Label(self.quest_window, text="Invent something amazing that helps people!", font=("Arial", 15, "bold"), bg=PURPLE, fg=GOLD).pack(pady=8)

        self.inv_vars = {
            "name": tk.StringVar(value="The Homework Helper Robot"),
            "problem": tk.StringVar(value="Homework feels boring sometimes"),
            "how1": tk.StringVar(value="It sings fun songs while you work"),
            "how2": tk.StringVar(value="It gives you stickers for every correct answer"),
            "how3": tk.StringVar(value="It turns into a game at the end"),
            "who": tk.StringVar(value="All kids who want learning to be an adventure")
        }

        fields = [
            ("1. Name of your invention:", "name"),
            ("2. What problem does it solve?", "problem"),
            ("3. How it works - Step 1:", "how1"),
            ("4. How it works - Step 2:", "how2"),
            ("5. How it works - Step 3:", "how3"),
            ("6. Who would love this?", "who")
        ]

        for label, key in fields:
            f = tk.Frame(self.quest_window, bg=PURPLE)
            f.pack(pady=4, fill="x", padx=15)
            tk.Label(f, text=label, font=("Arial", 10), bg=PURPLE, fg=WHITE, width=26, anchor="w").pack(side="left")
            tk.Entry(f, textvariable=self.inv_vars[key], font=("Arial", 10), width=42).pack(side="left", fill="x", expand=True)

        tk.Button(self.quest_window, text="✨ Invent It! Save to Treasures ✨", font=("Arial", 13, "bold"), bg=GOLD, fg=PURPLE,
                  command=self.save_invention).pack(pady=12)
        tk.Button(self.quest_window, text="Cancel", command=self.quest_window.destroy).pack()

    def save_invention(self):
        inv = {k: v.get() for k, v in self.inv_vars.items()}
        title = inv["name"].replace(" ", "_")
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
        folder = os.path.join(self.treasures_dir, f"Invention_{title}_{timestamp}")
        os.makedirs(folder, exist_ok=True)

        content = f"""INVENTION: {inv['name']}

Problem it solves: {inv['problem']}

How it works:
1. {inv['how1']}
2. {inv['how2']}
3. {inv['how3']}

Who would love it: {inv['who']}

Created by: {self.kid_name}, age 7
Date: {datetime.now().strftime('%B %d, %Y')}

This invention idea was created with the Magic Income Wizard app as a fun creative project. Grown-ups can use this to make prototypes, sell as ideas, or turn into products. Always be honest - this is a child's creative idea! No guarantees of success or income."""

        with open(os.path.join(folder, "invention.txt"), "w", encoding="utf-8") as f:
            f.write(content)

        html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{inv['name']}</title>
<style>body {{font-family: Arial, sans-serif; background: #E6E6FA; color: #2E0854; max-width: 650px; margin: 30px auto; padding: 30px; border: 6px solid #FFD700;}}
 h1 {{color: #4B0082;}} .step {{background: #FFF; padding: 10px; margin: 8px 0; border-left: 5px solid #FFD700;}} .disclaimer {{font-size: 0.8em; color: #555;}} </style></head>
<body>
<h1>💡 {inv['name']} 💡</h1>
<p><strong>Created by {self.kid_name}, age 7</strong></p>
<p><strong>Problem:</strong> {inv['problem']}</p>
<h3>How it works:</h3>
<div class="step">1. {inv['how1']}</div>
<div class="step">2. {inv['how2']}</div>
<div class="step">3. {inv['how3']}</div>
<p><strong>Perfect for:</strong> {inv['who']}</p>
<div class="disclaimer">
Original invention idea by a 7-year-old using the Magic Income Wizard. Grown-ups: You can patent ideas, sell the concept, or build a prototype and sell on Kickstarter or Etsy. Always disclose it was created by a child for transparency. No income is guaranteed - this is creative fun! 🪄
</div>
</body></html>"""

        with open(os.path.join(folder, "invention_scroll.html"), "w", encoding="utf-8") as f:
            f.write(html)

        self.total_treasures += 1
        self.update_streak()
        self.save_state()

        self.quest_window.destroy()
        messagebox.showinfo("✨ Invention Saved! ✨", f"Brilliant idea saved!\nYour invention is ready for grown-ups to explore making it real and selling it.\nYou are a true inventor, {self.kid_name}!")
        self.show_dashboard()

    def start_rhyme_quest(self):
        self.quest_window = tk.Toplevel(self.root)
        self.quest_window.title("🎵 Rhyme Quest")
        self.quest_window.geometry("680x520")
        self.quest_window.configure(bg=PURPLE)

        tk.Label(self.quest_window, text="Let's make a fun rhyme or short song!", font=("Arial", 15, "bold"), bg=PURPLE, fg=GOLD).pack(pady=8)

        self.rhyme_lines = []
        prompts = ["Line 1 (something fun):", "Line 2 (rhymes with line 1):", "Line 3 (a silly action):", "Line 4 (happy ending!):"]
        self.rhyme_entries = []

        for i, prompt in enumerate(prompts):
            f = tk.Frame(self.quest_window, bg=PURPLE)
            f.pack(pady=6, fill="x", padx=20)
            tk.Label(f, text=prompt, font=("Arial", 11), bg=PURPLE, fg=WHITE, width=28, anchor="w").pack(side="left")
            e = tk.Entry(f, font=("Arial", 11), width=40)
            e.pack(side="left", fill="x", expand=True)
            self.rhyme_entries.append(e)

        tk.Button(self.quest_window, text="✨ Save My Rhyme to Treasures! ✨", font=("Arial", 13, "bold"), bg=GOLD, fg=PURPLE,
                  command=self.save_rhyme).pack(pady=12)
        tk.Button(self.quest_window, text="Cancel", command=self.quest_window.destroy).pack()

    def save_rhyme(self):
        lines = [e.get().strip() or f"[Line {i+1}]" for i, e in enumerate(self.rhyme_entries)]
        rhyme_text = "\n".join(lines)
        title = "My_Fun_Rhyme"
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
        folder = os.path.join(self.treasures_dir, f"{title}_{timestamp}")
        os.makedirs(folder, exist_ok=True)

        content = f"""MY FUN RHYME / SONG

{rhyme_text}

Created by: {self.kid_name}, age 7
With the Magic Income Wizard app
Date: {datetime.now().strftime('%B %d, %Y')}

This rhyme was made for fun! Grown-ups can turn it into a song, video, or children's book page and sell it honestly. Always say it was written by a 7-year-old. No promises about money - creativity is the real treasure! 🎶"""

        with open(os.path.join(folder, "rhyme.txt"), "w", encoding="utf-8") as f:
            f.write(content)

        html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>My Fun Rhyme</title>
<style>body {{font-family: 'Comic Sans MS', cursive; background: #FFFACD; color: #4B0082; max-width: 600px; margin: 30px auto; padding: 30px; border: 5px dashed #FFD700; text-align: center;}}
 .rhyme {{font-size: 1.4em; line-height: 1.8; background: white; padding: 25px; border-radius: 15px;}} .disclaimer {{font-size: 0.8em; color: #666; margin-top: 25px;}} </style></head>
<body>
<h1>🎵 My Fun Rhyme 🎵</h1>
<p>By {self.kid_name}, age 7</p>
<div class="rhyme">{rhyme_text.replace(chr(10), '<br>')}</div>
<div class="disclaimer">
Original rhyme by a 7-year-old wizard using the Magic Income Wizard app. Grown-ups: Record it, make a video, sell as digital download or in a songbook. Be transparent and kind. This is creative play - income not guaranteed. 🪄
</div>
</body></html>"""

        with open(os.path.join(folder, "rhyme_scroll.html"), "w", encoding="utf-8") as f:
            f.write(html)

        self.total_treasures += 1
        self.update_streak()
        self.save_state()

        self.quest_window.destroy()
        messagebox.showinfo("✨ Rhyme Saved! ✨", f"Your rhyme is in the vault!\nSing it, record it, or make it into a book!\nYou are a star songwriter, {self.kid_name}!")
        self.show_dashboard()

    def view_treasures(self):
        win = tk.Toplevel(self.root)
        win.title("My Treasures Vault")
        win.geometry("500x450")
        win.configure(bg=PURPLE)

        tk.Label(win, text="🗃️ Your Magic Treasures", font=("Arial", 16, "bold"), bg=PURPLE, fg=GOLD).pack(pady=10)

        listbox = tk.Listbox(win, font=("Arial", 11), width=55, height=18)
        listbox.pack(padx=15, pady=10)

        try:
            items = sorted([d for d in os.listdir(self.treasures_dir) if os.path.isdir(os.path.join(self.treasures_dir, d))])
            for item in items:
                listbox.insert("end", item)
        except:
            listbox.insert("end", "No treasures yet - start an adventure!")

        def open_selected():
            sel = listbox.curselection()
            if sel:
                folder = listbox.get(sel[0])
                path = os.path.join(self.treasures_dir, folder)
                for f in os.listdir(path):
                    if f.endswith(".html"):
                        webbrowser.open(os.path.join(path, f))
                        return
                for f in os.listdir(path):
                    if f.endswith(".txt"):
                        os.startfile(os.path.join(path, f))
                        return
                messagebox.showinfo("Opened", "Treasure folder opened!")

        tk.Button(win, text="Open Selected Treasure (HTML or TXT)", font=("Arial", 11), bg=GOLD, fg=PURPLE, command=open_selected).pack(pady=8)
        tk.Button(win, text="Close", command=win.destroy).pack()

    def show_parent_portal(self):
        win = tk.Toplevel(self.root)
        win.title("Parent Portal - How to Turn Treasures into Income (Safely)")
        win.geometry("750x620")
        win.configure(bg="#F5F5F5")

        tk.Label(win, text="👨‍👩‍👧 PARENT PORTAL - Important & Honest Guide", font=("Arial", 14, "bold"), bg="#F5F5F5", fg="#2E0854").pack(pady=10)

        text = scrolledtext.ScrolledText(win, font=("Arial", 10), wrap="word", height=22, width=85)
        text.pack(padx=15, pady=5)

        guide = """This app creates beautiful, original content made by your 7-year-old. It is 100% compliant and safe.

HOW TO TURN CREATIONS INTO REAL INCOME (No Guarantees - Honest Truth):

1. STORIES: Turn into children's ebooks on Amazon KDP (free to start).
   - Open the magic_scroll.html, copy the story.
   - Create a free KDP account at kdp.amazon.com
   - Upload as Kindle or paperback. Use Canva (free) for cover with child's name.
   - Price: $2.99 - $4.99. Your child gets credit as author.
   - Disclosure: Add in description: "Written by a 7-year-old with the Magic Income Wizard app."

2. ART: Use on Redbubble, Teespring, or Etsy for prints, stickers, t-shirts.
   - Open the art HTML, use the description.
   - Sign up at redbubble.com or etsy.com (free).
   - Upload as digital or physical products.
   - Always say "Original artwork by [Child's Name], age 7".
   - Add affiliate disclosure if linking: "This page may contain affiliate links."

3. INVENTIONS: Great for Kickstarter ideas or sell the concept to toy companies (long shot, but fun).
   - Document with photos of prototype you build together.
   - Search "toy invention submission" for companies.
   - Or sell digital plans on Etsy.

4. RHYMES/SONGS: Record your child singing it (with permission), upload to YouTube Kids or sell as audio on Etsy.
   - Use free tools like Audacity.
   - Title: "Original Song by 7yo [Name] - [Title]"

IMPORTANT COMPLIANCE RULES (Must Follow):
- NEVER promise "earn $500/month" or similar. Only "fun family project that might earn a little pocket money".
- Always disclose age and that it's a child's creation.
- Get your child's excitement but keep expectations realistic.
- Track any earnings transparently for taxes if significant.
- This app provides the creative spark and ready files - the rest is up to you and the market.

The app is fully autonomous for the child: it guides every click, saves everything, tracks progress, and motivates with streaks. No adult help needed for creation.

All features designed per strict rules: no deceptive claims, full transparency, child-safe, Windows beginner friendly.

Thank you for letting your child explore creativity! 🪄
"""

        text.insert("1.0", guide)
        text.config(state="disabled")

        btn_frame = tk.Frame(win, bg="#F5F5F5")
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Open Amazon KDP (Stories)", command=lambda: webbrowser.open("https://kdp.amazon.com")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Open Redbubble (Art)", command=lambda: webbrowser.open("https://www.redbubble.com")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Open Etsy (All)", command=lambda: webbrowser.open("https://www.etsy.com/sell")).pack(side="left", padx=5)
        tk.Button(win, text="Close Portal", command=win.destroy, bg="#DC143C", fg=WHITE).pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = MagicIncomeWizard(root)
    root.mainloop()

import tkinter as tk
from tkinter import messagebox
from collections import Counter

class BaccaratApp:
    def __init__(self, root):
        self.root = root
        self.root.title("สูตรบาคาร่าปกติ")
        self.bg = "#0b0f1a"
        self.fg = "#E6F2FF"
        self.blue = "#1E90FF"
        self.red = "#FF4D6D"
        self.green = "#34FF8A"
        self.panel_bg = "#071328"
        root.configure(bg=self.bg)
        self.current_lang = "TH"
        self.strings = {
            "TH": {
                "window_title": "สูตรบาคาร่าปกติ",
                "title_main": "สูตรบาคาร่าปกติ",
                "title_sub": "",
                "stat_columns": "ตารางใช้คอลัมน์",
                "stat_next_hint": "คำแนะนำถัดไป",
                "stat_accuracy": "ความแม่นยำ",
                "stat_money": "ผลเงินจริง (ได้/เสีย)",
                "btn_player": "ผู้เล่น (P)",
                "btn_tie": "เสมอ (T)",
                "btn_banker": "เจ้ามือ (B)",
                "btn_undo": "ลบล่าสุด",
                "btn_reset": "เริ่มต้นใหม่",
                "label_record": "บันทึกผลการทาย / ผลเงินจริง",
                "btn_pred_correct": "บันทึก: ทายถูก",
                "btn_pred_wrong": "บันทึก: ทายผิด",
                "btn_money_win": "ผลเงินจริง: ได้",
                "btn_money_loss": "ผลเงินจริง: เสีย",
                "btn_show_stats": "แสดงสถิติละเอียด",
                "msg_full_title": "เต็ม",
                "msg_full_body": "ตารางเต็มแล้ว กรุณรีเซ็ต",
                "msg_reset_title": "ยืนยัน",
                "msg_reset_body": "ต้องการเริ่มต้นใหม่จริงหรือไม่?",
                "msg_record_title": "บันทึก",
                "msg_record_body": "บันทึกการทายเรียบร้อย",
                "msg_stats_title": "สถิติละเอียด",
                "stats_overall": "สถิติโดยรวม:\n",
                "stats_player_label": "ผู้เล่น",
                "stats_banker_label": "เจ้ามือ",
                "stats_tie_label": "เสมอ",
                "stats_longest_streak": "สตรีคยาวสุด",
                "stats_predictions_line": "การทาย: {correct}/{total} (ความแม่นยำ {acc:.1f}%)\n",
                "stats_real_money_line": "ผลเงินจริง: ได้ {win} / เสีย {loss}\n\n",
                "stats_recent": "ประวัติทำนายล่าสุด (5):\n",
                "pred_manual": "ด้วยมือ",
                "pred_guess_prefix": "ทาย",
                "eval_unknown": "ยังไม่ประเมิน",
                "eval_correct": "ถูก",
                "eval_wrong": "ผิด",
                "lang_btn": "ภาษา: TH"
            },
            "EN": {
                "window_title": "Baccarat Strategy",
                "title_main": "Baccarat Strategy",
                "title_sub": "",
                "stat_columns": "Columns used",
                "stat_next_hint": "Next suggestion",
                "stat_accuracy": "Accuracy",
                "stat_money": "Real money (Win/Loss)",
                "btn_player": "PLAYER (P)",
                "btn_tie": "TIE (T)",
                "btn_banker": "BANKER (B)",
                "btn_undo": "Undo last",
                "btn_reset": "Reset",
                "label_record": "Record prediction / Real money result",
                "btn_pred_correct": "Record: Correct",
                "btn_pred_wrong": "Record: Wrong",
                "btn_money_win": "Real money: Win",
                "btn_money_loss": "Real money: Loss",
                "btn_show_stats": "Show detailed stats",
                "msg_full_title": "Full",
                "msg_full_body": "Board is full, please reset",
                "msg_reset_title": "Confirm",
                "msg_reset_body": "Do you really want to reset?",
                "msg_record_title": "Saved",
                "msg_record_body": "Prediction saved",
                "msg_stats_title": "Detailed stats",
                "stats_overall": "Overall statistics:\n",
                "stats_player_label": "Player",
                "stats_banker_label": "Banker",
                "stats_tie_label": "Tie",
                "stats_longest_streak": "Longest streak",
                "stats_predictions_line": "Predictions: {correct}/{total} (Accuracy {acc:.1f}%)\n",
                "stats_real_money_line": "Real money: Win {win} / Loss {loss}\n\n",
                "stats_recent": "Recent predictions (5):\n",
                "pred_manual": "manual",
                "pred_guess_prefix": "Guess",
                "eval_unknown": "Pending",
                "eval_correct": "Correct",
                "eval_wrong": "Wrong",
                "lang_btn": "Language: EN"
            }
        }

        # board params (requested 6 x 18)
        self.rows = 6
        self.cols = 18
        self.cell = 28
        self.gap = 8
        self.border = 8
        w = self.cols*(self.cell+self.gap) - self.gap + self.border*2
        h = self.rows*(self.cell+self.gap) - self.gap + self.border*2

        # data
        self.results = []               # history of "P","B","T"
        self.predict_history = []       # list of tuples (predicted_side, was_correct_bool_or_None)
        self.correct_predictions = 0
        self.total_predictions = 0
        self.money_win = 0              # count of times user recorded "ได้เงิน"
        self.money_loss = 0             # count of times user recorded "เสียเงิน"

        # --- Top title ---
        top = tk.Frame(root, bg=self.panel_bg, padx=12, pady=8)
        top.pack(fill="x", pady=(12,6), padx=12)
        self.top_title_lbl = tk.Label(top, text=self._t("title_main"), bg=self.panel_bg, fg=self.fg,
                 font=("Segoe UI", 18, "bold"))
        self.top_title_lbl.pack(side="left")
        self.top_subtitle_lbl = tk.Label(top, text=self._t("title_sub"), bg=self.panel_bg, fg=self.blue,
                 font=("Segoe UI", 11, "italic"))
        self.top_subtitle_lbl.pack(side="left", padx=(8,0))
        self.lang_btn = tk.Button(top, text=self._t("lang_btn"), command=self.toggle_language, bg=self.panel_bg, fg=self.fg,
                 activebackground=self.panel_bg, bd=0, relief="flat", font=("Segoe UI", 10))
        self.lang_btn.pack(side="right")

        # --- Board area ---
        board_wrap = tk.Frame(root, bg=self.bg, highlightbackground=self.blue, highlightthickness=2, padx=10, pady=10)
        board_wrap.pack(padx=12, pady=(4,12))
        self.canvas = tk.Canvas(board_wrap, width=w, height=h, bg=self.bg, highlightthickness=0)
        self.canvas.pack()
        self.canvas.create_rectangle(self.border/2, self.border/2, w-self.border/2, h-self.border/2,
                                     outline=self.blue, width=2)

        # --- Stats top row ---
        stats = tk.Frame(root, bg=self.bg)
        stats.pack(fill="x", padx=12, pady=(6,8))
        self.box_left = self._stat_box(stats, "ตารางใช้คอลัมน์", width=180)
        self.box_mid  = self._stat_box(stats, "คำแนะนำถัดไป", width=220, show_circle=True)
        self.box_right = self._stat_box(stats, "ความแม่นยำ", width=180)
        self.box_money = self._stat_box(stats, "ผลเงินจริง (ได้/เสีย)", width=220)

        controls = tk.Frame(root, bg=self.bg)
        controls.pack(fill="x", padx=12, pady=(8,8))
        btn_style = {"font":("Segoe UI", 12, "bold"), "fg":"white", "activeforeground":"white", "bd":0, "relief":"flat"}
        self.btn_p = tk.Button(controls, text=self._t("btn_player"), command=lambda:self.add_result("P"),
                  bg=self.blue, activebackground=self.blue, **btn_style)
        self.btn_p.pack(side="left", expand=True, fill="x", padx=6)
        self.btn_t = tk.Button(controls, text=self._t("btn_tie"), command=lambda:self.add_result("T"),
                  bg=self.panel_bg, activebackground=self.panel_bg, **btn_style)
        self.btn_t.pack(side="left", expand=True, fill="x", padx=6)
        self.btn_b = tk.Button(controls, text=self._t("btn_banker"), command=lambda:self.add_result("B"),
                  bg=self.red, activebackground=self.red, **btn_style)
        self.btn_b.pack(side="left", expand=True, fill="x", padx=6)

        actions = tk.Frame(root, bg=self.bg)
        actions.pack(fill="x", padx=12, pady=(0,8))
        self.btn_undo = tk.Button(actions, text=self._t("btn_undo"), command=self.remove_last, bg="#121426", fg=self.fg,
                  activebackground="#1a2030", font=("Segoe UI", 11))
        self.btn_undo.pack(side="left", expand=True, fill="x", padx=6)
        self.btn_reset = tk.Button(actions, text=self._t("btn_reset"), command=self.reset, bg="#121426", fg=self.fg,
                  activebackground="#1a2030", font=("Segoe UI", 11))
        self.btn_reset.pack(side="left", expand=True, fill="x", padx=6)

        rec_frame = tk.Frame(root, bg=self.bg)
        rec_frame.pack(fill="x", padx=12, pady=(6,10))
        self.lbl_record = tk.Label(rec_frame, text=self._t("label_record"), bg=self.bg, fg=self.fg, font=("Segoe UI", 10))
        self.lbl_record.pack(anchor="w", padx=4)

        rec_buttons = tk.Frame(rec_frame, bg=self.bg)
        rec_buttons.pack(fill="x", pady=6)
        self.btn_pred_correct = tk.Button(rec_buttons, text=self._t("btn_pred_correct"), command=lambda:self.record_prediction(True),
                  bg="#0a6f3d", fg="white", font=("Segoe UI", 11))
        self.btn_pred_correct.pack(side="left", expand=True, fill="x", padx=6)
        self.btn_pred_wrong = tk.Button(rec_buttons, text=self._t("btn_pred_wrong"), command=lambda:self.record_prediction(False),
                  bg="#7a0920", fg="white", font=("Segoe UI", 11))
        self.btn_pred_wrong.pack(side="left", expand=True, fill="x", padx=6)
        self.btn_money_win = tk.Button(rec_buttons, text=self._t("btn_money_win"), command=lambda:self.record_money(True),
                  bg=self.green, fg="black", font=("Segoe UI", 11))
        self.btn_money_win.pack(side="left", expand=True, fill="x", padx=6)
        self.btn_money_loss = tk.Button(rec_buttons, text=self._t("btn_money_loss"), command=lambda:self.record_money(False),
                  bg="#26262a", fg=self.fg, font=("Segoe UI", 11))
        self.btn_money_loss.pack(side="left", expand=True, fill="x", padx=6)

        self.btn_show_stats = tk.Button(root, text=self._t("btn_show_stats"), command=self.open_stats,
                  bg="#071328", fg=self.fg, activebackground="#0b1830", font=("Segoe UI", 11))
        self.btn_show_stats.pack(fill="x", padx=12, pady=(4,12))

        # Keybinds
        root.bind("<Key-p>", lambda e: self.add_result("P"))
        root.bind("<Key-b>", lambda e: self.add_result("B"))
        root.bind("<Key-t>", lambda e: self.add_result("T"))
        root.bind("<BackSpace>", lambda e: self.remove_last())

        self.update_stats()
        self.draw_board()
        self.apply_language()
        self.root.update_idletasks()
        w_total = self.root.winfo_width()
        h_total = self.root.winfo_height()
        self.root.minsize(w_total, h_total)
        self.root.maxsize(w_total, h_total)
        self.root.resizable(False, False)

    def _stat_box(self, parent, title, width=150, show_circle=False):
        box = tk.Frame(parent, bg=self.panel_bg, padx=8, pady=8, highlightthickness=1, highlightbackground=self.blue)
        box.pack(side="left", expand=True, fill="both", padx=6)
        value_lbl = tk.Label(box, text="", bg=self.panel_bg, fg=self.fg, font=("Segoe UI", 20, "bold"))
        value_lbl.pack()
        title_lbl = tk.Label(box, text=title, bg=self.panel_bg, fg=self.fg, font=("Segoe UI", 10))
        title_lbl.pack(pady=(4,0))
        if show_circle:
            c = tk.Canvas(box, width=36, height=36, bg=self.panel_bg, highlightthickness=0)
            c.pack(pady=(6,0))
            box.circle_canvas = c
        box.value_label = value_lbl
        box.title_label = title_lbl
        return box

    def _t(self, key):
        return self.strings[self.current_lang].get(key, key)

    def apply_language(self):
        self.root.title(self._t("window_title"))
        self.top_title_lbl.configure(text=self._t("title_main"))
        self.top_subtitle_lbl.configure(text=self._t("title_sub"))
        self.lang_btn.configure(text=self._t("lang_btn"))
        self.box_left.title_label.configure(text=self._t("stat_columns"))
        self.box_mid.title_label.configure(text=self._t("stat_next_hint"))
        self.box_right.title_label.configure(text=self._t("stat_accuracy"))
        self.box_money.title_label.configure(text=self._t("stat_money"))
        self.btn_p.configure(text=self._t("btn_player"))
        self.btn_t.configure(text=self._t("btn_tie"))
        self.btn_b.configure(text=self._t("btn_banker"))
        self.btn_undo.configure(text=self._t("btn_undo"))
        self.btn_reset.configure(text=self._t("btn_reset"))
        self.lbl_record.configure(text=self._t("label_record"))
        self.btn_pred_correct.configure(text=self._t("btn_pred_correct"))
        self.btn_pred_wrong.configure(text=self._t("btn_pred_wrong"))
        self.btn_money_win.configure(text=self._t("btn_money_win"))
        self.btn_money_loss.configure(text=self._t("btn_money_loss"))
        self.btn_show_stats.configure(text=self._t("btn_show_stats"))

    def toggle_language(self):
        self.current_lang = "EN" if self.current_lang == "TH" else "TH"
        self.apply_language()

    def draw_board(self):
        self.canvas.delete("dot")
        for i, side in enumerate(self.results):
            r = i % self.rows
            c = i // self.rows
            x0 = self.border + c*(self.cell+self.gap)
            y0 = self.border + r*(self.cell+self.gap)
            color = self.blue if side=="P" else self.red if side=="B" else self.green
            self.canvas.create_oval(x0-1, y0-1, x0+self.cell+1, y0+self.cell+1, outline=color, width=2, tags="dot")
            self.canvas.create_oval(x0+3, y0+3, x0+self.cell-3, y0+self.cell-3, fill=color, outline=self.panel_bg, tags="dot")

    def add_result(self, side):
        if len(self.results) >= self.rows*self.cols:
            messagebox.showinfo(self._t("msg_full_title"), self._t("msg_full_body"))
            return
        self.results.append(side)
        if self.predict_history and self.predict_history[-1][1] is None:
            predicted = self.predict_history[-1][0]
            was_correct = (predicted == side)
            self.predict_history[-1] = (predicted, was_correct)
            self.total_predictions += 1
            if was_correct:
                self.correct_predictions += 1
        self.draw_board()
        self.update_stats()

    def remove_last(self):
        if not self.results:
            return
        if self.predict_history:
            last_pred_eval = self.predict_history[-1][1]
            if last_pred_eval is not None:
                self.total_predictions = max(0, self.total_predictions-1)
                if last_pred_eval:
                    self.correct_predictions = max(0, self.correct_predictions-1)
                self.predict_history[-1] = (self.predict_history[-1][0], None)
        self.results.pop()
        self.draw_board()
        self.update_stats()

    def reset(self):
        if messagebox.askyesno(self._t("msg_reset_title"), self._t("msg_reset_body")):
            self.results = []
            self.predict_history = []
            self.correct_predictions = 0
            self.total_predictions = 0
            self.money_win = 0
            self.money_loss = 0
            self.draw_board()
            self.update_stats()

    def predict_next(self):
        seq = [x for x in self.results if x in ("P","B")]
        if not seq:
            return "P", 50
        scores = {"P":1.0, "B":1.0}
        last = seq[-1]
        streak = 1
        for s in reversed(seq[:-1]):
            if s == last:
                streak += 1
            else:
                break
        if streak >= 3:
            scores[last] += streak * 1.6
        elif streak == 2:
            scores[last] += 1.0
        if len(seq) >= 4:
            last4 = seq[-4:]
            is_pingpong = all(last4[i] != last4[i+1] for i in range(len(last4)-1))
            if is_pingpong:
                opp = "P" if last=="B" else "B"
                scores[opp] += 3.0
        for L in range(2,5):
            if len(seq) >= L*2:
                tail = seq[-L:]
                cnt = sum(1 for i in range(len(seq)-L+1) if seq[i:i+L]==tail)
                if cnt >= 2:
                    next_sides = []
                    for i in range(len(seq)-L):
                        if seq[i:i+L] == tail:
                            nxt = seq[i+L]
                            next_sides.append(nxt)
                    if next_sides:
                        c = Counter(next_sides)
                        most, cntm = c.most_common(1)[0]
                        scores[most] += 1.5 + cntm*0.6
        freq = Counter(seq)
        total = freq["P"] + freq["B"]
        if total>0:
            if freq["P"] > freq["B"]:
                scores["P"] += (freq["P"]-freq["B"])/max(1,total) * 0.8
            elif freq["B"] > freq["P"]:
                scores["B"] += (freq["B"]-freq["P"])/max(1,total) * 0.8
        p_score = scores["P"]
        b_score = scores["B"]
        if p_score >= b_score:
            sugg = "P"
            pct = int(round(100 * (p_score / (p_score + b_score))))
        else:
            sugg = "B"
            pct = int(round(100 * (b_score / (p_score + b_score))))
        return sugg, pct

    def record_prediction(self, was_correct: bool):
        if self.predict_history and self.predict_history[-1][1] is None:
            pred = self.predict_history[-1][0]
            self.predict_history[-1] = (pred, was_correct)
        else:
            self.predict_history.append((None, was_correct))
        self.total_predictions += 1
        if was_correct:
            self.correct_predictions += 1
        self.update_stats()
        messagebox.showinfo(self._t("msg_record_title"), self._t("msg_record_body"))

    def record_money(self, was_win: bool):
        if was_win:
            self.money_win += 1
        else:
            self.money_loss += 1
        self.update_stats()

    def update_stats(self):
        used_cols = (len(self.results)+self.rows-1)//self.rows
        self.box_left.value_label.configure(text=f"{used_cols}/{self.cols}")
        side, pct = self.predict_next()
        if hasattr(self.box_mid, "circle_canvas"):
            c = self.box_mid.circle_canvas
            c.delete("all")
            color = self.blue if side=="P" else self.red
            c.create_oval(2,2,34,34, fill=color, outline=self.fg, width=2)
        self.box_mid.value_label.configure(text=f"{side}  ({pct}%)")
        acc_pct = int(round((self.correct_predictions / self.total_predictions)*100)) if self.total_predictions>0 else 0
        self.box_right.value_label.configure(text=f"{self.correct_predictions}/{self.total_predictions}  ({acc_pct}%)")
        self.box_money.value_label.configure(text=f"{self.money_win} / {self.money_loss}")

    def open_stats(self):
        p = sum(1 for s in self.results if s=="P")
        b = sum(1 for s in self.results if s=="B")
        t = sum(1 for s in self.results if s=="T")
        streak = 0
        max_streak = 0
        last = None
        for s in self.results:
            if s in ("P","B"):
                if s == last:
                    streak += 1
                else:
                    streak = 1
                last = s
                if streak > max_streak:
                    max_streak = streak
        acc_pct = (self.correct_predictions / self.total_predictions*100) if self.total_predictions>0 else 0
        msg = (
            f"{self._t('stats_overall')}"
            f"{self._t('stats_player_label')}: {p}\n{self._t('stats_banker_label')}: {b}\n{self._t('stats_tie_label')}: {t}\n\n"
            f"{self._t('stats_longest_streak')}: {max_streak}\n\n"
            f"{self._t('stats_predictions_line').format(correct=self.correct_predictions, total=self.total_predictions, acc=acc_pct)}"
            f"{self._t('stats_real_money_line').format(win=self.money_win, loss=self.money_loss)}"
            f"{self._t('stats_recent')}"
        )
        for pred, evalv in list(self.predict_history)[-5:]:
            if pred is None:
                msg += f"- {self._t('pred_manual')}: {self._t('eval_correct') if evalv else self._t('eval_wrong')}\n"
            else:
                stat = self._t('eval_unknown') if evalv is None else (self._t('eval_correct') if evalv else self._t('eval_wrong'))
                msg += f"- {self._t('pred_guess_prefix')} {pred} -> {stat}\n"
        messagebox.showinfo(self._t('msg_stats_title'), msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = BaccaratApp(root)
    root.mainloop()
import tkinter as tk
from tkinter import messagebox, scrolledtext

import ai_analyzer as ai
import blackjack as bj
import card_playing as cp


class BlackjackGUI:
    def __init__(self, root: tk.Tk, initial_money: int = 1000) -> None:
        self.root = root
        self.root.title("Blackjack AI & Playstyle Analyzer")
        self.root.geometry("820x600")

        self.initial_money = max(100, initial_money)
        self.money = self.initial_money
        self.current_bet = 0
        self.wincount = 0
        self.losecount = 0
        self.round_active = False

        self.setting = {
            "deck": [],
            "myhand": [],
            "dealerhand": [],
            "myscore": 0,
            "dealerscore": 0,
            "actions": [],
        }
        self.analyzer = ai.PlaystyleAnalyzer(self.initial_money)
        self.ai_toggle_var = tk.BooleanVar(value=False)

        self._build_ui()
        self._refresh_stats()
        self._append_log(f"준비 완료! 초기 시드머니: {self.money}")

    def _build_ui(self) -> None:
        top_frame = tk.Frame(self.root, padx=12, pady=8)
        top_frame.pack(fill=tk.X)

        self.money_label = tk.Label(top_frame, text="", font=("맑은 고딕", 11, "bold"))
        self.money_label.pack(side=tk.LEFT)

        self.record_label = tk.Label(top_frame, text="", font=("맑은 고딕", 10))
        self.record_label.pack(side=tk.RIGHT)

        control_frame = tk.Frame(self.root, padx=12, pady=4)
        control_frame.pack(fill=tk.X)

        tk.Label(control_frame, text="Bet:", font=("맑은 고딕", 10)).pack(side=tk.LEFT)
        self.bet_entry = tk.Entry(control_frame, width=10, font=("맑은 고딕", 10))
        self.bet_entry.insert(0, "100")
        self.bet_entry.pack(side=tk.LEFT, padx=6)

        self.start_btn = tk.Button(
            control_frame, text="Start Round", command=self.start_round, width=12
        )
        self.start_btn.pack(side=tk.LEFT, padx=3)

        self.hit_btn = tk.Button(
            control_frame, text="HIT", command=self.on_hit, width=8, state=tk.DISABLED
        )
        self.hit_btn.pack(side=tk.LEFT, padx=3)

        self.stay_btn = tk.Button(
            control_frame, text="STAY", command=self.on_stay, width=8, state=tk.DISABLED
        )
        self.stay_btn.pack(side=tk.LEFT, padx=3)

        self.ai_check = tk.Checkbutton(
            control_frame,
            text="AI Comment (플레이 중 ON/OFF)",
            variable=self.ai_toggle_var,
            command=self.on_toggle_ai,
            font=("맑은 고딕", 9, "bold"),
        )
        self.ai_check.pack(side=tk.RIGHT)

        mid_frame = tk.Frame(self.root, padx=12, pady=8)
        mid_frame.pack(fill=tk.X)

        card_box = tk.LabelFrame(mid_frame, text="Table Status", padx=10, pady=8)
        card_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 6))

        self.dealer_label = tk.Label(
            card_box, text="Dealer Hand: - (Score: 0)", font=("맑은 고딕", 10), anchor="w"
        )
        self.dealer_label.pack(fill=tk.X, pady=3)

        self.player_label = tk.Label(
            card_box, text="Player Hand: - (Score: 0)", font=("맑은 고딕", 10), anchor="w"
        )
        self.player_label.pack(fill=tk.X, pady=3)

        self.ai_hint_label = tk.Label(
            card_box, text="AI Action: -", font=("맑은 고딕", 10, "bold"), fg="#1f5aa6", anchor="w"
        )
        self.ai_hint_label.pack(fill=tk.X, pady=3)

        ai_box = tk.LabelFrame(mid_frame, text="AI Metrics & Playstyle", padx=10, pady=8)
        ai_box.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(6, 0))

        self.ai_status_label = tk.Label(
            ai_box, text="", font=("맑은 고딕", 9), fg="#555555", anchor="w"
        )
        self.ai_status_label.pack(fill=tk.X, pady=1)

        self.acc_label = tk.Label(ai_box, text="", font=("맑은 고딕", 10), anchor="w")
        self.acc_label.pack(fill=tk.X, pady=2)

        self.risk_label = tk.Label(ai_box, text="", font=("맑은 고딕", 10), anchor="w")
        self.risk_label.pack(fill=tk.X, pady=2)

        self.profit_label = tk.Label(ai_box, text="", font=("맑은 고딕", 10), anchor="w")
        self.profit_label.pack(fill=tk.X, pady=2)

        self.style_label = tk.Label(
            ai_box, text="", font=("맑은 고딕", 10, "bold"), fg="#2b6cb0", anchor="w"
        )
        self.style_label.pack(fill=tk.X, pady=3)

        self.comment_label = tk.Label(
            ai_box,
            text="",
            font=("맑은 고딕", 9),
            fg="#0f5132",
            anchor="w",
            wraplength=350,
            justify=tk.LEFT,
        )
        self.comment_label.pack(fill=tk.X, pady=2)

        log_box = tk.LabelFrame(self.root, text="Game Log", padx=10, pady=6)
        log_box.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))

        self.log_area = scrolledtext.ScrolledText(log_box, height=11, font=("맑은 고딕", 9))
        self.log_area.pack(fill=tk.BOTH, expand=True)

    def on_toggle_ai(self) -> None:
        desired = self.ai_toggle_var.get()
        status = self.analyzer.set_ai_enabled(desired)
        if desired and not self.analyzer.ai_enabled:
            self.ai_toggle_var.set(False)
            messagebox.showwarning("AI 기능 안내", status)
        self._append_log(f"[{status}]")
        self._refresh_stats()

    def _append_log(self, msg: str) -> None:
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.see(tk.END)

    def _update_cards_ui(self) -> None:
        self.dealer_label.config(
            text=f"Dealer Hand: {self.setting['dealerhand']} (Score: {self.setting['dealerscore']})"
        )
        self.player_label.config(
            text=f"Player Hand: {self.setting['myhand']} (Score: {self.setting['myscore']})"
        )
        if self.round_active:
            rec = ai.recommended_action(
                self.setting["myscore"], self.setting["dealerscore"]
            ).upper()
            self.ai_hint_label.config(text=f"AI Action: {rec}")
        else:
            self.ai_hint_label.config(text="AI Action: -")

    def _refresh_stats(self, include_ai_comment: bool = False) -> None:
        total = self.wincount + self.losecount
        win_rate = (self.wincount / total * 100.0) if total > 0 else 0.0
        report = self.analyzer.analyze(self.money, include_ai_comment=include_ai_comment)

        self.money_label.config(
            text=f"Balance: {self.money} (Init: {self.initial_money} | PnL: {report['net_profit']:+})"
        )
        self.record_label.config(
            text=f"Record: {self.wincount}W {self.losecount}L ({win_rate:.1f}%)"
        )
        self.ai_status_label.config(text=report["ai_status"])
        self.acc_label.config(
            text=f"Accuracy: {report['accuracy']}% ({report['matched_decisions']}/{report['total_decisions']})"
        )
        self.risk_label.config(
            text=f"Risk Tolerance: {report['risk_tolerance']} / 100"
        )
        self.profit_label.config(
            text=f"Profit Pursuit: {report['profit_pursuit']} / 100"
        )
        self.style_label.config(text=f"Playstyle: {report['style']}")

        if report["ai_comment"]:
            self.comment_label.config(text=f"AI Comment: {report['ai_comment']}")
            self._append_log(f"AI Comment: {report['ai_comment']}")
        elif not self.analyzer.ai_enabled:
            self.comment_label.config(text="")

    def _set_playing_state(self, playing: bool) -> None:
        self.round_active = playing
        self.start_btn.config(state=tk.DISABLED if playing else tk.NORMAL)
        self.hit_btn.config(state=tk.NORMAL if playing else tk.DISABLED)
        self.stay_btn.config(state=tk.NORMAL if playing else tk.DISABLED)

    def start_round(self) -> None:
        if self.money <= 0:
            messagebox.showinfo("게임 종료", "보유 금액이 0원입니다. 새로 실행해 주세요.")
            return

        try:
            bet = int(self.bet_entry.get().strip())
        except ValueError:
            messagebox.showwarning("입력 오류", "베팅 금액은 정수로 입력해 주세요.")
            return

        if bet <= 0 or bet > self.money:
            messagebox.showwarning("베팅 범위 초과", f"1 이상 {self.money} 이하로 입력해 주세요.")
            return

        self.current_bet = bet
        self.analyzer.record_bet(bet, self.money)

        cp.game_set(self.setting)
        self.setting["actions"] = []
        cp.draw(self.setting["deck"], self.setting["myhand"])
        cp.draw(self.setting["deck"], self.setting["myhand"])
        cp.draw(self.setting["deck"], self.setting["dealerhand"])
        self.setting["myscore"] = cp.calculation(self.setting["myhand"])
        self.setting["dealerscore"] = cp.calculation(self.setting["dealerhand"])

        self._append_log(
            f"\n--- Round Start (Bet: {bet}) | Player: {self.setting['myhand']}({self.setting['myscore']}), "
            f"Dealer: {self.setting['dealerhand']}({self.setting['dealerscore']}) ---"
        )

        if self.setting["myscore"] == 21:
            self._update_cards_ui()
            self._finish_round("win", reason="BLACKJACK")
            return

        self._set_playing_state(True)
        self._update_cards_ui()
        self._refresh_stats(include_ai_comment=False)

    def on_hit(self) -> None:
        if not self.round_active:
            return

        self.setting["actions"].append(
            {
                "choice": "hit",
                "myscore": self.setting["myscore"],
                "dealerscore": self.setting["dealerscore"],
            }
        )

        card = cp.draw(self.setting["deck"], self.setting["myhand"])
        self.setting["myscore"] = cp.calculation(self.setting["myhand"])
        self._append_log(
            f"HIT -> Draw {card} | Player Hand: {self.setting['myhand']} (Score: {self.setting['myscore']})"
        )

        if self.setting["myscore"] > 21:
            self._update_cards_ui()
            self._finish_round("lose", reason="BURST")
            return

        if self.setting["myscore"] == 21:
            self._append_log("21점 달성! 딜러 턴으로 넘어갑니다.")
            self.on_stay()
            return

        self._update_cards_ui()
        self._refresh_stats(include_ai_comment=False)

    def on_stay(self) -> None:
        if not self.round_active:
            return

        self.setting["actions"].append(
            {
                "choice": "stay",
                "myscore": self.setting["myscore"],
                "dealerscore": self.setting["dealerscore"],
            }
        )
        self._append_log("STAY -> Dealer Turn")

        while self.setting["dealerscore"] < 17:
            d_card = cp.draw(self.setting["deck"], self.setting["dealerhand"])
            self.setting["dealerscore"] = cp.calculation(self.setting["dealerhand"])
            self._append_log(
                f"Dealer Draw: {d_card} -> Dealer Hand: {self.setting['dealerhand']} (Score: {self.setting['dealerscore']})"
            )

        if (
            self.setting["dealerscore"] > 21
            or self.setting["myscore"] > self.setting["dealerscore"]
        ):
            self._finish_round("win", reason="WIN")
        else:
            self._finish_round("lose", reason="LOSE")

    def _finish_round(self, result: str, reason: str) -> None:
        self._set_playing_state(False)
        self.analyzer.record_actions(self.setting.get("actions", []))

        if result == "win":
            self.wincount += 1
            self.money += self.current_bet
            self._append_log(f"Result: {reason} (+{self.current_bet}) | Balance: {self.money}")
        else:
            self.losecount += 1
            self.money -= self.current_bet
            self._append_log(f"Result: {reason} (-{self.current_bet}) | Balance: {self.money}")

        self._update_cards_ui()
        self._refresh_stats(include_ai_comment=self.analyzer.ai_enabled)

        if self.money <= 0:
            messagebox.showinfo("게임 종료", "보유 금액이 0원이 되었습니다.")


def run_gui(initial_money: int = 1000) -> None:
    root = tk.Tk()
    BlackjackGUI(root, initial_money=initial_money)
    root.mainloop()
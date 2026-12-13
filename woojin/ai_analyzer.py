import statistics

try:
    from transformers import pipeline  # type: ignore

    _TRANSFORMERS_AVAILABLE = True
except ImportError:
    pipeline = None  # type: ignore
    _TRANSFORMERS_AVAILABLE = False


def recommended_action(myscore: int, dealerscore: int) -> str:
    """기준 전략(Basic Strategy 간소화 버전)에 따른 추천 행동('hit' 또는 'stay')을 반환합니다."""
    if myscore <= 11:
        return "hit"
    if myscore >= 17:
        return "stay"
    return "hit" if dealerscore >= 7 else "stay"


class PlaystyleAnalyzer:
    """플레이어의 정확도, 리스크 감수 정도, 수익 추구 정도 및 선택적 AI 코멘트를 분석합니다."""

    def __init__(self, initial_money: int, model_name: str = "gpt2") -> None:
        self.initial_money = max(1, initial_money)
        self.model_name = model_name
        self.total_decisions = 0
        self.matched_decisions = 0
        self.total_hits = 0
        self.high_risk_hits = 0
        self.bet_ratios: list[float] = []

        self.ai_enabled = False
        self._generator = None
        self._status_message = "AI 코멘트: OFF"

    def is_transformers_available(self) -> bool:
        return _TRANSFORMERS_AVAILABLE

    def set_ai_enabled(self, enabled: bool) -> str:
        """플레이 도중 AI 분석 기능을 ON/OFF 합니다."""
        if not enabled:
            self.ai_enabled = False
            self._status_message = "AI 코멘트: OFF"
            return self._status_message

        if not _TRANSFORMERS_AVAILABLE:
            self.ai_enabled = False
            self._status_message = "AI 코멘트: OFF (transformers 미설치)"
            return self._status_message

        if self._generator is None:
            try:
                self._generator = pipeline("text-generation", model=self.model_name)
            except Exception as exc:
                self.ai_enabled = False
                self._status_message = f"AI 코멘트: OFF (로드 실패: {exc})"
                return self._status_message

        self.ai_enabled = True
        self._status_message = f"AI 코멘트: ON ({self.model_name})"
        return self._status_message

    def record_bet(self, bet: int, current_money: int) -> None:
        if current_money > 0:
            self.bet_ratios.append(max(0.0, min(1.0, bet / current_money)))

    def record_actions(self, actions: list[dict]) -> None:
        for act in actions:
            choice = act.get("choice")
            myscore = act.get("myscore", 0)
            dealerscore = act.get("dealerscore", 0)

            self.total_decisions += 1
            if choice == recommended_action(myscore, dealerscore):
                self.matched_decisions += 1

            if choice == "hit":
                self.total_hits += 1
                if myscore >= 12:
                    self.high_risk_hits += 1

    def analyze(self, current_money: int, include_ai_comment: bool = False) -> dict:
        accuracy = (
            (self.matched_decisions / self.total_decisions) * 100.0
            if self.total_decisions > 0
            else 0.0
        )

        high_risk_hit_rate = (
            (self.high_risk_hits / self.total_hits) * 100.0
            if self.total_hits > 0
            else 0.0
        )
        avg_bet_pct = (
            statistics.mean(self.bet_ratios) * 100.0 if self.bet_ratios else 0.0
        )

        risk_tolerance = min(100.0, high_risk_hit_rate * 0.6 + avg_bet_pct * 0.4)

        net_profit = current_money - self.initial_money
        profit_rate = (net_profit / self.initial_money) * 100.0
        profit_pursuit = max(
            0.0, min(100.0, 50.0 + profit_rate * 0.5 + avg_bet_pct * 0.3)
        )

        style = self._classify_style(accuracy, risk_tolerance, profit_pursuit)

        comment = ""
        if include_ai_comment and self.ai_enabled and self._generator is not None:
            comment = self._generate_hf_comment(
                accuracy=accuracy,
                risk_tolerance=risk_tolerance,
                profit_pursuit=profit_pursuit,
                profit_rate=profit_rate,
                style=style,
            )

        return {
            "accuracy": round(accuracy, 1),
            "matched_decisions": self.matched_decisions,
            "total_decisions": self.total_decisions,
            "risk_tolerance": round(risk_tolerance, 1),
            "profit_pursuit": round(profit_pursuit, 1),
            "net_profit": net_profit,
            "profit_rate": round(profit_rate, 2),
            "style": style,
            "ai_status": self._status_message,
            "ai_comment": comment,
        }

    def _generate_hf_comment(
        self,
        accuracy: float,
        risk_tolerance: float,
        profit_pursuit: float,
        profit_rate: float,
        style: str,
    ) -> str:
        prompt = (
            f"Blackjack player summary: style={style}, accuracy={accuracy:.1f}%, "
            f"risk_tolerance={risk_tolerance:.1f}/100, profit_pursuit={profit_pursuit:.1f}/100, "
            f"profit_rate={profit_rate:.1f}%. Coaching tip:"
        )
        try:
            outputs = self._generator(
                prompt,
                max_new_tokens=35,
                num_return_sequences=1,
                do_sample=True,
                temperature=0.7,
            )
            full_text = outputs[0].get("generated_text", "")
            generated = full_text[len(prompt) :].strip()
            return generated.splitlines()[0] if generated else "플레이 기록 분석 완료"
        except Exception as exc:
            return f"AI 생성 중 오류: {exc}"

    @staticmethod
    def _classify_style(
        accuracy: float, risk_tolerance: float, profit_pursuit: float
    ) -> str:
        if risk_tolerance >= 60.0 and profit_pursuit >= 55.0:
            return "공격적 수익 추구형 (Aggressive Profit-Seeker)"
        if accuracy >= 75.0 and risk_tolerance < 55.0:
            return "전략 준수·안정형 (Disciplined Conservative)"
        if risk_tolerance >= 55.0:
            return "도전적 모험가형 (Risk-Taking Challenger)"
        return "신중 관망형 (Cautious Observer)"
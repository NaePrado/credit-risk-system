class CreditAnalysis:
    def __init__(self, monthly_income: float, debt_history: float):
        self.income = monthly_income
        self.debt = debt_history

    def calculate_score(self) -> float:
        if self.income < 0 or self.debt < 0:
            raise ValueError("Values cannot be negative")

        score = (self.income * 0.3) / (self.debt + 1)
        return round(score, 2)

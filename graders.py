def easy_grader(state):
    balance, income, expenses, day, risk_score = state
    return float(expenses / (income + 1e-6) < 0.75)

def medium_grader(state):
    balance, income, expenses, day, risk_score = state
    return float(risk_score < 0.7)

def hard_grader(state):
    balance, income, expenses, day, risk_score = state
    savings_rate = balance / (income * (day + 1) + 1e-6)
    return min(1.0, savings_rate / 0.5)  # target 50% savings

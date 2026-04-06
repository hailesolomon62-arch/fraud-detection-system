def decide(score):

    if score <= 30:
        return "ALLOW"
    elif score <= 70:
        return "REVIEW"
    else:
        return "BLOCK"
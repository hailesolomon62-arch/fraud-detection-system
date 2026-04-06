def calculate_score(row, prev_time):

    score = 0

    if row["is_new_device"] == 1:
        score += 30

    if row["amount"] > 1000:
        score += 25

    if row["otp_failures"] > 3:
        score += 35

    if prev_time is not None:
        if (row["time_minute"] - prev_time) < 2:
            score += 20

    return score
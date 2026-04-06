import pandas as pd
from rules import calculate_score
from fraud_engine import decide

df = pd.read_csv("transactions.csv")

df = df.sort_values(by=["user_id", "time_minute"])

# ✅ ADD THESE LINES
device_user_counts = df.groupby("device_id")["user_id"].nunique()
user_txn_counts = df.groupby("user_id")["txn_id"].count()

results = []

prev_times = {}

for _, row in df.iterrows():

    user = row["user_id"]
    prev_time = prev_times.get(user)

    score = calculate_score(row, prev_time)
    decision = decide(score)

    results.append({
        "txn_id": row["txn_id"],
        "user_id": user,
        "score": score,
        "decision": decision,
        "txn_count_user": user_txn_counts[user],   # ✅ added
        "is_shared_device": device_user_counts[row["device_id"]] > 1  # ✅ added
    })

    prev_times[user] = row["time_minute"]

output = pd.DataFrame(results)
output.to_csv("fraud_results.csv", index=False)
print(output)
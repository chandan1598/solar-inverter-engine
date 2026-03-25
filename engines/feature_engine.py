def normalize(value, min_val, max_val):
    if max_val == min_val:
        return 0
    return max(0, min(100, 100 * (value - min_val) / (max_val - min_val)))


def build_features(data):
    features = {}

    # Efficiency drop
    features["efficiency_drop"] = data["efficiency_drop_pct"]

    # Fault intensity
    features["fault_rate"] = normalize(data["faults_per_day"], 0, 5)

    # Temperature deviation
    temp_diff = data["avg_temp_c"] - data["optimal_temp_c"]
    features["temp_deviation"] = normalize(temp_diff, 0, 30)

    # High temp exposure
    features["high_temp_duration"] = data["high_temp_hours_pct"]

    # Output gap
    output_gap = (
        (data["expected_output"] - data["actual_output"])
        / data["expected_output"]
    ) * 100
    features["output_gap"] = output_gap

    # PR drop
    features["pr_drop"] = data["pr_drop_pct"]

    # Failure history
    features["failure_count"] = data["failures_last_90_days"]
    features["mtbf"] = data["mtbf_hours"]

    # Environmental
    features["temp_volatility"] = data["temp_volatility"]
    features["humidity"] = data["humidity"]
    features["dust"] = data["dust_index"]

    return features
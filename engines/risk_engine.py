def compute_risk(features):

    inverter_health = min(100, (
        0.5 * features["efficiency_drop"] +
        0.3 * features["fault_rate"] +
        0.2 * 15  # anomaly placeholder
    ))

    thermal_stress = min(100, (
        0.6 * features["temp_deviation"] +
        0.4 * features["high_temp_duration"]
    ))

    performance_degradation = min(100, (
        0.7 * features["output_gap"] +
        0.3 * features["pr_drop"]
    ))

    failure_history = min(100, (
        0.7 * features["failure_count"] * 10 +
        0.3 * (100 / max(features["mtbf"], 1))
    ))

    environmental_risk = min(100, (
        0.5 * features["temp_volatility"] +
        0.3 * features["humidity"] +
        0.2 * features["dust"]
    ))

    risk_score = (
        0.30 * inverter_health +
        0.20 * thermal_stress +
        0.20 * performance_degradation +
        0.15 * failure_history +
        0.15 * environmental_risk
    )

    if risk_score < 40:
        category = "Low"
    elif risk_score < 70:
        category = "Medium"
    else:
        category = "High"

    failure_probability = risk_score * 0.8

    components = {
        "Inverter Health": inverter_health * 0.30,
        "Thermal Stress": thermal_stress * 0.20,
        "Performance": performance_degradation * 0.20,
        "Failure History": failure_history * 0.15,
        "Environment": environmental_risk * 0.15
    }

    top_drivers = sorted(components.items(), key=lambda x: x[1], reverse=True)[:3]

    return {
        "risk_score": round(risk_score, 2),
        "category": category,
        "failure_probability": round(failure_probability, 2),
        "components": components,
        "top_drivers": top_drivers
    }
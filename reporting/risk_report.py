def generate_report(data, risk_output, loss):

    return {
        "summary": {
            "plant": data["plant_name"],
            "capacity": data["capacity_mw"],
            "risk_score": risk_output["risk_score"],
            "category": risk_output["category"],
            "failure_probability": risk_output["failure_probability"],
            "estimated_loss": loss
        },
        "top_drivers": risk_output["top_drivers"],
        "components": risk_output["components"]
    }
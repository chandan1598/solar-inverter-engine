from engines.feature_engine import build_features
from engines.risk_engine import compute_risk
from engines.financial_engine import estimate_loss
from reporting.risk_report import generate_report
from data_models.input_schema import plant_data


def run():

    from data_models.input_schema import plant_data

    features = build_features(plant_data)

    risk_output = compute_risk(features)

    loss = estimate_loss(plant_data, risk_output["failure_probability"])

    report = generate_report(plant_data, risk_output, loss)

    print(report)


if __name__ == "__main__":
    run()
def estimate_loss(data, failure_probability):

    downtime_hours = (failure_probability / 100) * 24  # simple assumption

    loss = (
        downtime_hours *
        data["capacity_mw"] *
        1000 *
        data["tariff_per_unit"]
    )

    return round(loss, 2)
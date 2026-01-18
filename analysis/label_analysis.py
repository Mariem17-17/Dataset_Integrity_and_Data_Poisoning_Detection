def analyze_label_distribution(labels, threshold):
    distribution = labels.value_counts(normalize=True)

    alerts = []
    for label, ratio in distribution.items():
        if ratio > threshold:
            alerts.append(
                f"Label imbalance detected: label {label} = {ratio:.2f}"
            )

    return alerts

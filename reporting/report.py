def generate_report(hash_value, label_alerts, outlier_count):
    print("\n DATASET SECURITY REPORT")
    print("-" * 30)
    print(f"Dataset Hash: {hash_value}")

    if label_alerts:
        print("\n !!!!!!!!! Label Distribution Alerts:")
        for alert in label_alerts:
            print(f" - {alert}")
    else:
        print("\n Label distribution looks normal.")

    if outlier_count > 0:
        print(f"\n !!!!!!!!! Detected {outlier_count} suspicious outlier samples.")
    else:
        print("\n No significant outliers detected.")

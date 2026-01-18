import pandas as pd
from config import (
    OUTLIER_ZSCORE_THRESHOLD,
    LABEL_IMBALANCE_THRESHOLD
)

from integrity.hash_check import compute_file_hash
from analysis.label_analysis import analyze_label_distribution
from analysis.outlier_detection import detect_outliers
from reporting.report import generate_report


def main():
    dataset_path = "data/dataset.csv"

    # Load dataset
    data = pd.read_csv(dataset_path)

    features = data.drop(columns=["label"])
    labels = data["label"]

    # Security checks
    dataset_hash = compute_file_hash(dataset_path)
    label_alerts = analyze_label_distribution(labels, LABEL_IMBALANCE_THRESHOLD)
    outliers = detect_outliers(features, OUTLIER_ZSCORE_THRESHOLD)

    # Report
    generate_report(
        dataset_hash,
        label_alerts,
        outlier_count=outliers.sum()
    )


if __name__ == "__main__":
    main()

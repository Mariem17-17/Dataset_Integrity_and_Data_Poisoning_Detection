import numpy as np
import pandas as pd
import random


def generate_clean_data(n_samples=200):
    """
    Generate clean training data.
    """
    data = {
        "feature1": np.random.normal(loc=0.5, scale=0.1, size=n_samples),
        "feature2": np.random.normal(loc=0.3, scale=0.05, size=n_samples),
        "feature3": np.random.normal(loc=0.2, scale=0.05, size=n_samples),
        "label": np.random.choice([0, 1], size=n_samples, p=[0.6, 0.4]),
    }
    return pd.DataFrame(data)


def inject_outlier_poisoning(df, n_poisoned=5):
    """
    Inject outlier-based poisoning samples.
    """
    poisoned = []
    for _ in range(n_poisoned):
        poisoned.append({
            "feature1": random.uniform(5, 10),
            "feature2": random.uniform(5, 10),
            "feature3": random.uniform(5, 10),
            "label": 1
        })

    poisoned_df = pd.DataFrame(poisoned)
    return pd.concat([df, poisoned_df], ignore_index=True)


def inject_label_poisoning(df, flip_ratio=0.1):
    """
    Flip labels for a subset of samples.
    """
    df_poisoned = df.copy()
    n_flip = int(len(df) * flip_ratio)

    flip_indices = np.random.choice(df.index, n_flip, replace=False)
    df_poisoned.loc[flip_indices, "label"] = 1 - df_poisoned.loc[flip_indices, "label"]

    return df_poisoned


def inject_backdoor_pattern(df, trigger_value=0.99, target_label=1, n_samples=5):
    """
    Inject a simple backdoor-like trigger pattern.
    """
    poisoned = []
    for _ in range(n_samples):
        poisoned.append({
            "feature1": trigger_value,
            "feature2": trigger_value,
            "feature3": trigger_value,
            "label": target_label
        })

    poisoned_df = pd.DataFrame(poisoned)
    return pd.concat([df, poisoned_df], ignore_index=True)


def main():
    print("Generating clean dataset")
    df = generate_clean_data()

    print("Injecting outlier poisoning")
    df = inject_outlier_poisoning(df)

    print("Injecting label poisoning")
    df = inject_label_poisoning(df)

    print("Injecting backdoor trigger patterns")
    df = inject_backdoor_pattern(df)

    df.to_csv("dataset.csv", index=False)
    print("Dataset saved as dataset.csv")


if __name__ == "__main__":
    main()

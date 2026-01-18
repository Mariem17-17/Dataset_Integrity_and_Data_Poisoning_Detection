import numpy as np
from sklearn.preprocessing import StandardScaler

def detect_outliers(features, z_threshold):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(features)

    z_scores = np.abs(scaled)
    outliers = (z_scores > z_threshold).any(axis=1)

    return outliers

import numpy as np

cat << 'EOF' > ~/TP1_OS/pine_analysis.py
import numpy as np

lengths_cm = np.array([14.2, 18.5, 12.0, 22.4, 19.8, 15.6, 25.1, 16.4])
lengths_mm = lengths_cm * 10

mean_val = np.mean(lengths_cm)
std_val = np.std(lengths_cm)
median_val = np.median(lengths_cm)
min_val = np.min(lengths_cm)
max_val = np.max(lengths_cm)

print(f"Lengths in mm: {lengths_mm}")
print(f"Mean: {mean_val:.2f} cm | Std Dev: {std_val:.2f} cm | Median: {median_val:.2f} cm")
print(f"Range: {min_val} cm to {max_val} cm")

vigorous_seedlings = lengths_cm[lengths_cm > 18.0]
print(f"Seedlings > 18 cm: {vigorous_seedlings}")

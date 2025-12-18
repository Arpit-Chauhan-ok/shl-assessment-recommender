import pandas as pd

# Load your current predictions
df = pd.read_csv("predictions.csv")

# Keep ONLY required columns
df_final = df[["query", "assessment_url"]]

# Save in required format
df_final.to_csv("predictions_submission.csv", index=False)

print("✅ predictions_submission.csv generated successfully")

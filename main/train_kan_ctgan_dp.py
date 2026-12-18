import pandas as pd
import numpy as np
from models.kan_ctgan_dp import KAN_CTGAN
import pickle
import os

# Load data:
base_dir = os.path.join(os.path.dirname(__file__), '..', 'dataset')
df = pd.read_csv(os.path.join(base_dir, 'credit_scoring_train.csv'))

print(f"{df.shape[0]} rows × {df.shape[1]} columns")
print(f"target 'Delinquent90': {df['Delinquent90'].value_counts().to_dict()}")

# Data preprocessing:
print(f"number of NaN before preprocessing: {df.isna().sum().sum()}")

if 'client_id' in df.columns:
    df = df.drop('client_id', axis=1)

numeric_cols = df.select_dtypes(include=[np.number]).columns
for col in numeric_cols:
    if df[col].isna().sum() > 0:
        median_val = df[col].median()
        df[col].fillna(median_val, inplace=True)
        print(f"Column'{col}' : NaN filled with median {median_val:.2f}")

print(f"number of NaN after preprocessing: {df.isna().sum().sum()}")
print(f"shape: {df.shape}")

discrete_columns = []


synthesizer = KAN_CTGAN(
    # KAN params:
    grid_size_gen=5,
    spline_order_gen=3,
    target_epsilon=5, # higher epsilon -> better quality, but less privacy
    
    # Architecture params:
    embedding_dim=128,
    generator_dim=(512, 512),
    discriminator_dim=(256, 256),
    
    # Training params:
    generator_lr=2e-4,
    generator_decay=1e-3,
    discriminator_lr=6e-4,
    discriminator_decay=1e-5,
    batch_size=256,
    discriminator_steps=2,
    
    # General params:
    log_frequency=True,
    verbose=True,
    epochs=400,
    pac=1, # Opacus requires pac=1
    enable_gpu=True
)

# Training:
print(f"\nTraining started:")
synthesizer.fit(df, discrete_columns)

# Results:
print(f"\nTraining finished!")
print(f"Actual epsilon: {synthesizer.actual_epsilon:.4f}")

# Synthetic data generation:
synthetic_data_kan_ctgan_dp = synthesizer.sample(len(df))

# Save:
output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, 'synthetic_output_kan_ctgan_dp_credit_scoring.csv')
synthetic_data_kan_ctgan_dp.to_csv(output_path, index=False)
print(f"\nSynthetic data saved: {output_path}")

weights_dir = os.path.join(os.path.dirname(__file__), '..', 'weights')
os.makedirs(weights_dir, exist_ok=True)
model_path = os.path.join(weights_dir, 'synthesizer_kan_ctgan_dp_credit_scoring.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(synthesizer, f)
print(f"Model saved: {model_path}")

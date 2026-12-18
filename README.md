# KAN tabular synthesis

Research on KAN-enhanced CTGAN for imbalanced tabular data, rare events, privacy and reproducible experiments.

## Origin and authorship

The legacy KAN-CTGAN-DP implementation was developed jointly by **Dmitry Karakeshishyan, Nikita Dergalov and Vokhrameev Mikhail** in the [original team repository](https://github.com/mikhailvokhrameev/KAN-CTGAN-DP). Its filtered history retains the original commit authors. Vokhrameev Mikhail continues the research independently in this repository.

The imported legacy state is marked by the `legacy-1.0` tag. The original description is preserved in [README.legacy.md](README.legacy.md); references there to datasets, notebooks, weights, images and presentations describe materials that are not included here. The original MIT license and copyright notice are in [LICENSE.legacy](LICENSE.legacy); the independent repository's license is in [LICENSE](LICENSE).

## Running the legacy code

Install the dependencies listed in `requirements.txt` in a Python environment, and supply appropriate local datasets before running the scripts in `main/`. No training datasets, pretrained models or evaluation outputs are distributed here. The legacy scripts depend on their original data paths and environment and have not been retrained as part of this transfer.

See [TRANSFER.md](TRANSFER.md) for the transfer scope, verification, limitations, and precautions for future contributions.

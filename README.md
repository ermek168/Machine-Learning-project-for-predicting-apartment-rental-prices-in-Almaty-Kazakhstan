# Almaty apartment rent estimator

Estimate monthly asking rent in tenge from eight apartment features. This student project compares five regression models on **254 listings from 22 residential complexes** in Almaty, Kazakhstan. The data captures a single day, 19 November 2026.

**Try a prediction in Kazakh** · Download [Almaty_Rent.html](Almaty_Rent.html) and open it locally in a browser. The file contains the fitted forest and runs offline. Change a field to update the price. The initial example is a 39 m², one-room apartment in Alatau with an estimate of **216,732 KZT/month**.

[Experiment notebook](notebooks/Almaty_Rent_Project.ipynb) · [Data notes](data/README.md) · [Evaluation](reports/Results.md) · [Contribution guide](CONTRIBUTING.md)

## Run the Python app

Use Python 3.11–3.14 with a virtual environment. From the project root on Windows, run these commands in PowerShell.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS or Linux, use the following commands.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The English Streamlit app trains the forest locally using the original 177 training rows. Both interfaces use the same eight features. Choose a district, enter area, room and floor counts, condition, furnishing and straight-line distance to IITU (MUIT). The district median distance is a starting value. Replace it with the apartment's distance if known.

## Results

Mean absolute error (MAE) is the average size of a prediction error in KZT per month. Smaller values indicate closer estimates. The 38-row validation set determined the selected model. The 39-row test set was evaluated after selection.

| Model | Validation MAE | Test MAE | Test RMSE | Test R² |
|:--|--:|--:|--:|--:|
| Linear regression | 117,536 | 110,436 | 172,198 | 0.674 |
| **Random forest** | **65,642** | 83,088 | 155,606 | 0.734 |
| MLP · 64 ReLU units | 89,119 | 80,123 | 140,733 | 0.782 |
| DNN · 64 and 32 ReLU units | 80,865 | **66,760** | 116,540 | 0.851 |
| Gradient boosting · additional comparison | 74,780 | 83,588 | 160,910 | 0.715 |

The random forest had the lowest validation MAE and powers both demos. The deeper neural network had the lowest test MAE on this split.

**How well does this transfer to a new complex?** All 39 test listings came from complexes represented in training. A separate five-fold evaluation held out entire complexes. Random forest MAE reached **119,540 KZT** across the 254 out-of-fold predictions. The sample covers only five districts. A single apartment can have a much larger error.

## Reproduce the analysis

After activating the environment, run the commands below. On Windows you can replace `python` with `.\.venv\Scripts\python.exe`.

```bash
python -m unittest -v
python rent_model.py
python -m jupyterlab
```

Open the notebook under `notebooks/` and run all cells. It compares the five models and writes nine figures under `almaty_rent_project_outputs/figures/`. The measured training time varies by machine. Use `python export_demo.py` to regenerate the offline page after changing the fitted forest. If you update the dataset, also review the interface limits, example, text and reference results.

## Scope and reuse

This is an educational, historical estimate of advertised prices. Actual leases, current market changes, detailed amenities and renovation quality can differ from the recorded features. See [data provenance](data/README.md) before reusing the dataset.

The [MIT license](LICENSE) covers the project's original software and accompanying software documentation. The listing-derived data, third-party materials and underlying listing content are outside that grant.

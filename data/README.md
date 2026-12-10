# Integrating neural networks with a mass balance model to estimate particulate matter infiltration factors in residential environments

This repository contains the Python scripts used for data acquisition, preprocessing, and modeling of indoor/outdoor particulate matter concentrations (PM1, PM2.5, and PM10).

## Data Availability & Restrictions

In compliance with the **PurpleAir Terms of Service** and **Data Redistribution Policy**, raw sensor data collected via the PurpleAir API cannot be hosted or redistributed in this public repository. 

To reproduce the results of this study, third-party researchers must download the dataset directly from the official PurpleAir servers using their own API credentials and the acquisition scripts provided here.

## How to Obtain the Data

Follow the steps below to retrieve the exact dataset used in this research:

### 1. Get a PurpleAir API Key
1. Create an account at the PurpleAir Developer Dashboard (https://purpleair.com).
2. Generate a new **API Read Key**. *(Note: PurpleAir provides free/discounted API points for academic research; check their Research Page (https://purpleair.com) if you need high-volume historical data).*

### 2. Configure the Environment
Clone this repository and install the required Python dependencies:

```bash
git clone https://github.com MelinaPeixoto / indoor-pm-neural networks-mass balance model.git
cd indoor-pm-neural networks-mass balance model
pip install -r requirements.txt
```

Create a `.env` file in the root directory (or set an environment variable) containing your API key:

```env
PURPLEAIR_API_KEY="YOUR_API_READ_KEY_HERE"
```

### 3. Run the Data Acquisition Script
Execute the provided download script using the exact sensor IDs, time range, and temporal resolution listed below:

* **Sensor Indices:** ` 206351, 206361, 206345, 206347, 206349, 206357]`
* **Start Date (UTC):** `2022-02-11 00:00:00`
* **End Date (UTC):** `2022-05-15 23:00:00`
* **Temporal Resolution (Average):** 60 minutes (hourly)
* **Requested Fields:** pm1.0_atm, pm2.5_atm, pm10.0_atm, temperature, humidity`

```bash
python scripts/download_purpleair_data.py
```

## Data Processing & Correction

After downloading the raw `.csv`/`.xlsx` files, run the preprocessing pipeline to apply the relative humidity and temperature corrections Wallace et al. / MDPI 2024] and prepare the datasets for modeling:

```bash
python scripts/preprocess_data.py
```

## Attribution & Citation

### PurpleAir Attribution
As required by PurpleAir's guidelines for research and derived data:
* **Data Source:** Source: PurpleAir (https://purpleair.com)
* **Derived Models/Outputs:** Powered by PurpleAir

### Citing This Work
If you use this code or methodology in your research, please cite:

```bibtex
@article{[AuthorYear],
  title={Integrating neural networks with a mass balance model to estimate particulate matter infiltration factors in residential environments},
  author={Melina B. Peixoto, Neyval C. Reis Jr, Erick G. S. Nascimento  Elisa V. Goulart, Bruno Furieri, Jane M. Santos},
  intended journal={Environmental Modelling & Software},
  year={2026},
  doi={[DOI if available]}
}
```


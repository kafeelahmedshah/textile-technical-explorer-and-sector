# Technical Textile Explorer & Selector

An interactive Streamlit web application for exploring technical textile sectors and matching common applications with suitable fabric options.

## Features

- **Four technical textile sectors:** Medical, Automotive, Sports, and Protective Wear.
- **Interactive sector guide:** Choose a sector and view its description.
- **Application selector:** Filter fabrics by typical end-use.
- **Fabric-structure filter:** Explore woven, knitted, nonwoven, coated, and multilayer options.
- **Property filter:** Narrow options by properties such as strength, absorbency, stretch, abrasion resistance, or moisture management.
- **Fabric details:** View applications, properties, functions, suitability notes, and care guidance.
- **Comparison tool:** Compare up to three fabric options in a table.
- **Quick fabric finder:** Search across all sectors by a required property.
- **Selection checklist:** Review important factors before choosing a technical textile.

## Project files

```text
technical-textile-explorer/
├── app.py
├── requirements.txt
└── README.md
```

## Run locally

1. Install Python 3.9 or later.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the Streamlit app:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository, for example `technical-textile-explorer`.
2. Upload `app.py`, `requirements.txt`, and `README.md` to the repository's root.
3. Sign in to Streamlit Community Cloud at https://share.streamlit.io/.
4. Select **Create app** and connect your GitHub account if prompted.
5. Select the repository, branch (usually `main`), and main file path `app.py`.
6. Select **Deploy**. Streamlit will install packages from `requirements.txt`.

## Technical note

The material matches are educational examples, not certified recommendations. Actual suitability depends on fibre grade, yarn and fabric construction, fabric weight, finishing, seams, product design, hazard level, test method, and applicable current standards. Verify supplier technical data and test results before using a material in a real product—especially medical and protective applications.

## Customization

Edit the `FABRICS` dictionary in `app.py` to add fabric options, applications, properties, and notes. Keep each fabric entry's fields consistent with the existing entries.

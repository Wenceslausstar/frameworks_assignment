# COVID-19 Research Paper Analysis

This is a **Streamlit app** for analyzing a dataset of COVID-19 research papers.  
The project explores publication trends, top journals, frequent words in titles, and generates visualizations such as word clouds.

---

## Dataset

The dataset (`metadata.csv`) is included in the repository in **compressed form** (`metadata.zip`) to reduce size.  
Before running the app, **extract the dataset** into the `data/` folder.

Your folder should look like this after extraction:
Framework_assignment/
├── app.py
├── framework_assignment.py
├── data/
│ ├── metadata.csv # extracted dataset
│ └── metadata.zip # compressed dataset
├── requirements.txt
├── README.md
└── .gitignore

yaml
Copy code

---

## How to Run

1. **Clone this repository:**
   ```bash
   git clone https://github.com/wenceslausstar/Framework_assignment.git
   cd Framework_assignment
   Extract the dataset:
   ```

Go to the data/ folder.

Unzip metadata.zip to get metadata.csv.

Create a virtual environment (recommended):

bash
Copy code
python -m venv venv
source venv/bin/activate # On Linux/Mac
venv\Scripts\activate # On Windows
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the Streamlit app:

bash
Copy code
streamlit run app.py
Features
Number of publications over time (bar & line charts)

Top publishing journals and sources

Word cloud of research paper titles

Frequent word analysis in titles

Notes
If you face FileNotFoundError: data/metadata.csv, make sure you have unzipped metadata.zip inside the data/ folder.

Large datasets may take time to load, so please be patient when running the analysis.

# AI-Powered Threat Detection System

This repository contains a comprehensive Jupyter Notebook that demonstrates an AI-driven approach to network threat detection. The project leverages various machine learning and deep learning models to classify network traffic as either benign or malicious, using the well-established CICIDS2017 dataset.

## 🚀 Features

- **Comprehensive Data Analysis:** In-depth exploratory data analysis (EDA) to understand the dataset's characteristics.
- **Advanced Feature Engineering:** Creation of new features to improve model performance.
- **Multiple Model Implementations:** Includes implementations of Random Forest, XGBoost, Neural Networks, and Logistic Regression.
- **Ensemble Modeling:** Combines the strengths of the top-performing models to create a more robust solution.
- **Detailed Evaluation:** Thorough evaluation of each model using various metrics, including accuracy, precision, recall, F1-score, and AUC.
- **Rich Visualizations:** A wide range of visualizations to present the data and results in an intuitive manner.

## 📊 Dataset

The project utilizes the **CICIDS2017 dataset**, a benchmark dataset for network intrusion detection research. It contains a variety of network traffic, including both benign and malicious activities. The dataset was preprocessed and cleaned to ensure data quality.

## 🏁 Getting Started

This guide will walk you through setting up the project and running the Jupyter Notebook.

### Prerequisites

Make sure you have the following installed on your system:

- [Python 3.8+](https://www.python.org/downloads/)
- [Jupyter Notebook](https://jupyter.org/install)

### Installation

1.  **Create a virtual environment (recommended):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

2.  **Install the required libraries:**

    A `requirements.txt` file is not provided, but you can install the necessary libraries using pip:

    ```bash
    pip install pandas numpy matplotlib seaborn plotly scikit-learn xgboost lightgbm tensorflow imbalanced-learn joblib
    ```

### Running the Notebook

1.  **Launch Jupyter Notebook:**

    ```bash
    jupyter notebook
    ```

2.  **Open the notebook:**

    In the Jupyter Notebook interface, navigate to the `Threat-Detection` directory and open the `threat-detection-nb.ipynb` file.

3.  **Run the cells:**

    You can run the notebook cells sequentially by clicking the "Run" button or by pressing `Shift + Enter`.

## 🤖 Methodology

The project follows a standard machine learning workflow:

1.  **Data Loading and Preprocessing:** The CICIDS2017 dataset is loaded, cleaned, and preprocessed to prepare it for model training.
2.  **Exploratory Data Analysis (EDA):** EDA is performed to gain insights into the data and identify patterns.
3.  **Feature Engineering:** New features are created from the existing data to enhance model performance.
4.  **Model Training:** Several machine learning models are trained on the preprocessed data.
5.  **Model Evaluation:** The trained models are evaluated using various metrics to assess their performance.
6.  **Ensemble Modeling:** The top-performing models are combined to create an ensemble model for improved accuracy and robustness.

## 📈 Results

The project demonstrates that machine learning models can be highly effective in detecting network threats. The Random Forest and XGBoost models, in particular, show excellent performance, with high recall and F1-scores. The ensemble model further improves upon the individual models' performance.

Here are some of the key visualizations from the project:

**Network Traffic Dataset Overview**
![Network Traffic Dataset - Comprehensive Overview](Threat-Detection/output/Network%20Traffic%20Dataset%20-%20Comprehensive%20Overview.png)

**Top 20 Feature Importance**
![Top 20 Feature Importance (Random Forest)](Threat-Detection/output/Top%2020%20Feature%20Importance%20(Random%20Forest).png)

**Confusion Matrix Analysis**
![Confusion Matrix Analysis - Top Model](Threat-Detection/output/Confusion%20Matrix%20Analysis%20-%20Top%20Model.png)

## 🤝 Contributing

Contributions are welcome! If you have any suggestions or improvements, please feel free to open an issue or submit a pull request.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
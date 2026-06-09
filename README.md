# An Intelligent Transportation System for Traffic Congestion Analysis and Adaptive Signal Control Using Auckland SCATS Data

## Project Overview

Urban traffic congestion continues to be a major challenge for modern cities, affecting travel efficiency, public transport reliability, and overall transportation network performance. This project develops an Intelligent Transportation System (ITS) framework that integrates transportation analytics, machine learning, and traffic simulation to investigate congestion patterns and evaluate adaptive traffic signal control strategies.

The project utilises Auckland Transport datasets, including Sydney Coordinated Adaptive Traffic System (SCATS) traffic detector data and bus operational performance data. Traffic and public transport datasets are analysed, integrated, and used to develop predictive and simulation-based traffic management solutions.

---

## Objectives

* Analyse traffic patterns using SCATS traffic detector data.
* Evaluate bus operational performance and lateness trends.
* Integrate traffic and public transport datasets.
* Develop a machine learning model for bus lateness prediction.
* Simulate traffic signal control strategies using SUMO.
* Compare Fixed-Time, Adaptive, and RL-Inspired traffic signal control approaches.

---

## Methodology

### 1. Traffic Analytics

* Traffic data preprocessing
* Directional traffic aggregation
* Congestion analysis
* Peak and off-peak traffic evaluation

### 2. Bus Operational Analysis

* Runtime analysis
* Dwell time analysis
* Bus lateness analysis
* Route-level performance assessment

### 3. Traffic-Bus Data Integration

Traffic and bus operational datasets were merged to create a unified transportation analytics dataset suitable for machine learning applications.

### 4. Machine Learning

An XGBoost regression model was developed to predict bus lateness using traffic and operational transport features.

### 5. Traffic Simulation

SUMO (Simulation of Urban MObility) was used to evaluate:

* Fixed-Time Signal Control
* Adaptive Signal Control
* Reinforcement-Learning-Inspired Signal Control

---

## Results

## Project Visualisations

### Traffic Analytics

![Traffic Analytics](figures/1.%20Hourly_Traffic_Pattern.png)

### XGBoost Feature Importance

![Feature Importance](figures/10.%20Feature_Importance_Analysis.png)

### SUMO Simulation Network

![SUMO Network](figures/11.%20sumo_network.png)

### Machine Learning Performance

| Metric                    | Value          |
| ------------------------- | -------------- |
| Mean Absolute Error (MAE) | 128.49 seconds |
| R² Score                  | 0.437          |

### SUMO Simulation Results

| Strategy            | Average Queue Length (Vehicles) |
| ------------------- | ------------------------------- |
| Fixed-Time Control  | 44.42                           |
| Adaptive Control    | 10.75                           |
| RL-Inspired Control | 21.75                           |

The adaptive controller achieved the best performance by significantly reducing average queue lengths within the simulated intersection environment.


### Folder Description

#### data/

Contains sample datasets and dataset documentation.

#### figures/

Contains visualisations generated throughout the project.

#### notebooks/

Contains Jupyter notebooks covering:

* Traffic analytics
* Bus operational analysis
* Data integration
* Machine learning
* SUMO evaluation

#### results/

Contains model evaluation metrics and simulation outputs.

#### sumo_simulation/

Contains SUMO network files, route definitions, simulation scripts, and output summaries.

#### report/

Contains the final project report.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* XGBoost
* SUMO
* TraCI
* Jupyter Notebook

---

## Dataset Information

The datasets used in this project were obtained from Auckland Transport for academic research purposes.

Due to data ownership and licensing considerations, the original datasets are not included in this repository. Sample datasets are provided to demonstrate the project workflow and dataset structure.

---

## Author

Jonathan Joel Saldanha

Auckland, New Zealand

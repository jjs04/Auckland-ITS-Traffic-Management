# Notebooks

This directory contains the Jupyter notebooks used throughout the development of the Intelligent Transportation System (ITS) framework.

## Notebook Overview

### 01_scats_data_exploration.ipynb
Exploration and preprocessing of Auckland Transport SCATS traffic detector data. Includes data cleaning, timestamp processing, and initial traffic data understanding.

### 02_scats_traffic_modeling.ipynb
Traffic feature engineering and traffic flow modelling. Includes directional traffic aggregation, peak/off-peak identification, and congestion-related feature creation.

### 03_scats_congestion_analysis.ipynb
Traffic analytics and congestion pattern analysis. Includes visualisation of traffic volumes, directional demand, and congestion trends.

### 04_bus_operational_analysis.ipynb
Analysis of bus operational performance using bus travel time statistics. Includes runtime analysis, lateness analysis, and route-level performance evaluation.

### 05_traffic_bus_integration.ipynb
Integration of traffic and public transport datasets to create a unified transportation analytics dataset for machine learning.

### 06_xgboost_modeling.ipynb
Development and evaluation of an XGBoost model for predicting bus lateness using integrated traffic and operational transport features.

### 07_sumo_evaluation.ipynb
Evaluation of fixed-time, adaptive, and reinforcement-learning-inspired traffic signal control strategies using SUMO simulation outputs.

## Workflow

SCATS Data Exploration
→ Traffic Feature Engineering
→ Congestion Analysis
→ Bus Operational Analysis
→ Traffic-Bus Integration
→ XGBoost Prediction
→ SUMO Evaluation

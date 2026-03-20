"""
Data preprocessing module for fraud detection system.
Handles scaling, train-test splitting, and feature engineering.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import os


def load_data(filepath):
    """
    Load credit card fraud dataset from CSV.
    
    Parameters:
    -----------
    filepath : str
        Path to the CSV file
    
    Returns:
    --------
    df : pandas.DataFrame
        Loaded dataset
    """
    df = pd.read_csv(filepath)
    return df


def handle_missing_values(df, strategy='drop'):
    """
    Handle missing values in the dataset.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Input dataset
    strategy : str
        Strategy for handling missing values ('drop' or 'mean')
    
    Returns:
    --------
    df : pandas.DataFrame
        Dataset with missing values handled
    """
    if strategy == 'drop':
        df = df.dropna()
    elif strategy == 'mean':
        df = df.fillna(df.mean(numeric_only=True))
    
    return df


def scale_features(X_train, X_test, features_to_scale=['Amount', 'Time']):
    """
    Scale specified features using StandardScaler.
    Fit scaler on training data only to prevent data leakage.
    
    Parameters:
    -----------
    X_train : pandas.DataFrame
        Training features
    X_test : pandas.DataFrame
        Test features
    features_to_scale : list
        Columns to scale (default: Amount and Time)
    
    Returns:
    --------
    X_train_scaled : pandas.DataFrame
        Scaled training features
    X_test_scaled : pandas.DataFrame
        Scaled test features
    scaler : StandardScaler
        Fitted scaler object
    """
    scaler = StandardScaler()
    
    # Fit on training data only
    X_train_scaled = X_train.copy()
    X_test_scaled = X_test.copy()
    
    X_train_scaled[features_to_scale] = scaler.fit_transform(X_train[features_to_scale])
    X_test_scaled[features_to_scale] = scaler.transform(X_test[features_to_scale])
    
    return X_train_scaled, X_test_scaled, scaler


def train_test_split_stratified(df, test_size=0.2, random_state=42):
    """
    Perform stratified train-test split to preserve class distribution.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Input dataset
    test_size : float
        Proportion of test set (default: 0.2)
    random_state : int
        Random seed for reproducibility
    
    Returns:
    --------
    X_train, X_test, y_train, y_test : pandas.DataFrame, pandas.DataFrame, pandas.Series, pandas.Series
        Stratified train-test split
    """
    # Separate features and target
    X = df.drop('Class', axis=1)
    y = df['Class']
    
    # Stratified split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=test_size, 
        random_state=random_state,
        stratify=y
    )
    
    return X_train, X_test, y_train, y_test


def preprocess_pipeline(filepath, test_size=0.2, random_state=42):
    """
    Complete preprocessing pipeline.
    
    Parameters:
    -----------
    filepath : str
        Path to raw data CSV
    test_size : float
        Proportion of test set
    random_state : int
        Random seed for reproducibility
    
    Returns:
    --------
    X_train_scaled, X_test_scaled, y_train, y_test : tuple
        Preprocessed training and test sets
    """
    # Load data
    df = load_data(filepath)
    
    # Handle missing values
    df = handle_missing_values(df)
    
    # Stratified train-test split
    X_train, X_test, y_train, y_test = train_test_split_stratified(
        df, test_size=test_size, random_state=random_state
    )
    
    # Scale features
    X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)
    
    return X_train_scaled, X_test_scaled, y_train, y_test

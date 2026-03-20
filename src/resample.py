"""
Resampling module for handling class imbalance.
Implements SMOTE oversampling on training data only.
"""

import pandas as pd
import numpy as np
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline


def apply_smote(X_train, y_train, random_state=42, k_neighbors=5):
    """
    Apply SMOTE (Synthetic Minority Over-Sampling Technique) to training data.
    Must be applied AFTER train-test split to prevent data leakage.
    
    Parameters:
    -----------
    X_train : pandas.DataFrame
        Training features
    y_train : pandas.Series
        Training target
    random_state : int
        Random seed for reproducibility
    k_neighbors : int
        Number of nearest neighbors to use for SMOTE
    
    Returns:
    --------
    X_train_resampled : pandas.DataFrame
        Resampled training features
    y_train_resampled : pandas.Series
        Resampled training target
    """
    smote = SMOTE(
        random_state=random_state,
        k_neighbors=k_neighbors
    )
    
    X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)
    
    # Convert back to DataFrame to preserve column names
    X_train_resampled = pd.DataFrame(
        X_train_resampled, 
        columns=X_train.columns
    )
    y_train_resampled = pd.Series(y_train_resampled, name='Class')
    
    return X_train_resampled, y_train_resampled


def check_class_distribution(y_train, y_train_resampled):
    """
    Compare class distribution before and after SMOTE.
    
    Parameters:
    -----------
    y_train : pandas.Series
        Original training target
    y_train_resampled : pandas.Series
        Resampled training target
    
    Returns:
    --------
    comparison : dict
        Dictionary containing class distributions
    """
    original = y_train.value_counts()
    resampled = y_train_resampled.value_counts()
    
    comparison = {
        'original': original,
        'resampled': resampled,
        'original_ratio': original[1] / original[0],
        'resampled_ratio': resampled[1] / resampled[0]
    }
    
    return comparison


def resampling_pipeline(X_train, y_train, random_state=42):
    """
    Complete resampling pipeline.
    
    Parameters:
    -----------
    X_train : pandas.DataFrame
        Training features
    y_train : pandas.Series
        Training target
    random_state : int
        Random seed
    
    Returns:
    --------
    X_train_resampled, y_train_resampled : tuple
        Resampled training data
    """
    X_train_resampled, y_train_resampled = apply_smote(
        X_train, y_train, random_state=random_state
    )
    
    return X_train_resampled, y_train_resampled

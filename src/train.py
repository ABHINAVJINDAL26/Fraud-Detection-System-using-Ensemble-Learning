"""
Model training module for fraud detection.
Trains and compares Random Forest and XGBoost classifiers.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import cross_val_score
import joblib
import os


class FraudDetectionModel:
    """Base class for fraud detection models."""
    
    def __init__(self, model_name):
        self.model_name = model_name
        self.model = None
        self.feature_names = None
    
    def train(self, X_train, y_train):
        """Train the model."""
        raise NotImplementedError
    
    def predict(self, X):
        """Make predictions."""
        return self.model.predict(X)
    
    def predict_proba(self, X):
        """Get prediction probabilities."""
        return self.model.predict_proba(X)


class RandomForestModel(FraudDetectionModel):
    """Random Forest classifier for fraud detection."""
    
    def __init__(self, n_estimators=100, random_state=42, n_jobs=-1):
        super().__init__('Random Forest')
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            random_state=random_state,
            n_jobs=n_jobs,
            class_weight='balanced'
        )
    
    def train(self, X_train, y_train):
        """Train Random Forest."""
        self.feature_names = X_train.columns.tolist()
        self.model.fit(X_train, y_train)
        return self


class XGBoostModel(FraudDetectionModel):
    """XGBoost classifier for fraud detection."""
    
    def __init__(self, learning_rate=0.1, max_depth=6, random_state=42, n_jobs=-1):
        super().__init__('XGBoost')
        self.model = XGBClassifier(
            learning_rate=learning_rate,
            max_depth=max_depth,
            random_state=random_state,
            n_jobs=n_jobs,
            scale_pos_weight=1,  # Will be adjusted based on class imbalance
            eval_metric='aucpr'
        )
    
    def train(self, X_train, y_train):
        """Train XGBoost."""
        self.feature_names = X_train.columns.tolist()
        
        # Calculate scale_pos_weight (ratio of negative to positive samples)
        neg, pos = np.bincount(y_train)
        scale_pos_weight = neg / pos
        self.model.set_params(scale_pos_weight=scale_pos_weight)
        
        self.model.fit(X_train, y_train, verbose=False)
        return self


def train_models(X_train, y_train, X_val=None, y_val=None):
    """
    Train both Random Forest and XGBoost models.
    
    Parameters:
    -----------
    X_train : pandas.DataFrame
        Training features
    y_train : pandas.Series
        Training target
    X_val : pandas.DataFrame, optional
        Validation features for early stopping
    y_val : pandas.Series, optional
        Validation target for early stopping
    
    Returns:
    --------
    models : dict
        Dictionary containing trained models
    """
    models = {}
    
    # Train Random Forest
    print("Training Random Forest...")
    rf_model = RandomForestModel(n_estimators=100)
    rf_model.train(X_train, y_train)
    models['Random Forest'] = rf_model
    print("✓ Random Forest trained")
    
    # Train XGBoost
    print("Training XGBoost...")
    xgb_model = XGBoostModel(learning_rate=0.1, max_depth=6)
    xgb_model.train(X_train, y_train)
    models['XGBoost'] = xgb_model
    print("✓ XGBoost trained")
    
    return models


def cross_validate_model(model, X, y, cv=5):
    """
    Perform k-fold cross-validation.
    
    Parameters:
    -----------
    model : FraudDetectionModel
        Model to validate
    X : pandas.DataFrame
        Features
    y : pandas.Series
        Target
    cv : int
        Number of folds
    
    Returns:
    --------
    scores : ndarray
        Cross-validation scores
    """
    scores = cross_val_score(
        model.model, X, y, 
        cv=cv, 
        scoring='f1'
    )
    return scores


def save_model(model, filepath):
    """
    Save trained model to disk.
    
    Parameters:
    -----------
    model : FraudDetectionModel
        Model to save
    filepath : str
        Path where to save the model
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    joblib.dump(model.model, filepath)
    print(f"Model saved to {filepath}")


def load_model(filepath):
    """
    Load trained model from disk.
    
    Parameters:
    -----------
    filepath : str
        Path to saved model
    
    Returns:
    --------
    model : sklearn/xgboost model
        Loaded model
    """
    model = joblib.load(filepath)
    return model

"""
Model explainability module using SHAP.
Provides feature importance analysis and prediction explanations.
"""

import numpy as np
import pandas as pd
import shap
import matplotlib.pyplot as plt


class SHAPExplainer:
    """SHAP-based explainability for tree models."""
    
    def __init__(self, model, X_train, model_type='xgboost'):
        """
        Initialize SHAP explainer.
        
        Parameters:
        -----------
        model : xgboost/sklearn model
            Trained tree-based model
        X_train : pandas.DataFrame
            Training data for creating summary plots
        model_type : str
            Type of model ('xgboost' or 'tree')
        """
        self.model = model
        self.X_train = X_train
        self.model_type = model_type
        
        # Create SHAP explainer
        if model_type == 'xgboost':
            self.explainer = shap.TreeExplainer(model)
        else:
            self.explainer = shap.TreeExplainer(model)
    
    def get_shap_values(self, X):
        """
        Calculate SHAP values for samples.
        
        Parameters:
        -----------
        X : pandas.DataFrame
            Input features
        
        Returns:
        --------
        shap_values : ndarray
            SHAP values for each feature
        """
        shap_values = self.explainer.shap_values(X)
        
        # Handle multi-class output
        if isinstance(shap_values, list):
            shap_values = shap_values[1]  # Get SHAP values for positive class
        
        return shap_values
    
    def get_feature_importance(self, X, top_n=10):
        """
        Get feature importance based on mean absolute SHAP values.
        
        Parameters:
        -----------
        X : pandas.DataFrame
            Input features
        top_n : int
            Number of top features to return
        
        Returns:
        --------
        importance : pandas.DataFrame
            Feature importance sorted by SHAP impact
        """
        shap_values = self.get_shap_values(X)
        
        # Calculate mean absolute SHAP values
        mean_abs_shap = np.abs(shap_values).mean(axis=0)
        
        importance = pd.DataFrame({
            'Feature': self.X_train.columns,
            'SHAP_Importance': mean_abs_shap
        }).sort_values('SHAP_Importance', ascending=False)
        
        return importance.head(top_n)
    
    def plot_summary_plot(self, X, plot_type='bar', figsize=(10, 6)):
        """
        Create SHAP summary plot.
        
        Parameters:
        -----------
        X : pandas.DataFrame
            Input features
        plot_type : str
            Type of summary plot ('bar' or 'beeswarm')
        figsize : tuple
            Figure size
        """
        shap_values = self.get_shap_values(X)
        
        plt.figure(figsize=figsize)
        
        if plot_type == 'bar':
            shap.summary_plot(
                shap_values, X, 
                plot_type='bar',
                show=False
            )
        else:
            shap.summary_plot(
                shap_values, X,
                show=False
            )
        
        plt.tight_layout()
        return plt
    
    def plot_force_plot(self, X, sample_index=0, figsize=(14, 4)):
        """
        Create SHAP force plot for a single prediction.
        
        Parameters:
        -----------
        X : pandas.DataFrame
            Input features
        sample_index : int
            Index of sample to explain
        figsize : tuple
            Figure size
        
        Returns:
        --------
        fig : matplotlib.figure.Figure
            Force plot figure
        """
        shap_values = self.get_shap_values(X)
        
        explanation = shap.Explanation(
            values=shap_values[sample_index],
            base_values=self.explainer.expected_value,
            data=X.iloc[sample_index].values,
            feature_names=X.columns.tolist()
        )
        
        return shap.plots.waterfall(explanation)
    
    def plot_dependence_plot(self, X, feature_name, figsize=(10, 6)):
        """
        Create SHAP dependence plot for a feature.
        
        Parameters:
        -----------
        X : pandas.DataFrame
            Input features
        feature_name : str
            Feature to analyze
        figsize : tuple
            Figure size
        """
        shap_values = self.get_shap_values(X)
        
        plt.figure(figsize=figsize)
        shap.dependence_plot(
            feature_name, shap_values, X,
            show=False
        )
        plt.tight_layout()
        return plt


def explain_model_predictions(explainer, X_test, top_n_features=5):
    """
    Generate comprehensive model explanations.
    
    Parameters:
    -----------
    explainer : SHAPExplainer
        SHAP explainer instance
    X_test : pandas.DataFrame
        Test set features
    top_n_features : int
        Number of top features to display
    
    Returns:
    --------
    explanation : dict
        Model explanation results
    """
    print(f"\n{'='*60}")
    print("MODEL EXPLAINABILITY ANALYSIS (SHAP)")
    print(f"{'='*60}\n")
    
    # Feature importance
    importance = explainer.get_feature_importance(X_test, top_n=top_n_features)
    print(f"Top {top_n_features} Most Important Features:")
    print(importance.to_string(index=False))
    
    explanation = {
        'feature_importance': importance,
        'shap_values': explainer.get_shap_values(X_test)
    }
    
    return explanation

"""
Model evaluation module for fraud detection.
Computes metrics, threshold analysis, and ROC/PR curves.
"""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, roc_curve, precision_recall_curve, confusion_matrix,
    classification_report, auc
)
import matplotlib.pyplot as plt
import seaborn as sns


class ModelEvaluator:
    """Comprehensive model evaluation class."""
    
    def __init__(self, model, X_test, y_test):
        self.model = model
        self.X_test = X_test
        self.y_test = y_test
        self.y_pred = None
        self.y_pred_proba = None
        self.metrics = {}
    
    def get_predictions(self, threshold=0.5):
        """
        Get predictions with specified threshold.
        
        Parameters:
        -----------
        threshold : float
            Probability threshold for positive class
        
        Returns:
        --------
        y_pred : ndarray
            Binary predictions
        """
        self.y_pred_proba = self.model.predict_proba(self.X_test)[:, 1]
        self.y_pred = (self.y_pred_proba >= threshold).astype(int)
        return self.y_pred
    
    def compute_metrics(self, threshold=0.5, average='binary'):
        """
        Compute evaluation metrics.
        
        Parameters:
        -----------
        threshold : float
            Probability threshold
        average : str
            Averaging method for multi-class
        
        Returns:
        --------
        metrics : dict
            Dictionary of computed metrics
        """
        y_pred = self.get_predictions(threshold)
        
        self.metrics = {
            'accuracy': accuracy_score(self.y_test, y_pred),
            'precision': precision_score(self.y_test, y_pred, zero_division=0),
            'recall': recall_score(self.y_test, y_pred, zero_division=0),
            'f1': f1_score(self.y_test, y_pred, zero_division=0),
            'roc_auc': roc_auc_score(self.y_test, self.y_pred_proba),
            'confusion_matrix': confusion_matrix(self.y_test, y_pred)
        }
        
        return self.metrics
    
    def print_metrics(self, threshold=0.5):
        """Print formatted metrics."""
        self.compute_metrics(threshold)
        
        print(f"\n{'='*50}")
        print(f"Evaluation Metrics (Threshold: {threshold})")
        print(f"{'='*50}")
        print(f"Accuracy:  {self.metrics['accuracy']:.4f}")
        print(f"Precision: {self.metrics['precision']:.4f}")
        print(f"Recall:    {self.metrics['recall']:.4f}")
        print(f"F1-Score:  {self.metrics['f1']:.4f}")
        print(f"ROC-AUC:   {self.metrics['roc_auc']:.4f}")
        print(f"{'='*50}\n")
        
        print("Confusion Matrix:")
        print(self.metrics['confusion_matrix'])
        print("\nClassification Report:")
        print(classification_report(self.y_test, self.y_pred))
    
    def find_optimal_threshold(self, metric='f1'):
        """
        Find optimal threshold based on specified metric.
        
        Parameters:
        -----------
        metric : str
            Metric to optimize ('f1', 'precision', 'recall', etc.)
        
        Returns:
        --------
        optimal_threshold : float
            Optimal threshold value
        best_metric_value : float
            Best metric value achieved
        """
        thresholds = np.arange(0.1, 1.0, 0.01)
        metric_values = []
        
        for threshold in thresholds:
            y_pred = self.get_predictions(threshold)
            
            if metric == 'f1':
                value = f1_score(self.y_test, y_pred, zero_division=0)
            elif metric == 'precision':
                value = precision_score(self.y_test, y_pred, zero_division=0)
            elif metric == 'recall':
                value = recall_score(self.y_test, y_pred, zero_division=0)
            
            metric_values.append(value)
        
        optimal_idx = np.argmax(metric_values)
        optimal_threshold = thresholds[optimal_idx]
        best_metric_value = metric_values[optimal_idx]
        
        return optimal_threshold, best_metric_value
    
    def plot_roc_curve(self, figsize=(8, 6)):
        """Plot ROC curve."""
        if self.y_pred_proba is None:
            self.y_pred_proba = self.model.predict_proba(self.X_test)[:, 1]
        
        fpr, tpr, _ = roc_curve(self.y_test, self.y_pred_proba)
        roc_auc = auc(fpr, tpr)
        
        plt.figure(figsize=figsize)
        plt.plot(fpr, tpr, label=f'ROC Curve (AUC = {roc_auc:.4f})', linewidth=2)
        plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier')
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('ROC Curve')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        
        return plt
    
    def plot_precision_recall_curve(self, figsize=(8, 6)):
        """Plot Precision-Recall curve."""
        if self.y_pred_proba is None:
            self.y_pred_proba = self.model.predict_proba(self.X_test)[:, 1]
        
        precision, recall, _ = precision_recall_curve(self.y_test, self.y_pred_proba)
        pr_auc = auc(recall, precision)
        
        plt.figure(figsize=figsize)
        plt.plot(recall, precision, label=f'PR Curve (AUC = {pr_auc:.4f})', linewidth=2)
        plt.xlabel('Recall')
        plt.ylabel('Precision')
        plt.title('Precision-Recall Curve')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        
        return plt
    
    def plot_confusion_matrix(self, threshold=0.5, figsize=(8, 6)):
        """Plot confusion matrix heatmap."""
        cm = self.compute_metrics(threshold)['confusion_matrix']
        
        plt.figure(figsize=figsize)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False)
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        plt.title(f'Confusion Matrix (Threshold: {threshold})')
        plt.tight_layout()
        
        return plt


def evaluate_models(models, X_test, y_test):
    """
    Evaluate all trained models.
    
    Parameters:
    -----------
    models : dict
        Dictionary of trained models
    X_test : pandas.DataFrame
        Test features
    y_test : pandas.Series
        Test target
    
    Returns:
    --------
    results : dict
        Evaluation results for all models
    """
    results = {}
    
    for model_name, model in models.items():
        print(f"\n{'='*50}")
        print(f"Evaluating {model_name}")
        print(f"{'='*50}")
        
        evaluator = ModelEvaluator(model, X_test, y_test)
        evaluator.print_metrics(threshold=0.5)
        
        results[model_name] = {
            'evaluator': evaluator,
            'metrics': evaluator.metrics
        }
    
    return results

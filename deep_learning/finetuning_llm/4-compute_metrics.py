#!/usr/bin/env python3
"""Evaluation metrics for the emotion classifier."""
import numpy as np
import sklearn.metrics


def compute_metrics(predictions):
    """Compute accuracy, precision, recall and F1 from model output.

    Args:
        predictions: a transformers.EvalPrediction object carrying
            logits ('predictions') and true labels ('label_ids').

    Returns:
        A dictionary with accuracy, precision, recall and f1 scores
        (weighted averages to account for class imbalance).
    """
    # logits -> predicted class indices
    logits = predictions.predictions
    labels = predictions.label_ids
    preds = np.argmax(logits, axis=-1)

    # weighted averages: the dataset is clearly imbalanced
    return {
        'accuracy': float(sklearn.metrics.accuracy_score(labels, preds)),
        'precision': float(sklearn.metrics.precision_score(
            labels, preds, average='weighted', zero_division=0)),
        'recall': float(sklearn.metrics.recall_score(
            labels, preds, average='weighted', zero_division=0)),
        'f1': float(sklearn.metrics.f1_score(
            labels, preds, average='weighted', zero_division=0)),
    }

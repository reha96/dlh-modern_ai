#!/usr/bin/env python3
"""Training arguments for the emotion classifier fine-tuning."""
import transformers


def configure_training_args(output_dir, epochs, per_device_train_batch_size,
                            per_device_eval_batch_size, learning_rate,
                            weight_decay, metric_for_best_model, seed):
    """Configure the hyperparameters and strategies for training.

    Args:
        output_dir: directory to save checkpoints and logs.
        epochs: number of training epochs.
        per_device_train_batch_size: training batch size per device.
        per_device_eval_batch_size: evaluation batch size per device.
        learning_rate: learning rate for the optimizer.
        weight_decay: weight decay for regularization.
        metric_for_best_model: metric that decides the best checkpoint.
        seed: random seed for reproducibility.

    Returns:
        A transformers.TrainingArguments object ready for training.
    """
    training_args = transformers.TrainingArguments(
        output_dir=output_dir,
        num_train_epochs=epochs,
        per_device_train_batch_size=per_device_train_batch_size,
        per_device_eval_batch_size=per_device_eval_batch_size,
        learning_rate=learning_rate,
        weight_decay=weight_decay,
        metric_for_best_model=metric_for_best_model,
        seed=seed,
        # evaluate and checkpoint at the end of every epoch
        eval_strategy="epoch",
        save_strategy="epoch",
        # keep the best checkpoint, higher metric = better
        load_best_model_at_end=True,
        greater_is_better=True,
        # the trained model must be pushable to the Hub
        push_to_hub=True,
        report_to=['tensorboard', 'wandb'],
        disable_tqdm=True,
        do_eval=True,
    )
    return training_args

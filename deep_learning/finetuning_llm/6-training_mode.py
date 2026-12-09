#!/usr/bin/env python3
"""Fine-tune a classifier with the Hugging Face Trainer."""
import transformers


def train_model(model, training_args, train_dataset, eval_dataset,
                test_dataset, tokenizer, data_collator, compute_metrics,
                model_save_name):
    """Train, evaluate and save the emotion classifier.

    Args:
        model: pre-trained model to fine-tune.
        training_args: TrainingArguments with hyperparameters and
            strategies.
        train_dataset: tokenized training dataset.
        eval_dataset: tokenized validation dataset.
        test_dataset: tokenized test dataset.
        tokenizer: tokenizer used for preprocessing.
        data_collator: data collator for dynamic padding.
        compute_metrics: function computing metrics from predictions.
        model_save_name: directory to save the trained model and
            tokenizer.

    Returns:
        (trainer, train_results, test_results): the Trainer instance,
        the training output and the test-set evaluation dict.
    """
    # one Trainer wires model, data, collator and metrics together
    trainer = transformers.Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        processing_class=tokenizer,
        data_collator=data_collator,
        compute_metrics=compute_metrics,
    )

    # fine-tune, checkpointing the best model per the chosen metric
    train_results = trainer.train()

    # save the trained model and tokenizer for later inference
    trainer.save_model(model_save_name)

    # final evaluation on the held-out test split
    test_results = trainer.evaluate(eval_dataset=test_dataset)
    return trainer, train_results, test_results

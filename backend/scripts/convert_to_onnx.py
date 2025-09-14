from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

MODEL_ID = "sshleifer/distilbart-cnn-12-6"

print("Loading model and tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_ID)

text = "Hugging Face Transformers makes it easy to convert models to ONNX."
inputs = tokenizer(text, return_tensors="pt", max_length=1024, truncation=True)

print("Exporting to ONNX...")
torch.onnx.export(
    model,
    (inputs["input_ids"], inputs["attention_mask"]),
    "onnx/model.onnx",
    input_names=["input_ids", "attention_mask"],
    output_names=["logits"],
    dynamic_axes={
        "input_ids": {0: "batch", 1: "sequence"},
        "attention_mask": {0: "batch", 1: "sequence"},
        "logits": {0: "batch", 1: "sequence"},
    },
    opset_version=17,
)

print("Model exported to onnx/model.onnx")

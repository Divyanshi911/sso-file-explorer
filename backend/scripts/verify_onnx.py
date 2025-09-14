import onnxruntime as ort
from transformers import BartTokenizer

# Path to your ONNX model
onnx_model_path = "onnx/model.onnx"

# Load tokenizer
tokenizer = BartTokenizer.from_pretrained("facebook/bart-base")

# Example input text
text = "The quick brown fox jumps over the lazy dog."

# Tokenize with both input_ids and attention_mask
inputs = tokenizer(text, return_tensors="pt")

onnx_inputs = {
    "input_ids": inputs["input_ids"].numpy(),
    "attention_mask": inputs["attention_mask"].numpy()
}

# Run ONNX model
session = ort.InferenceSession(onnx_model_path)
outputs = session.run(None, onnx_inputs)

print("ONNX model ran successfully! ✅")
print("Output shape:", [o.shape for o in outputs])

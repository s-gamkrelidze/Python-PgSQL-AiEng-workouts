from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

tokenizer = AutoTokenizer.from_pretrained("gpt2")



MODEL_NAME = "gpt2"

# Select device
device = torch.device("xpu")
                    #   if torch.xpu.is_available() else "cpu")
print(f"Using device: {device}")

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model = model.to(device)
model.eval()

# Input
sentence = "I like machine learning because"

inputs = tokenizer(sentence, return_tensors="pt")
inputs = {key: value.to(device) for key, value in inputs.items()}

# Inference
with torch.inference_mode():
    output = model.generate(
        **inputs,
        max_new_tokens=30,
        do_sample=True,
        temperature=0.7
    )

print(tokenizer.decode(output[0], skip_special_tokens=True))



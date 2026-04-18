from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

MODEL_NAME = "facebook/mbart-large-50-many-to-many-mmt"

# Load tokenizer & model
tokenizer = MBart50TokenizerFast.from_pretrained(MODEL_NAME)
model = MBartForConditionalGeneration.from_pretrained(MODEL_NAME)

# Set source language
tokenizer.src_lang = "mr_IN"

# Marathi input (intentionally wrong)
text = "मी शाळा जात"

inputs = tokenizer(text, return_tensors="pt")

# FORCE OUTPUT LANGUAGE TO MARATHI
forced_bos_token_id = tokenizer.lang_code_to_id["mr_IN"]

outputs = model.generate(
    **inputs,
    forced_bos_token_id=forced_bos_token_id,
    max_length=50
)

output_text = tokenizer.decode(outputs[0], skip_special_tokens=True)

print("Input :", text)
print("Output:", output_text)

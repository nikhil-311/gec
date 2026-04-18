from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

MODEL_DIR = "transformer/model"

tokenizer = MBart50TokenizerFast.from_pretrained(MODEL_DIR)
tokenizer.src_lang = "mr_IN"
tokenizer.tgt_lang = "mr_IN"

model = MBartForConditionalGeneration.from_pretrained(MODEL_DIR)

# Test sentence with grammar error
text = "तो गावातील लोकांना मदत कर"

inputs = tokenizer(text, return_tensors="pt")

output = model.generate(
    **inputs,
    forced_bos_token_id=tokenizer.lang_code_to_id["mr_IN"],
    max_length=64
)

print("Input :", text)
print("Output:", tokenizer.decode(output[0], skip_special_tokens=True))

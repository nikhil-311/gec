from fastapi import FastAPI
from pydantic import BaseModel
from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

from utils.sentence_splitter import split_sentences
from hybrid.merge_engine import hybrid_correct

# -------------------------------------------------
# App initialization
# -------------------------------------------------
app = FastAPI(title="GEC-Native : Hybrid Marathi Grammar Correction")

MODEL_DIR = "transformer/model"

# Load tokenizer & model once
tokenizer = MBart50TokenizerFast.from_pretrained(MODEL_DIR)
tokenizer.src_lang = "mr_IN"
tokenizer.tgt_lang = "mr_IN"

model = MBartForConditionalGeneration.from_pretrained(MODEL_DIR)

# -------------------------------------------------
# Request schema
# -------------------------------------------------
class TextRequest(BaseModel):
    text: str

# -------------------------------------------------
# Routes
# -------------------------------------------------
@app.get("/")
def root():
    return {"message": "GEC-Native Hybrid API is running"}

@app.post("/correct")
def correct_text(request: TextRequest):

    sentences = split_sentences(request.text)

    final_sentences = []
    error_report = []

    for sent in sentences:
        # -------- Transformer correction --------
        inputs = tokenizer(sent, return_tensors="pt")

        output = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.lang_code_to_id["mr_IN"],
            max_length=64
        )

        transformer_output = tokenizer.decode(
            output[0], skip_special_tokens=True
        )

        # -------- Hybrid correction --------
        corrected_sentence, applied_rules, source = hybrid_correct(
            sent, transformer_output
        )

        final_sentences.append(corrected_sentence)

        # -------- Error explanation --------
        for rule in applied_rules:
            error_report.append({
                "sentence": sent,
                "error_word": rule["incorrect"],
                "corrected_word": rule["correct"],
                "grammar_rule": rule["rule"],
                "source": source
            })

    return {
        "input_text": request.text,
        "corrected_text": " ".join(final_sentences),
        "errors": error_report
    }

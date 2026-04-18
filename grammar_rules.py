from rule_based.rule_engine import apply_rules

def subject_preserved(original: str, corrected: str):
    o_words = original.split()
    return not o_words or o_words[0] in corrected.split()

def hybrid_correct(original: str, transformer_output: str):
    # If transformer changes subject/meaning → fallback to rules
    if not subject_preserved(original, transformer_output):
        corrected, applied = apply_rules(original)
        source = "rule-based"
    else:
            # accept transformer, but still explain using rules
        # Apply rules ON transformer output
        corrected, applied = apply_rules(transformer_output)
        source = "transformer + rule-based"


    return corrected, applied, source

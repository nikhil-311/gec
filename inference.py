import re
from rule_based.grammar_rules import MarathiGrammarRules

rules = MarathiGrammarRules()

# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------

def is_plural_subject(sentence: str):
    for w in rules.plural_markers:
        if w in sentence:
            return True
    return False


def is_feminine_subject(sentence: str):
    feminine_pronouns = ["ती", "तिने", "मुलगी", "महिला"]
    return any(p in sentence for p in feminine_pronouns)


# ---------------------------------------------------------
# MAIN RULE ENGINE
# ---------------------------------------------------------

def apply_rules(sentence: str):
    """
    Apply Marathi grammar rules (pattern-based, unseen-safe)
    Returns:
        corrected_sentence, list_of_applied_rules
    """

    corrected = sentence.strip()
    applied = []

    words = corrected.split()

    # =====================================================
    # 1️⃣ AUXILIARY VERB MISSING (चालू काळ)
    # =====================================================
    # Example: वाटत → वाटत आहे
    if re.search(r'(त|त आहे)$', corrected) and not corrected.endswith("आहे"):
        corrected += " आहे"
        applied.append({
            "incorrect": "∅",
            "correct": "आहे",
            "rule": "Auxiliary Verb Missing"
        })

    # =====================================================
    # 2️⃣ SUBJECT–VERB NUMBER AGREEMENT (वचन)
    # =====================================================
    # Example: मुले जातो → मुले जातात
    if is_plural_subject(corrected):
        for i, w in enumerate(words):
            if w.endswith("तो"):
                words[i] = w[:-2] + "तात"
                corrected = " ".join(words)
                applied.append({
                    "incorrect": w,
                    "correct": words[i],
                    "rule": "Subject–Verb Number Agreement"
                })
                break

    # =====================================================
    # 3️⃣ SUBJECT–VERB GENDER AGREEMENT (लिंग)
    # =====================================================
    # Example: ती गेला → ती गेली
    gender_map = {
        "गेला": "गेली",
        "आला": "आली",
        "केला": "केली",
        "झाला": "झाली"
    }

    if is_feminine_subject(corrected):
        for i, w in enumerate(words):
            if w in gender_map:
                words[i] = gender_map[w]
                corrected = " ".join(words)
                applied.append({
                    "incorrect": w,
                    "correct": words[i],
                    "rule": "Gender Agreement Error"
                })
                break

    # =====================================================
    # 4️⃣ CONTINUOUS TENSE NORMALIZATION
    # =====================================================
    # Example: करतो आहे → करत आहे
    for wrong, right in rules.continuous_corrections.items():
        if wrong in corrected:
            corrected = corrected.replace(wrong, right)
            applied.append({
                "incorrect": wrong,
                "correct": right,
                "rule": "Continuous Tense Formation Error"
            })

    # =====================================================
    # 5️⃣ LOCATION POSTPOSITION (विभक्ती)
    # =====================================================
    # Example: ऑफिस काम → ऑफिसमध्ये काम
    for loc, post in rules.location_words.items():
        pattern = rf'\b{loc}\b'
        if re.search(pattern, corrected) and post not in corrected:
            corrected = re.sub(pattern, post, corrected, count=1)
            applied.append({
                "incorrect": loc,
                "correct": post,
                "rule": "Postposition (Location) Error"
            })
            break

    # =====================================================
    # 6️⃣ SPECIAL LOCATION CASES
    # =====================================================
    if "घर" in corrected and "घरी" not in corrected:
        corrected = corrected.replace("घर", "घरी", 1)
        applied.append({
            "incorrect": "घर",
            "correct": "घरी",
            "rule": "Special Location Case"
        })

    # =====================================================
    # 7️⃣ DOUBLE POSTPOSITION REMOVAL
    # =====================================================
    # Example: ला ला → ला
    for pattern, repl, msg in rules.double_postposition_patterns:
        if re.search(pattern, corrected):
            corrected = re.sub(pattern, repl, corrected)
            applied.append({
                "incorrect": "दुहेरी विभक्ती",
                "correct": repl,
                "rule": "Double Postposition Error"
            })

    # =====================================================
    # 8️⃣ WORD ORDER (S–O–V)
    # =====================================================
    # Example: तो खातो सफरचंद → तो सफरचंद खातो
    for rule in rules.word_order_patterns:
        if re.search(rule["pattern"], corrected):
            applied.append({
                "incorrect": "शब्दक्रम",
                "correct": "S–O–V क्रम",
                "rule": rule["error_type"]
            })
            break

    # =====================================================
    # 9️⃣ BASIC SPELLING NORMALIZATION
    # =====================================================
    for wrong, right in rules.spelling_corrections.items():
        if wrong in corrected:
            corrected = corrected.replace(wrong, right)
            applied.append({
                "incorrect": wrong,
                "correct": right,
                "rule": "Spelling Normalization"
            })

    return corrected, applied

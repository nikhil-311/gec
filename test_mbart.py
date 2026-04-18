class MarathiGrammarRules:
    def __init__(self):
        self.plural_markers = [
            "मुले", "विद्यार्थी", "लोक", "ते", "त्या", "आम्ही", "तुम्ही"
        ]

        self.location_words = {
            "शाळा": "शाळेत",
            "ऑफिस": "ऑफिसमध्ये",
            "गाव": "गावात",
            "घर": "घरी"
        }

        self.double_postposition_patterns = [
            (r'ला\s+ला', 'ला', ''),
            (r'ने\s+ने', 'ने', ''),
            (r'मध्ये\s+मध्ये', 'मध्ये', '')
        ]

        self.continuous_corrections = {
            "करतो आहे": "करत आहे",
            "जातो आहे": "जात आहे"
        }

        self.word_order_patterns = []

        self.spelling_corrections = {}

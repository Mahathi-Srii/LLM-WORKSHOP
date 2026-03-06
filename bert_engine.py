from transformers import pipeline


class BERTScamDetector:

    def __init__(self):
        print("Loading BERT scam model...")

        self.classifier = pipeline(
            "text-classification",
            model="mrm8488/bert-tiny-finetuned-sms-spam-detection"
        )

        print("BERT model loaded.")

    def analyze(self, message: str):

        result = self.classifier(message)[0]

        label = result["label"]
        confidence = result["score"]

        if label.lower() == "spam":
            score = int(confidence * 100)
        else:
            score = int((1 - confidence) * 100)

        flags = []

        text = message.lower()

        if "otp" in text:
            flags.append("OTP request")

        if "bank" in text:
            flags.append("bank related message")

        if "lottery" in text:
            flags.append("lottery scam")

        return {
            "score": score,
            "flags": flags,
            "category": "phishing" if score > 50 else "safe",
            "explanation": "BERT model detected scam patterns in this message.",
            "safe_response": "Do not share OTP, bank details, or personal information."
        }
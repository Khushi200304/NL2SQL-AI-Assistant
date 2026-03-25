from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch


class InsightGenerator:

    def __init__(self):
        print("Loading Insight Model...")
        self.model_name = "google/flan-t5-small"

        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)

        print("Insight model loaded!")

    def generate_insight(self, user_query, sql_result):

        prompt = f"""
You are a business analyst.

User asked: {user_query}

SQL result:
{sql_result}

Explain this result in simple business language.
"""

        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True)
        outputs = self.model.generate(**inputs, max_length=150)

        explanation = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        return explanation
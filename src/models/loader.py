"""Model loading utilities for Hugging Face transformers."""
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch


def load_model(model_name="gpt2"):
    device = "cuda" if torch.cuda.is_available() else "cpu"

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(model_name).to(device)

    model.eval()

    return model, tokenizer, device


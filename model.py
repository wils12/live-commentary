import os
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Choose model variant based on environment variables and token availability
MODEL_VARIANT = os.getenv("MODEL_VARIANT", "quantized")
HF_TOKEN = os.getenv("HF_TOKEN")
_dtype = torch.float32

# Default fallback open-source model
_fallback_model = "facebook/opt-125m"

if MODEL_VARIANT == "full":
    _model_name = "Qwen/Qwen2.5-Coder-3B"
else:
    _model_name = "Qwen/Qwen2-0.5B-int8"

try:
    _tokenizer = AutoTokenizer.from_pretrained(_model_name, trust_remote_code=True, token=HF_TOKEN)
    _model = AutoModelForCausalLM.from_pretrained(_model_name, torch_dtype=_dtype, trust_remote_code=True, token=HF_TOKEN)
except Exception as e:
    print(f"[model] Failed to load {_model_name}: {e}. Falling back to {_fallback_model}.")
    _model_name = _fallback_model
    _tokenizer = AutoTokenizer.from_pretrained(_model_name)
    _model = AutoModelForCausalLM.from_pretrained(_model_name)

model = _model


def generate_commentary(text: str, max_new_tokens: int = 30) -> str:
    """Generate a short enthusiastic commentary from raw transcript text.
    This is a placeholder using a small GPT‑2 model. In production you would replace
    this with a fine‑tuned LLM that has been trained on live‑event data.
    """
    # Prepare the prompt – we prepend a simple instruction
    prompt = f"Transcript: {text}\nCommentary:"  
    inputs = _tokenizer(prompt, return_tensors="pt")
    # Generate with low temperature for deterministic output
    output = _model.generate(**inputs, max_new_tokens=max_new_tokens, temperature=0.7, do_sample=True, eos_token_id=_tokenizer.eos_token_id)
    # Decode and strip the original prompt
    result = _tokenizer.decode(output[0], skip_special_tokens=True)
    # Keep only the generated part after the "Commentary:" marker
    if "Commentary:" in result:
        result = result.split("Commentary:", 1)[1].strip()
    return result

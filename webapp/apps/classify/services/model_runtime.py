# Later we'll load TorchScript here. For now, return placeholders.
def predict_pil_image(pil_image):
    # TODO: replace with real model call
    return {"label": "not_configured", "confidence": 0.00, "model_version": "stub"}
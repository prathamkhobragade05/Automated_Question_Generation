
from huggingface_hub import hf_hub_download

print("Downloading T5 model weights...")

file_path = hf_hub_download(
    repo_id="valhalla/t5-small-qg-hl",
    filename="pytorch_model.bin"
)

print("\nDownload completed!")
print("Model file:", file_path)

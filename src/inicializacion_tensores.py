import torch

print("VERIFICACIÓN DE ENTORNO PYTORCH")

print(f"Versión de PyTorch: {torch.__version__}")

matriz_ceros = torch.zeros(3, 3)

print("\nTensor de Ceros (3x3):")

print(matriz_ceros)
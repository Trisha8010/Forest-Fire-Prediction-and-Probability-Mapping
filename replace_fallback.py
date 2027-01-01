import os

src_dir = r"d:\desktop\PROJECTS\FOREST-FIRE-PREDICTION (3)\FOREST-FIRE-PREDICTION\fireguard-ai\src"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    # Fix the fallback for empty string in Vite Env
    content = content.replace('(import.meta.env.VITE_API_URL || "http://localhost:4000")', '(import.meta.env.VITE_API_URL ?? "http://localhost:4000")')
    content = content.replace('${import.meta.env.VITE_API_URL || "http://localhost:4000"}', '${import.meta.env.VITE_API_URL ?? "http://localhost:4000"}')
    content = content.replace('(import.meta.env.VITE_MODEL_URL || "http://localhost:5000")', '(import.meta.env.VITE_MODEL_URL ?? "http://localhost:5000")')
    content = content.replace('${import.meta.env.VITE_MODEL_URL || "http://localhost:5000"}', '${import.meta.env.VITE_MODEL_URL ?? "http://localhost:5000"}')
    content = content.replace('import.meta.env.VITE_AUTH_API_URL || "http://localhost:4000"', 'import.meta.env.VITE_AUTH_API_URL ?? "http://localhost:4000"')
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")

for root, _, files in os.walk(src_dir):
    for file in files:
        if file.endswith(('.js', '.jsx')):
            process_file(os.path.join(root, file))

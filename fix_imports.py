import os

root_dir = "."

for subdir, _, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".py"):
            path = os.path.join(subdir, file)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                new_content = content.replace("import app_config", "import app_config")
                if new_content != content:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(new_content)
                    print(f"✅ Fixed: {path}")
            except Exception as e:
                print(f"⚠️ Skipped {path} ({e})")

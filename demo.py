import os
import tempfile
from multimodal_text import make_multimodal_text, MultimodalText


def run_demo():
    print("=" * 60)
    print("        MULTIMODAL TEXT PROCESSING SYSTEM DEMO")
    print("=" * 60)

    # Setup temporary directory and sample files for demonstration
    with tempfile.TemporaryDirectory() as temp_dir:
        file1 = os.path.join(temp_dir, "sun.jpg")
        file2 = os.path.join(temp_dir, "beach.png")

        # Write dummy binary content
        with open(file1, "wb") as f:
            f.write(b"\xFF\xD8\xFF" * 1000)  # ~3000 bytes
        with open(file2, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n" * 2000)  # ~16000 bytes

        # Scenario 1: Basic text with multiple media files
        print("\n--- Scenario 1: Function Usage with Valid Images ---")
        text1 = "Vacation Memories"
        paths1 = [file1, file2]
        result1 = make_multimodal_text(text1, paths1)
        print(f"Input Text: '{text1}'")
        print(f"Input Paths: {paths1}")
        print("Output Payload:")
        import json
        print(json.dumps(result1, indent=2))

        # Scenario 2: Text without media attachments
        print("\n--- Scenario 2: Function Usage with No Images ---")
        text2 = "Hello World"
        result2 = make_multimodal_text(text2, [])
        print(f"Output Payload:")
        print(json.dumps(result2, indent=2))

        # Scenario 3: Graceful error handling for missing files
        print("\n--- Scenario 3: Graceful Handling of Missing File ---")
        missing_file = os.path.join(temp_dir, "missing_photo.jpg")
        text3 = "Checking missing attachment handling"
        result3 = make_multimodal_text(text3, [file1, missing_file])
        print(f"Output Payload (skips missing file):")
        print(json.dumps(result3, indent=2))

        # Scenario 4: Object-Oriented Class Usage (JSON & HTML rendering)
        print("\n--- Scenario 4: Class-based MultimodalText Usage ---")
        mm = MultimodalText("Sunset on the beach")
        mm.add_file(file1)
        mm.add_file(file2)

        print("\n[JSON Output]:")
        print(mm.to_json())

        print("\n[HTML Output]:")
        print(mm.to_html())

    print("\n" + "=" * 60)
    print("Demo completed successfully.")
    print("=" * 60)


if __name__ == "__main__":
    run_demo()

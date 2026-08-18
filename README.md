# MultimodalText Task Solution

A Python module for creating and managing multimodal messages that combine text content with image/media file metadata (file path, original base name, and file size in bytes).

## Features

- **Core Function (`make_multimodal_text`)**: Accepts a text string and a list of file paths, returning a structured payload dictionary containing text and file metadata.
- **Robust Error Handling**: Handles non-existent or unreadable file paths gracefully using standard library `OSError` handling and logging warnings without crashing.
- **Class-Based Interface (`MultimodalText`)**: Object-oriented API allowing programmatic attachment addition, dictionary extraction, JSON formatting, and HTML snippet rendering.
- **Pure Standard Library**: Zero external dependencies; built using Python's built-in `os` and `json` modules.

## Data Structure Specification

```json
{
  "text": "Look at this photo",
  "files": [
    {
      "path": "images/dog.jpg",
      "orig_name": "dog.jpg",
      "size": 15342
    }
  ]
}
```

## Quick Start & Usage Examples

### Functional Approach

```python
from multimodal_text import make_multimodal_text

# Text with images
message = make_multimodal_text("Check out these photos", ["photos/sun.jpg", "photos/beach.png"])
print(message)

# Text without images
text_only = make_multimodal_text("Hello World", [])
print(text_only)
```

### Class-Based Approach

```python
from multimodal_text import MultimodalText

mm = MultimodalText("Check out my post")
mm.add_file("photos/nature.jpg")

# Export to JSON
print(mm.to_json(indent=2))

# Export to HTML
print(mm.to_html())
```

## Running Tests

Run the test suite using standard `unittest`:

```bash
python -m unittest test_multimodal_text.py -v
```

## Running the Demo

Run the interactive demo script to observe function and class behavior across different scenarios:

```bash
python demo.py
```

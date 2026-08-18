import os
import json


def make_multimodal_text(text, file_paths):
    """
    Create a multimodal message as a dictionary containing text content and 
    image file metadata.

    Args:
        text (str): The text content of the message.
        file_paths (list of str): List of file paths to images/media to include.

    Returns:
        dict: A dictionary with keys "text" and "files".
            - "text": input text string.
            - "files": list of dicts, each with keys "path", "orig_name", and "size".

    Examples:
        >>> make_multimodal_text("Hello", [])
        {'text': 'Hello', 'files': []}
    """
    # Initialize the result structure with text and empty files list
    message = {
        "text": text,
        "files": []
    }

    # Process each provided file path
    if file_paths:
        for path in file_paths:
            try:
                # Extract original base filename (e.g. 'images/cat.png' -> 'cat.png')
                orig_name = os.path.basename(path)
                # Retrieve file size in bytes
                size = os.path.getsize(path)

                # Append file metadata dictionary to the files list
                message["files"].append({
                    "path": path,
                    "orig_name": orig_name,
                    "size": size
                })
            except OSError:
                # Handle inaccessible or missing files gracefully
                print(f"Warning: could not access file '{path}'. Skipping.")

    return message


class MultimodalText:
    """
    Class-based representation of a multimodal message containing text and 
    media attachments.
    """

    def __init__(self, text="", file_paths=None):
        """
        Initialize a MultimodalText object.

        Args:
            text (str): Initial text for the message.
            file_paths (list of str, optional): Initial list of file paths.
        """
        self.text = text
        self.file_paths = list(file_paths) if file_paths else []

    def add_file(self, file_path):
        """Add a single file path to the multimodal message."""
        self.file_paths.append(file_path)

    def to_dict(self):
        """
        Convert the multimodal text instance into a structured dictionary.

        Returns:
            dict: Multimodal payload with text and metadata of attached files.
        """
        return make_multimodal_text(self.text, self.file_paths)

    def to_json(self, indent=2):
        """
        Export the multimodal message as a formatted JSON string.

        Args:
            indent (int): Indentation level for JSON formatting.

        Returns:
            str: JSON-formatted string.
        """
        return json.dumps(self.to_dict(), indent=indent)

    def to_html(self):
        """
        Export the multimodal message as an HTML snippet.

        Returns:
            str: HTML representation of text and attached media files.
        """
        payload = self.to_dict()
        html_lines = [f"<div class=\"multimodal-message\">", f"  <p class=\"message-text\">{payload['text']}</p>"]
        
        if payload["files"]:
            html_lines.append("  <ul class=\"message-files\">")
            for f in payload["files"]:
                html_lines.append(
                    f"    <li><a href=\"{f['path']}\">{f['orig_name']}</a> ({f['size']} bytes)</li>"
                )
            html_lines.append("  </ul>")
        
        html_lines.append("</div>")
        return "\n".join(html_lines)


if __name__ == "__main__":
    # Standard standalone function test execution
    demo_msg = make_multimodal_text(
        "Check out these images:", 
        ["photos/sun.jpg", "photos/beach.jpg"]
    )
    print("Functional payload:")
    print(demo_msg)

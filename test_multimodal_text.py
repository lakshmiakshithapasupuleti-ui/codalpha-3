import os
import sys
import io
import tempfile
import unittest

from multimodal_text import make_multimodal_text, MultimodalText


class TestMultimodalText(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for test files
        self.temp_dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        # Clean up temporary directory after tests
        self.temp_dir.cleanup()

    def _create_temp_file(self, filename, content_size_bytes):
        file_path = os.path.join(self.temp_dir.name, filename)
        with open(file_path, 'wb') as f:
            f.write(b'x' * content_size_bytes)
        return file_path

    def test_no_images(self):
        """Test 1: Empty file_paths list should return files as empty list."""
        result = make_multimodal_text("Hello World", [])
        expected = {"text": "Hello World", "files": []}
        self.assertEqual(result, expected)

    def test_single_image(self):
        """Test 2: Single valid image file should return correct metadata."""
        cat_path = self._create_temp_file("cat.png", 1024)
        result = make_multimodal_text("Cute cat", [cat_path])
        
        self.assertEqual(result["text"], "Cute cat")
        self.assertEqual(len(result["files"]), 1)
        self.assertEqual(result["files"][0]["path"], cat_path)
        self.assertEqual(result["files"][0]["orig_name"], "cat.png")
        self.assertEqual(result["files"][0]["size"], 1024)

    def test_multiple_images(self):
        """Test 3: Multiple valid image files should return metadata for all."""
        a_path = self._create_temp_file("a.jpg", 2000)
        b_path = self._create_temp_file("b.jpg", 3000)
        
        result = make_multimodal_text("Two pics", [a_path, b_path])
        
        self.assertEqual(result["text"], "Two pics")
        self.assertEqual(len(result["files"]), 2)
        
        self.assertEqual(result["files"][0]["path"], a_path)
        self.assertEqual(result["files"][0]["orig_name"], "a.jpg")
        self.assertEqual(result["files"][0]["size"], 2000)
        
        self.assertEqual(result["files"][1]["path"], b_path)
        self.assertEqual(result["files"][1]["orig_name"], "b.jpg")
        self.assertEqual(result["files"][1]["size"], 3000)

    def test_invalid_file_path(self):
        """Test 4: Invalid file path should trigger a warning and skip the missing file."""
        missing_path = os.path.join(self.temp_dir.name, "missing.jpg")
        
        # Capture stdout to verify warning message printout
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        try:
            result = make_multimodal_text("Oops", [missing_path])
        finally:
            sys.stdout = sys.__stdout__

        self.assertEqual(result, {"text": "Oops", "files": []})
        self.assertIn("Warning: could not access file", captured_output.getvalue())

    def test_mixed_valid_and_invalid_files(self):
        """Test processing a mixture of existing and non-existing files."""
        valid_path = self._create_temp_file("valid.png", 512)
        invalid_path = os.path.join(self.temp_dir.name, "non_existent.png")
        
        result = make_multimodal_text("Mixed files", [valid_path, invalid_path])
        
        self.assertEqual(result["text"], "Mixed files")
        self.assertEqual(len(result["files"]), 1)
        self.assertEqual(result["files"][0]["orig_name"], "valid.png")

    def test_multimodal_text_class(self):
        """Test 5: MultimodalText class methods (to_dict, to_json, to_html)."""
        dog_path = self._create_temp_file("dog.jpg", 4096)
        
        mm_text = MultimodalText("Look at my dog")
        mm_text.add_file(dog_path)
        
        # to_dict
        payload = mm_text.to_dict()
        self.assertEqual(payload["text"], "Look at my dog")
        self.assertEqual(len(payload["files"]), 1)
        self.assertEqual(payload["files"][0]["size"], 4096)
        
        # to_json
        json_output = mm_text.to_json()
        self.assertIn('"text": "Look at my dog"', json_output)
        self.assertIn('"orig_name": "dog.jpg"', json_output)

        # to_html
        html_output = mm_text.to_html()
        self.assertIn('<p class="message-text">Look at my dog</p>', html_output)
        self.assertIn('dog.jpg</a> (4096 bytes)', html_output)


if __name__ == "__main__":
    unittest.main()

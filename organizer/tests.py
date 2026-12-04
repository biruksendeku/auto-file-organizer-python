import tempfile
from pathlib import Path

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings

from .utils import generate_unique_suffix, get_directory_tree, get_extension


class UploadTests(TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.uploads_root = Path(self.temp_directory.name) / 'uploads'
        self.settings_override = override_settings(
            UPLOADS_ROOT=self.uploads_root,
            MAX_FILE_SIZE=100 * 1024 * 1024,
        )
        self.settings_override.enable()

    def tearDown(self):
        self.settings_override.disable()
        self.temp_directory.cleanup()

    def test_organize_page_is_available(self):
        response = self.client.get('/organize')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Upload')

    def test_uploads_api_returns_directory_tree(self):
        response = self.client.get('/api/uploads')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['name'], 'uploads')
        self.assertIsInstance(response.json()['children'], list)

    def test_upload_requires_a_file_extension(self):
        uploaded = SimpleUploadedFile('README', b'content')
        response = self.client.post('/organize', {'file': uploaded})
        self.assertEqual(response.status_code, 400)

    def test_upload_saves_by_extension_and_redirects(self):
        uploaded = SimpleUploadedFile(
            'document.pdf',
            b'%PDF-content',
            content_type='application/pdf',
        )
        response = self.client.post('/organize', {'file': uploaded})
        self.assertRedirects(response, '/results', fetch_redirect_response=False)
        saved_files = list((self.uploads_root / 'pdf').iterdir())
        self.assertEqual(len(saved_files), 1)
        self.assertEqual(saved_files[0].read_bytes(), b'%PDF-content')

    def test_upload_helpers(self):
        self.assertEqual(get_extension('document.pdf'), 'pdf')
        self.assertEqual(get_extension('README'), '')
        self.assertRegex(
            generate_unique_suffix('file', 'example.pdf'),
            r'^file-\d+\.pdf$',
        )
        self.assertEqual(
            get_directory_tree(self.uploads_root),
            {'name': 'uploads', 'type': 'directory', 'children': []},
        )

# Create your tests here.

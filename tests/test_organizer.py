import sys
import os
import unittest
import tempfile
import shutil
import json
from io import StringIO

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import get_category, create_folders, load_config
from organizer import FileOrganizer

class TestOrganizer(unittest.TestCase):

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.config = {
            "categories": {
                "Images": [".jpg", ".png"],
                "PDFs": [".pdf"],
                "Others": []
            },
            "category_names": ["Images", "PDFs", "Others"]
        }
        
    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_get_category_valid(self):
        self.assertEqual(get_category('.jpg', self.config), 'Images')
        self.assertEqual(get_category('.pdf', self.config), 'PDFs')
        
    def test_get_category_invalid(self):
        self.assertEqual(get_category('.xyz', self.config), 'Others')

    def test_create_folders(self):
        create_folders(self.test_dir, self.config)
        for category in self.config['category_names']:
            folder_path = os.path.join(self.test_dir, category)
            self.assertTrue(os.path.exists(folder_path))
            self.assertTrue(os.path.isdir(folder_path))

    def test_organization_and_duplicate_handling(self):
        # Create some dummy files
        open(os.path.join(self.test_dir, 'image.jpg'), 'w').close()
        open(os.path.join(self.test_dir, 'doc.pdf'), 'w').close()
        open(os.path.join(self.test_dir, 'random.xyz'), 'w').close()
        
        # Pre-create a duplicate to test duplicate handling
        os.makedirs(os.path.join(self.test_dir, 'Images'))
        open(os.path.join(self.test_dir, 'Images', 'image.jpg'), 'w').close()
        
        organizer = FileOrganizer(self.test_dir, self.config, dry_run=False)
        
        # Suppress stdout to keep tests clean
        captured_output = StringIO()
        sys.stdout = captured_output
        organizer.organize()
        sys.stdout = sys.__stdout__
        
        # Verify files were moved
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, 'Images', 'image_1.jpg')))
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, 'PDFs', 'doc.pdf')))
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, 'Others', 'random.xyz')))
        
        # Check summary
        self.assertEqual(organizer.stats['Total'], 3)
        self.assertEqual(organizer.stats['Categories']['Images'], 1)
        self.assertEqual(organizer.stats['Categories']['PDFs'], 1)

if __name__ == '__main__':
    unittest.main()

# test_adminpanel.py
"""
Tests for admin-panel module.
"""

import unittest
from adminpanel import admin-panel

class Testadmin-panel(unittest.TestCase):
    """Test cases for admin-panel class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = admin-panel()
        self.assertIsInstance(instance, admin-panel)
        
    def test_run_method(self):
        """Test the run method."""
        instance = admin-panel()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

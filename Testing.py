import unittest
from email_validator import is_valid_email


class TestEmailValidator(unittest.TestCase):

    # Test 1
    def test_valid_email(self):
        self.assertTrue(is_valid_email("user@gmail.com"))

    # Test 2
    def test_email_number(self):
        self.assertTrue(is_valid_email("user123@gmail.com"))

    # Test 3
    def test_email_dot(self):
        self.assertTrue(is_valid_email("user.name@gmail.com"))

    # Test 4
    def test_dot_endname(self):
        self.assertFalse(is_valid_email("user.name.@gmail.com"))

    # Test 5
    def test_email_empty(self):
        self.assertFalse(is_valid_email(" "))

    # Test 6
    def test_missing_at(self):
        self.assertFalse(is_valid_email("user_gmail.com"))

    # Test 7
    def test_missing_username(self):
        self.assertFalse(is_valid_email("@gmail.com"))

    # Test 8
    def test_multiple_at(self):
        self.assertFalse(is_valid_email("user@@name@gmail.com"))

    # Test 9
    def test_email_space(self):
        self.assertFalse(is_valid_email("user   name@gmail.com"))


if __name__ == "__main__":
    unittest.main()

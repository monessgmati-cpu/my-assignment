import unittest
from email_validator import is_valid_email


class 
TestEmailValidator(unittest.TestCase):

      # Test 1
      def test_valid_email(self):

        self.assertTrue
        (

            is_valid_email("user@gmail.com")
        )


        # Test 2

        def test_email_number(self):

            self.assertTrue 
        (
            is_valid_email("user123@gmail.com")
        )

        # Test 3

        def test_email_dot(self):

            self.assertTrue
        (
            is_valid_email("user.name@gmail.com")

        )


        # TEST 4
         def test_dot_endname (self):

            self.assertfalse
        (
            is_valid_email("user.name.@gmail.com")

        )

        # Test 5

        def test_email_empty(self):

            self.assertfalse
        (
            is_valid_email(" ")
        )

        # Test 6

        def test_missing_at(self):

            self.asserfalse
        (
            is_valid_email("user_gmail.com")
        )

        # Test 7

        def test_missing_username(self):
            self.assertfalse
            (
                is_valid_email("@gamil.com")
            )

        #TEST 8       
 7

        def test_multple_at(self):
            self.assertfalse
            (
                is_valid_email("user@@name@gmail.com")
            )

        # TEST 9

            def test_email_space(self):
                self.asserfalse
                (
                    is_valid_email("user   name@gmail.com")
                )
if __name__ == "__main__":

    unittest.main()
import unittest

from nexa_shell_echo import echo_message


class EchoMessageTests(unittest.TestCase):
    def test_echoes_plain_message(self):
        self.assertEqual(echo_message("Nexa review"), "Nexa review")

    def test_echoes_message_with_spaces(self):
        self.assertEqual(echo_message("local review fixture"), "local review fixture")


if __name__ == "__main__":
    unittest.main()

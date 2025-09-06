import unittest
from unittest.mock import patch, call
from word_game import run_game

class TestWordGame(unittest.TestCase):

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['quick', 'fox', 'brown', 'dog', 'jump', 'jumping', 'lazily', 'over'])
    def test_invalid_verb_prompts_again(self, mock_input, mock_print):
        run_game()

        expected_calls = [
            call("Your verb must end with 'ing'. Please try again."),
            call("One quick day, I decided to visit the fox."),
            call("The weather was brown and I couldn't wait to see the dog."),
            call("While jumping, I accidentally dropped my lazily!"),
            call("Luckily, a over guide helped me find it.")
        ]

        # We can't guarantee the order of the error message vs the story, so we check for the error call separately.
        mock_print.assert_any_call("Your verb must end with 'ing'. Please try again.")

        story_calls = [
            call("One quick day, I decided to visit the fox."),
            call("The weather was brown and I couldn't wait to see the dog."),
            call("While jumping, I accidentally dropped my lazily!"),
            call("Luckily, a over guide helped me find it.")
        ]
        mock_print.assert_has_calls(story_calls, any_order=False)

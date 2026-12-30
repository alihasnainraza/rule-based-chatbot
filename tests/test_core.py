import unittest

from rule_based_chatbot.core import respond


class TestRespond(unittest.TestCase):
    def test_greeting(self):
        result = respond("Hello!")
        self.assertEqual(result.intent, "greeting")
        self.assertTrue(result.matched)

    def test_who_is_ali(self):
        result = respond("Who is Ali?")
        self.assertEqual(result.intent, "who_is_ali")
        self.assertIn("University of Southern Punjab", result.reply)

    def test_university(self):
        self.assertEqual(
            respond("Which university does he study at?").intent,
            "university")

    def test_semester(self):
        result = respond("Which semester is Ali in?")
        self.assertEqual(result.intent, "semester")
        self.assertIn("3rd semester", result.reply)

    def test_projects(self):
        result = respond("What projects has he built?")
        self.assertEqual(result.intent, "projects")
        self.assertIn("GitHub", result.reply)

    def test_github_link(self):
        result = respond("Where is his GitHub?")
        self.assertEqual(result.intent, "github")
        self.assertIn("github.com/alihasnainraza", result.reply)

    def test_what_is_ai(self):
        self.assertEqual(respond("What is AI?").intent, "what_is_ai")

    def test_machine_learning_beats_generic_ai(self):
        # The longer, more specific match must win.
        result = respond("What is machine learning in AI?")
        self.assertEqual(result.intent, "machine_learning")

    def test_honest_about_being_rule_based(self):
        result = respond("Are you an LLM?")
        self.assertEqual(result.intent, "how_do_you_work")
        self.assertIn("not an LLM", result.reply)

    def test_case_insensitive(self):
        self.assertEqual(respond("WHO IS ALI").intent, "who_is_ali")

    def test_fallback_for_unknown_topic(self):
        result = respond("Can you book me a flight to Dubai?")
        self.assertEqual(result.intent, "fallback")
        self.assertFalse(result.matched)

    def test_help(self):
        self.assertEqual(respond("help").intent, "help")

    def test_bye(self):
        self.assertEqual(respond("Allah Hafiz").intent, "bye")

    def test_empty_message_raises(self):
        with self.assertRaises(ValueError):
            respond("   ")


if __name__ == "__main__":
    unittest.main()

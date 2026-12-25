import unittest

from replies import REPLIES

# https://developers.line.biz/en/reference/messaging-api/
MAX_MESSAGES = 5
MAX_BUTTONS = 13
MAX_LABEL = 20


def buttons():
    for text, messages in REPLIES.items():
        for message in messages:
            if message.quick_reply:
                yield text, message.quick_reply.items


class RepliesTest(unittest.TestCase):
    def test_every_button_leads_to_a_reply(self):
        for text, items in buttons():
            for item in items:
                self.assertIn(item.action.text, REPLIES, f"button shown after {text!r}")

    def test_replies_stay_within_line_limits(self):
        for text, messages in REPLIES.items():
            self.assertTrue(1 <= len(messages) <= MAX_MESSAGES, text)
        for text, items in buttons():
            self.assertLessEqual(len(items), MAX_BUTTONS, text)
            for item in items:
                self.assertLessEqual(
                    len(item.action.label), MAX_LABEL, item.action.label
                )


if __name__ == "__main__":
    unittest.main()

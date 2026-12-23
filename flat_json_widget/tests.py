from django.test import TestCase

from flat_json_widget.widgets import FlatJsonWidget


class TestFlatJsonWidget(TestCase):
    def test_render(self):
        widget = FlatJsonWidget()
        html = widget.render(name="content", value=None)
        self.assertIn("flat-json-original-textarea", html)
        self.assertIn("flat-json-textarea", html)
        self.assertIn("icon-addlink.svg", html)
        self.assertIn("icon-changelink.svg", html)

    def test_render_json_object(self):
        widget = FlatJsonWidget()
        html = widget.render(name="content", value='{"first_key": "first_val"}')
        self.assertIn("flat-json-original-textarea", html)
        self.assertIn("flat-json-textarea", html)
        self.assertIn("initJsonKeyValueWidget('content')", html)

    def test_render_non_object_json_values(self):
        widget = FlatJsonWidget()
        for value in (
            '"simple string"',
            '["first", "second"]',
            "42",
            "true",
            "null",
            "invalid JSON",
        ):
            with self.subTest(value=value):
                html = widget.render(name="content", value=value)
                self.assertIn('name="content"', html)
                self.assertNotIn("flat-json-original-textarea", html)
                self.assertNotIn("flat-json-textarea", html)
                self.assertNotIn("initJsonKeyValueWidget", html)

    def test_render_simple_string(self):
        widget = FlatJsonWidget()
        html = widget.render(name="content", value='"simple string"')
        self.assertIn("&quot;simple string&quot;", html)

    def test_media(self):
        widget = FlatJsonWidget()
        html = widget.media.render()
        expected_list = [
            "/static/flat-json-widget/css/flat-json-widget.css",
            "/static/flat-json-widget/js/lib/underscore-umd-min.js",
            "/static/flat-json-widget/js/flat-json-widget.js",
        ]
        for expected in expected_list:
            self.assertIn(expected, html)

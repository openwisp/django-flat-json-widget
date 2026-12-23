import json

from django import forms
from django.contrib.admin.widgets import AdminTextareaWidget
from django.template.loader import get_template
from django.utils.safestring import mark_safe


class FlatJsonWidget(AdminTextareaWidget):
    """Flat JSON Key/Value widget"""

    @property
    def media(self):
        internal_js = ["lib/underscore-umd-min.js", "flat-json-widget.js"]
        js = ["admin/js/jquery.init.js"] + [
            f"flat-json-widget/js/{path}" for path in internal_js
        ]
        css = {"all": ("flat-json-widget/css/flat-json-widget.css",)}
        return forms.Media(js=js, css=css)

    @staticmethod
    def _is_json_object(value):
        if not value:
            return True
        if isinstance(value, str):
            try:
                value = json.loads(value)
            except (TypeError, ValueError):
                return False
        return isinstance(value, dict)

    def render(self, name, value, attrs=None, renderer=None):
        attrs = attrs or {}
        if not self._is_json_object(value):
            attrs.setdefault("class", "vLargeTextField")
            return super().render(name, value, attrs, renderer=renderer)
        # it's called "original" because it will be replaced by a copy
        attrs["class"] = "flat-json-original-textarea"
        html = super().render(name, value, attrs, renderer=renderer)
        template = get_template("flat_json_widget/flat_json_widget.html")
        html += template.render({"field_name": name})
        return mark_safe(html)

# -*- coding: utf-8 -*-
"""Sequoia Sequoia Monochrome Light for Pygments."""

from pygments.style import Style
from pygments.token import (
    Comment, Name, String, Error, Number, Operator, Punctuation,
    Keyword, Generic, Text,
)


class SequoiaMonochrome-LightStyle(Style):
    background_color = "#edeef2"
    default_style = ""

    styles = {
        Text: "#282930",
        Comment: "#9da2ad",
        Keyword: "#2e3038",
        Name: "#454752",
        Name.Function: "#525666",
        Name.Class: "#5f6370",
        String: "#50535e",
        Number: "#2e3038",
        Operator: "#42434e",
        Punctuation: "#42434e",
        Error: "#525666",
        Generic.Deleted: "#525666",
        Generic.Inserted: "#5f6370",
        Generic.Heading: "#5f6370 bold",
    }

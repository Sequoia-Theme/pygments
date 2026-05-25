# -*- coding: utf-8 -*-
"""Sequoia Sequoia Monochrome Dark for Pygments."""

from pygments.style import Style
from pygments.token import (
    Comment, Name, String, Error, Number, Operator, Punctuation,
    Keyword, Generic, Text,
)


class SequoiaMonochrome-DarkStyle(Style):
    background_color = "#0f1014"
    default_style = ""

    styles = {
        Text: "#868690",
        Comment: "#43444d",
        Keyword: "#626983",
        Name: "#b6bac8",
        Name.Function: "#999eb2",
        Name.Class: "#7c829d",
        String: "#d3d5de",
        Number: "#626983",
        Operator: "#575861",
        Punctuation: "#575861",
        Error: "#999eb2",
        Generic.Deleted: "#999eb2",
        Generic.Inserted: "#7c829d",
        Generic.Heading: "#7c829d bold",
    }

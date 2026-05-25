# -*- coding: utf-8 -*-
"""Sequoia Sequoia Retro Light for Pygments."""

from pygments.style import Style
from pygments.token import (
    Comment, Name, String, Error, Number, Operator, Punctuation,
    Keyword, Generic, Text,
)


class SequoiaRetro-LightStyle(Style):
    background_color = "#edeef2"
    default_style = ""

    styles = {
        Text: "#282930",
        Comment: "#565760",
        Keyword: "#4a704e",
        Name: "#8a6539",
        Name.Function: "#5f7982",
        Name.Class: "#456a82",
        String: "#bf5238",
        Number: "#4a704e",
        Operator: "#42434e",
        Punctuation: "#42434e",
        Error: "#5f7982",
        Generic.Deleted: "#5f7982",
        Generic.Inserted: "#456a82",
        Generic.Heading: "#456a82 bold",
    }

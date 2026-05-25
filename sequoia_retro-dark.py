# -*- coding: utf-8 -*-
"""Sequoia Sequoia Retro Dark for Pygments."""

from pygments.style import Style
from pygments.token import (
    Comment, Name, String, Error, Number, Operator, Punctuation,
    Keyword, Generic, Text,
)


class SequoiaRetro-DarkStyle(Style):
    background_color = "#0f1014"
    default_style = ""

    styles = {
        Text: "#868690",
        Comment: "#43444d",
        Keyword: "#648f68",
        Name: "#a27e57",
        Name.Function: "#829fa7",
        Name.Class: "#5c87a4",
        String: "#da674b",
        Number: "#648f68",
        Operator: "#575861",
        Punctuation: "#575861",
        Error: "#829fa7",
        Generic.Deleted: "#829fa7",
        Generic.Inserted: "#5c87a4",
        Generic.Heading: "#5c87a4 bold",
    }

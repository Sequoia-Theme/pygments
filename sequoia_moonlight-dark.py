# -*- coding: utf-8 -*-
"""Sequoia Sequoia Moonlight Dark for Pygments."""

from pygments.style import Style
from pygments.token import (
    Comment, Name, String, Error, Number, Operator, Punctuation,
    Keyword, Generic, Text,
)


class SequoiaMoonlight-DarkStyle(Style):
    background_color = "#0f1014"
    default_style = ""

    styles = {
        Text: "#868690",
        Comment: "#43444d",
        Keyword: "#8eb6f5",
        Name: "#ffbb88",
        Name.Function: "#f58ee0",
        Name.Class: "#c58fff",
        String: "#9898a6",
        Number: "#8eb6f5",
        Operator: "#575861",
        Punctuation: "#575861",
        Error: "#f58ee0",
        Generic.Deleted: "#f58ee0",
        Generic.Inserted: "#c58fff",
        Generic.Heading: "#c58fff bold",
    }

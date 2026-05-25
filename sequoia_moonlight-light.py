# -*- coding: utf-8 -*-
"""Sequoia Sequoia Moonlight Light for Pygments."""

from pygments.style import Style
from pygments.token import (
    Comment, Name, String, Error, Number, Operator, Punctuation,
    Keyword, Generic, Text,
)


class SequoiaMoonlight-LightStyle(Style):
    background_color = "#edeef2"
    default_style = ""

    styles = {
        Text: "#282930",
        Comment: "#565760",
        Keyword: "#4a85d4",
        Name: "#d9884a",
        Name.Function: "#c94da8",
        Name.Class: "#9a5fd9",
        String: "#6a6a78",
        Number: "#4a85d4",
        Operator: "#42434e",
        Punctuation: "#42434e",
        Error: "#c94da8",
        Generic.Deleted: "#c94da8",
        Generic.Inserted: "#9a5fd9",
        Generic.Heading: "#9a5fd9 bold",
    }

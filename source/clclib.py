# -*- coding: utf-8 -*-
"""Shared helpers for the Cope Launcher CAT mocks (clpcNN / clcdcNN): VA question HTML from the extract text."""
import re


def pj(P, qno):
    s = P.Q["VARC"][qno]["q"]; head, rest = s.split("\n\n", 1)
    parts = [re.sub(r"^\d\.\s*", "", x).strip() for x in rest.split("\n\n") if x.strip()]
    return f"<p>{P.PJ_DIR}</p><ol class=\"sent\">" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"


def ms(P, qno):
    s = P.Q["VARC"][qno]["q"]; i = s.index("Sentence:")
    sent, para = s[i + 9:].strip().split("\n\n", 1)
    para = re.sub(r"^\s*Paragraph:\s*", "", para)
    para = re.sub(r"\s*_{2,}\s*(\d)\s*\.?\s*_{2,}\s*\.?\s*", r" ___(\1)___ ", para).strip()
    return f'<p>{P.MS_DIR}</p><p class="quote"><b>Sentence:</b> {sent}</p><p class="quote"><b>Paragraph:</b> {para}</p>'


def summ(P, qno):
    return f'<p>{P.SUM_DIR}</p><p class="quote">{P.Q["VARC"][qno]["q"].split(chr(10) * 2, 1)[1].strip()}</p>'


def odd(P, qno):
    return P.sents(qno) if False else pj(P, qno).replace(P.PJ_DIR, P.ODD_DIR)


MSO = ["Option 1", "Option 2", "Option 3", "Option 4"]

# -*- coding: utf-8 -*-
"""Helpers for writing one XAT paper's data module (questions + solutions) compactly."""
import json, os, re
from fmt import steps, final, trap, ev, why, table, p

SECS = ("XQA", "DM", "VALR", "GK")
LET = {"A": "1", "B": "2", "C": "3", "D": "4", "E": "5"}


def html(s):
    """Plain text with blank-line paragraphs -> <p> blocks. Image markers must be replaced by the module first."""
    s = s.strip()
    if s.startswith("<"): return s
    return "".join(f"<p>{x.strip()}</p>" for x in s.split("\n\n") if x.strip())


def match(a, b, ha="Column A", hb="Column B", lab="a", la="1"):
    """Two lists to match, stacked so they fit a phone screen."""
    return (f'<div class="block"><b>{ha}</b><ol type="{la}">' + "".join(f"<li>{x}</li>" for x in a) + "</ol>"
            f'<b>{hb}</b><ol type="{lab}">' + "".join(f"<li>{x}</li>" for x in b) + "</ol></div>")


FIX = [("Lannispor t", "Lannisport"), ("Kir ti", "Kirti"), ("buzzwor thy", "buzzworthy"), ("Sutir tha", "Sutirtha"),
       ("Thangamoor thy", "Thangamoorthy"), ("F ALSE", "FALSE"), ("DEFINITEL Y", "DEFINITELY"), ("MINIMALL Y", "MINIMALLY"),
       ("UNIQUEL Y", "UNIQUELY"), ("Ã", "ffl"), (" imsiest", " flimsiest"), ("shut … up", "shut up"),
       ("them … Character", "them. Character"), (".…", ". "),
       ("Krishnamur thy", "Krishnamurthy"), ("ear then", "earthen"), ("PSL V", "PSLV"), ("L VM3 -M4", "LVM3-M4"), ("NGL V", "NGLV"),
       ("GSL V", "GSLV"), ("Jiomar t", "JioMart"), ("MAJORL Y afftected", "MAJORLY affected"), ("F . ", "F. ")]


def fix(s):
    for a, b in FIX: s = s.replace(a, b)
    s = re.sub(r"(\w)’ (s|t|re|ll|ve|d|m)\b", r"\1’\2", s)
    s = re.sub(r"(\w)- (\w)", r"\1-\2", s)
    # a page break inside a sentence shows up as a paragraph break after a long line
    return re.sub(r"(?m)^([^\n]{50,}[a-z,])\n\n(?=[a-z])", r"\1 ", s)


def lst(t):
    """Re-flow a question made of lettered statements: intro, one statement per paragraph, then the question."""
    t = t.replace("F .", "F.").replace("\n\n—", "—")
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=[A-F]\. )", "\n\n", t)
    t = re.sub(r"\s(?=(?:Which of the following|From the options))", "\n\n", t)
    return t


def nlst(t):
    """Re-flow a question with numbered statements 1. 2. … onto separate paragraphs."""
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=[1-9]\.\s?[A-Z])", "\n\n", t)
    t = re.sub(r"\s(?=(?:Opinion \d:))", "\n\n", t)
    t = re.sub(r"\s(?=(?:Which of the|Which one of|From the following|From the above|Given the above|Given the abovementioned))", "\n\n", t)
    return t



DM_METHOD = p("<b>Method.</b> Read the case for who wants what and what constrains them; then reread the question, since each one in a set asks something narrower. "
              "Options are shades of grey, so eliminate rather than hunt for a perfect one. Cut options that are vague, extreme or one-sided, that say the same thing as another option, "
              "that change nothing (‘do nothing’, ‘continue as is’) when the case describes a problem, or that answer a different question from the one asked. "
              "Finally, put the survivor back into the case and check that it is practical for the people in it.")


class Xat:
    def __init__(self, year, extract_file=None, key=None, scheme=None):
        self.year = year; self.key = key or f"XAT{year}"; self.scheme = scheme
        X = json.load(open(os.path.join(os.path.dirname(__file__), "extract", extract_file or f"xat{year}.json"), encoding="utf-8"))
        self.Q = {int(k): dict(v, q=fix(v["q"]), opts=[fix(o) for o in v["opts"]]) for k, v in X["q"].items()}
        self.G = {k: dict(v, text=fix(v["text"])) for k, v in X["groups"].items()}
        self.groups = {}
        self.ITEMS, self.SOL = [], {s: {} for s in SECS}

    # A group of questions sharing one passage / scenario.
    def group(self, gid, title, context=None, setsol="", shortcut="", concept="", directions=""):
        a, b = map(int, gid.split("-"))
        sec = self.G[gid]["sec"]
        if context is None: context = self.G[gid]["text"]
        m = re.match(r"\s*((?:Read|Go through) the (?:following|information|poem|situation|passage)[^\n]*?(?:follows?|follow|associated questions)[\.:]?)(?:\s*\n|\s*Comprehension:|\s+(?=[A-Z]))", context)
        if m:
            directions = directions or m.group(1); context = context[m.end():]
        context = re.sub(r"^\s*Comprehension:\s*", "", context)
        if sec == "DM": concept = (concept or "") + DM_METHOD
        self.groups[gid] = dict(sid=f"{self.key}_P_{sec}_{a:03d}", title=title, directions=directions,
                                context=html(context),
                                setsol=setsol, shortcut=shortcut, concept=concept)

    def q(self, qno, ans, topics, diff, hint, solution, why_rows=None, q=None, opts=None, concept="", shortcut="", qtype="MCQ"):
        Q = self.Q[qno]; sec = Q["sec"]
        g = self.groups.get(Q["group"]) if Q.get("group") else None
        if Q.get("group") and g is None:
            raise KeyError(f"XAT {self.year} Q{qno}: group {Q['group']} not declared")
        text = html(q if q is not None else Q["q"])
        o = opts if opts is not None else Q["opts"]
        for s in [text] + list(o) + ([g["context"]] if g else []):
            assert "[[IMG:" not in s, f"XAT {self.year} Q{qno}: unreplaced image marker"
        a = LET.get(ans, ans)
        assert Q.get("ans") is None or LET[Q["ans"]] == a or ans == Q.get("override"), f"XAT {self.year} Q{qno}: key {Q.get('ans')} vs {ans}"
        self.ITEMS.append(dict(xat=self.year, section=sec, qno=qno, slot=1, year=self.year,
                               set_id=g["sid"] if g else "", set_title=g["title"] if g else "", directions=g["directions"] if g else "",
                               context=g["context"] if g else "", question=text, options=list(o), qtype=qtype, answer=a,
                               topic=[f"{sec}::{t}" for t in topics], difficulty=diff, **({"marks": Q["marks"]} if Q.get("marks") else {})))
        self.SOL[sec][qno] = dict(hint=p(hint) if hint and not hint.startswith("<") else hint, solution=solution,
                                  setsol=g["setsol"] if g else "", shortcut=(g["shortcut"] if g else "") or shortcut,
                                  concept=concept or (g["concept"] if g else ""), why=why(why_rows) if why_rows else "")

    def text(self, qno): return self.Q[qno]["q"]
    def opts(self, qno): return self.Q[qno]["opts"]

    def sources(self):
        return [([i for i in self.ITEMS if i["section"] == sec], self.SOL[sec], sec, self.key) for sec in SECS]

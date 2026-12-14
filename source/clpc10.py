# -*- coding: utf-8 -*-
# Cope Launcher PC 10 (2023): VARC (21 of 24; Q2, Q6, Q12 left out). DILR and QA: clpc10_dilr.py, clpc10_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(10, "clpc10.json", series=9001)
P.passage("V1", "Passage 1 — Rejuvenation and mind uploading", "Philosophy_and_Psychology")
P.passage("V2", "Passage 2 — Opening up fossil data", "Science_and_Technology")
P.passage("V3", "Passage 3 — Giving in the ancient world", "Social_Sciences")
P.passage("V4", "Passage 4 — Why our larynx sits low", "Science_and_Technology")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(1, "V1", "Weaken", "1", "Medium", "What makes the ethical issue hard?",
 steps(("The line", ev(6, "there is a possibility that your upload would appear functionally identical to your old self without having any conscious experience of the world")),
       ("Choosing", p("The difficulty is that nobody knows whether an upload would be conscious. A settled scientific account of consciousness and the brain would remove that doubt: option 1."))) + final("Option 1"),
 "weaken", [("2", "Regulation doesn’t answer whether the copy is conscious."), ("3", "Valuing experience sharpens the issue."), ("4", "Doesn’t touch the zombie worry.")], q=Q(1), opts=O(1))
P.rc(3, "V1", "Inference", "4", "Medium", "Look for ‘presupposes’.",
 steps(("The line", ev(4, "This method presupposes that consciousness is akin to software running on some kind of organic hard-disk")), ("Choosing", p("Option 4."))) + final("Option 4"),
 "inference", [("1", "That is the method itself."), ("2", "He contrasts them."), ("3", "He sets it aside ‘for now’, not as irrelevant.")], q=Q(3), opts=O(3))
P.rc(4, "V1", "Detail", "3", "Easy", "The first line on rejuvenation.",
 steps(("The line", ev(2, "rejuvenation promises to remove and reverse the damage of ageing at the cellular level")), ("Choosing", p("Option 3."))) + final("Option 3"),
 "detail", [("1", "Organs aren’t mentioned."), ("2", "Not about appearance."), ("4", "‘Manipulating’ misstates it.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Weaken_Except", "4", "Medium", "Which isn’t in the passage’s case?",
 steps(("Choosing", p("The passage praises MorphoSource for access and sharing. Editing the 3D data is never mentioned, and freely altered files would undercut repeatability: option 4."))) + final("Option 4"),
 "weaken", [("1", "Its main use."), ("2", "Stated."), ("3", "Stated.")], q=Q(5), opts=O(5))
P.rc(7, "V2", "Detail", "3", "Medium", "What can’t people get?",
 steps(("The line", ev(1, "impossible to answer properly without broad access to the raw data: the fossils themselves")),
       ("Choosing", p("The problem is that raw data isn’t widely available: option 3. Option 4 says ‘the data’; published descriptions are available to all, so it misses the raw/processed point."))) + final("Option 3"),
 "detail", [("1", "A consequence, not the root."), ("2", "Not said."), ("4", "Misses ‘raw’.")], q=Q(7), opts=O(7))
P.rc(8, "V2", "Main_Idea", "4", "Medium", "Cover every paragraph.",
 steps(("Choosing", p("Fossils, MorphoSource, digital access, collections and data holding cover the passage: option 4. Option 3 drops MorphoSource, two whole paragraphs."))) + final("Option 4"),
 "purpose", [("1", "Misses data holding."), ("2", "Misses MorphoSource and data holding."), ("3", "Misses MorphoSource.")], q=Q(8), opts=O(8))

P.rc(9, "V3", "Detail", "3", "Medium", "The last sentence.",
 steps(("The line", ev(4, "Local elites, towering above the masses of their communities, hardly needed to advertise their wealth as a way to reinforce their social standing")), ("Choosing", p("Option 3."))) + final("Option 3"),
 "detail", [("1", "Reversed."), ("2", "It was not Christian charity."), ("4", "Both were public.")], q=Q(9), opts=O(9))
P.rc(10, "V3", "Inference", "3", "Medium", "Imagination goes beyond proof.",
 steps(("The line", ev(2, "requires a leap of historical imagination that must, in practice, go a little bit further than what can be ‘proven’ by any one piece of evidence")),
       ("Choosing", p("The passage stresses what evidence can’t prove; treating history as able to prove the past is the unsupported one: option 3."))) + final("Option 3"),
 "except", [("1", "Most treat the past as ‘versions of ourselves’."), ("2", "Imagination must go beyond proof."), ("4", "Beyond technology and economics.")], q=Q(10), opts=O(10))
P.rc(11, "V3", "Detail", "2", "Medium", "What did Veyne look at?",
 steps(("The line", ev(3, "Through a closer look at the expenditures of the Roman elite in particular, though, we can discern the outlines of a historically distinctive modality of public giving")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "Says ‘more in-depth’ but not what it found."), ("3", "He found a distinct modality."), ("4", "That’s the author’s point.")], q=Q(11), opts=O(11))

P.rc(13, "V4", "Inference", "2", "Easy", "‘Intermediate forms’.",
 steps(("The line", ev(5, "there are intermediate forms of language that are propitious for communication")), ("Choosing", p("Both grew step by step from simpler forms: option 2."))) + final("Option 2"),
 "inference", [("1", "No common origin is claimed."), ("3", "Not the point made."), ("4", "Misses ‘gradually’.")], q=Q(13), opts=O(13))
P.rc(14, "V4", "Weaken", "3", "Medium", "The size story leans on males.",
 steps(("The line", ev(4, "Animals, particularly males, that appear to be large may be more successful in competition for mates")),
       ("Choosing", p("If, in such species, females had the lower larynx, the male-competition story behind size enhancement would fail: option 3."))) + final("Option 3"),
 "weaken", [("1", "About complex vocalisers."), ("2", "Supports it."), ("4", "About complex vocalisers.")], q=Q(14), opts=O(14))
P.rc(15, "V4", "Purpose", "3", "Medium", "What comes next?",
 steps(("Choosing", p("Animals without complex speech also lower the larynx, so the communication story can’t be the whole cause. The question pivots to the size explanation: option 3."))) + final("Option 3"),
 "purpose", [("1", "Earlier work isn’t doubted."), ("2", "Advantages are then given."), ("4", "An explanation follows.")], q=Q(15), opts=O(15))
P.rc(16, "V4", "Detail", "4", "Medium", "Follow the chain to its end.",
 steps(("The line", ev(2, "increase the diversity of vowel sounds that we can produce, which in turn increases the informational carrying capacity of the vocal channel")),
       ("Choosing", p("More vowels is the step; the advantage for communication is the carrying capacity: option 4."))) + final("Option 4"),
 "detail", [("1", "A high larynx allows that."), ("2", "The means, not the advantage."), ("3", "A low larynx raises choking risk.")], q=Q(16), opts=O(16))

P.va(17, pj(17), [], "TITA", "2314", "Para_Jumble", "Easy", "Question, example, generalise, evidence.",
 steps(("Order", p("2 poses the question; 3 the texting example; 1 ‘most of us’ widens it; 4 studies give the answer."))) + final("2314"),
 "pj", [("2", "Opens."), ("3", "Example."), ("1", "Explains ‘good company’."), ("4", "Answer.")], why_title="Why each sentence goes where it does")
P.va(18, ms(18), MSO, "MCQ", "3", "Missing_Sentence", "Medium", "It introduces propaganda.",
 steps(("Choosing", p("After separating disinformation from misinformation and satire, the sentence brings in propaganda, which the next sentence picks up: blank 3."))) + final("Option 3"),
 "missing", [("1", "Function not yet stated."), ("2", "Interrupts the definition."), ("4", "Propaganda already discussed.")])
P.va(19, pj(19), [], "TITA", "4312", "Para_Jumble", "Hard", "Thesis, mechanism, irony, now.",
 steps(("Order", p("4 states the shift to a collaborative commons; 3 how markets push productivity; 1 no one expected it to undercut the market; 2 it is happening now."))) + final("4312"),
 "pj", [("4", "Opens."), ("3", "Example."), ("1", "“So …”."), ("2", "“That”.")], why_title="Why each sentence goes where it does")
P.va(20, summ(20), O(20), "MCQ", "2", "Summary", "Easy", "Literal then, ironic now.",
 steps(("Choosing", p("Option 2 keeps the shift and the savvier consumer."))) + final("Option 2"),
 "summary", [("1", "Misses the shift."), ("3", "Not negative/realistic."), ("4", "Not culture/emotion.")])
P.va(21, summ(21), O(21), "MCQ", "4", "Summary", "Easy", "Power, then the mystery.",
 steps(("Choosing", p("Remarkable yet a mystery to itself: option 4."))) + final("Option 4"),
 "summary", [("1", "Half."), ("2", "Misconceptions are ours."), ("3", "A detail.")])
P.va(22, summ(22), O(22), "MCQ", "4", "Summary", "Medium", "Interoception, brain, balance, adaptation.",
 steps(("Choosing", p("Option 4 ties interoception to the brain’s tracking and both aims."))) + final("Option 4"),
 "summary", [("1", "Leaves out the brain."), ("2", "Leaves out interoception."), ("3", "Misses prediction.")])
P.va(23, pj(23), [], "TITA", "4132", "Para_Jumble", "Medium", "Avatar, little revealed, vitriol, conclusion.",
 steps(("Order", p("4 avatars are pale imitations; 1 so we reveal and learn little; 3 encounters turn vicious; 2 they can’t replace real relationships."))) + final("4132"),
 "pj", [("4", "Opens."), ("1", "Follows."), ("3", "Consequence."), ("2", "Conclusion.")], why_title="Why each sentence goes where it does")
P.va(24, ms(24), MSO, "MCQ", "3", "Missing_Sentence", "Medium", "Robertson’s view continues.",
 steps(("Choosing", p("The quote follows his argument that traders were overexcited, before speculation is raised: blank 3."))) + final("Option 3"),
 "missing", [("1", "Before Robertson appears."), ("2", "Before his argument."), ("4", "Greenberger’s point.")])

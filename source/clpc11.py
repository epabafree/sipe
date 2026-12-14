# -*- coding: utf-8 -*-
# Cope Launcher PC 11 (2023): VARC (20 of 24; Q10, Q13, Q14, Q22 left out). DILR and QA: clpc11_dilr.py, clpc11_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(11, "clpc11.json", series=9001)
P.passage("V1", "Passage 1 — Do we all see the same colours?", "Social_Sciences")
P.passage("V2", "Passage 2 — Creators, tokens and platforms", "Science_and_Technology")
P.passage("V3", "Passage 3 — Unknown unknowns", "Philosophy_and_Psychology")
P.passage("V4", "Passage 4 — Coral and its algae", "Science_and_Technology")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(1, "V1", "Inference", "3", "Easy", "Three camps in paragraph 1.",
 steps(("The line", ev(1, "While there are some universals in human perception, Surrallés argues, color terms don’t seem to be among them")),
       ("Choosing", p("Option 3 lays out the debate as the passage does."))) + final("Option 3"),
 "inference", [("1", "Opposite: we can tell millions apart."), ("2", "‘There doesn’t seem to be a simple connection.’"), ("4", "‘Solely’ isn’t supported.")], q=Q(1), opts=O(1))
P.rc(2, "V1", "Detail", "3", "Easy", "What had the textbooks said?",
 steps(("The line", ev(3, "the textbooks at that time said that different cultures would divide up the color spectrum essentially “on a whim,”")),
       ("Choosing", p("They found the opposite in the field, so the textbooks were wrong: option 3."))) + final("Option 3"),
 "detail", [("1", "That was the textbook claim, not what they found."), ("2", "Blue and green shared a word."), ("4", "Most colours matched English.")], q=Q(2), opts=O(2))
P.rc(3, "V1", "Detail", "1", "Medium", "Watch for overstatement.",
 steps(("The line", ev(1, "who believe in a conformity of human perceptual experience: that all people see and name colors in a somewhat consistent way")),
       ("Choosing", p("Option 1 keeps the contrast without extremes; 3 and 4 push both sides to absolutes."))) + final("Option 1"),
 "detail", [("2", "Not about learnt versus fixed."), ("3", "‘Totally’ and ‘strictly’ overstate."), ("4", "‘Irrelevant’ overstates.")], q=Q(3), opts=O(3))
P.rc(4, "V1", "Purpose", "2", "Medium", "What is startling about the rainbow?",
 steps(("The line", ev(2, "It is almost incomprehensible at first to imagine that the rainbow is not viewed similarly by all people")),
       ("Choosing", p("The rainbow shows how cultures might see and name colours differently: option 2."))) + final("Option 2"),
 "purpose", [("1", "Colours aren’t called illusions."), ("3", "Meanings and connotations aren’t discussed."), ("4", "Not said.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Strengthen", "3", "Medium", "Her gain is independence from platforms.",
 steps(("The line", ev(3, "If she decides to stop using a platform-or if the platform itself kicks her off, or goes bust-she doesn’t lose her subscriber list")),
       ("Choosing", p("Option 3 restates that benefit."))) + final("Option 3"),
 "weaken", [("1", "Undercuts the model."), ("2", "Cross-promotion isn’t the model’s point."), ("4", "Piracy isn’t discussed.")], q=Q(5), opts=O(5))
P.rc(6, "V2", "Inference", "1", "Medium", "How does the shift work?",
 steps(("The line", ev(3, "She issues tokens on a blockchain that give the bearer access to all her music wherever it lives online")),
       ("Choosing", p("Tokens that work across platforms move power to the creator: option 1. The platforms still host the music, so ‘without intermediaries’ (option 2) is wrong."))) + final("Option 1"),
 "inference", [("2", "Platforms still host."), ("3", "A result, not the mechanism."), ("4", "Creators could already pick platforms.")], q=Q(6), opts=O(6))
P.rc(7, "V2", "Inference", "2", "Easy", "Look for a guarantee.",
 steps(("Choosing", p("Mosseri admits the subscription market may be too small, so nothing guarantees a steady, high income: option 2."))) + final("Option 2"),
 "except", [("1", "New markets: supported."), ("3", "Platforms control data and cuts now."), ("4", "Equity crowdfunding is mentioned.")], q=Q(7), opts=O(7))
P.rc(8, "V2", "Detail", "1", "Easy", "His specific example.",
 steps(("The line", ev(2, "Mosseri offered more specifics by describing how content creators-musicians, writers, artists, vloggers, and the like-might use Web3 to gain a measure of independence from dominant platforms")),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "detail", [("2", "Security isn’t his point."), ("3", "No new blockchain model."), ("4", "No myths dispelled.")], q=Q(8), opts=O(8))

P.rc(9, "V3", "Detail", "4", "Easy", "The second way ignorance hides.",
 steps(("The line", ev(1, "many instances of ignorance may be obscured because they are hidden behind misbeliefs that people mistake for valid knowledge")), ("Choosing", p("Option 4."))) + final("Option 4"),
 "detail", [("1", "Not given."), ("2", "Bias isn’t named."), ("3", "Not in the passage.")], q=Q(9), opts=O(9))
P.rc(11, "V3", "Purpose", "3", "Medium", "Why mention Rumsfeld?",
 steps(("Choosing", p("The press conference shows the idea in a real setting before the passage traces its use in engineering and economics: option 3."))) + final("Option 3"),
 "purpose", [("1", "No criticism of the government."), ("2", "That history is a separate point."), ("4", "Repeats the sentence, not its purpose.")], q=Q(11), opts=O(11))
P.rc(12, "V3", "Inference", "3", "Medium", "Which goes beyond the passage?",
 steps(("Choosing", p("The passage says people don’t even know what they lack; it never says learning more shrinks unknown unknowns: option 3."))) + final("Option 3"),
 "except", [("1", "Traditional analysis assumes complete information."), ("2", "Misbeliefs taken for knowledge."), ("4", "‘Ignorance is also hidden because it is often in disguise.’")], q=Q(12), opts=O(12))

P.rc(15, "V4", "Detail", "2", "Medium", "Paragraph 4.",
 steps(("The line", ev(4, "they give the impression of selfishness, but on a per-cell basis supply just as much sugar")),
       ("Choosing", p("Others say Durusdinium replace better partners; Baker points to their low numbers: option 2."))) + final("Option 2"),
 "detail", [("1", "They are less abundant."), ("3", "‘Just as much’, not more."), ("4", "Baker doesn’t call them beneficial.")], q=Q(15), opts=O(15))
P.rc(16, "V4", "Detail", "4", "Medium", "Evading notice.",
 steps(("The line", ev(5, "they evade notice by coral immune systems, which play a role in the bleaching process")), ("Choosing", p("Option 4 is the only one built on immune evasion."))) + final("Option 4"),
 "detail", [("1", "Mixes in the parasite idea."), ("2", "A study finding, not this hypothesis."), ("3", "It is about not triggering bleaching.")], q=Q(16), opts=O(16))

P.va(17, pj(17), [], "TITA", "1432", "Para_Jumble", "Medium", "One way, evidence, the other way, example.",
 steps(("Order", p("1 personality shapes perception; 4 research shows which traits; 3 ‘also’ the reverse; 2 an example of perception shaping behaviour."))) + final("1432"),
 "pj", [("1", "Opens."), ("4", "Evidence."), ("3", "“Also”."), ("2", "Example.")], why_title="Why each sentence goes where it does")
P.va(18, ms(18), MSO, "MCQ", "3", "Missing_Sentence", "Medium", "A finding from the study.",
 steps(("Choosing", p("The sentence reports what the Sulls found, right after their study is described and before ‘Other studies find similar results’: blank 3."))) + final("Option 3"),
 "missing", [("1", "Before any change."), ("2", "Before the study."), ("4", "After ‘other studies’.")])
P.va(19, pj(19), [], "TITA", "2413", "Para_Jumble", "Medium", "Need, name, failure, contrast.",
 steps(("Order", p("2 waves must line up; 4 names it coherence; 1 what happens if not; 3 ‘on the other hand’, one particle."))) + final("2413"),
 "pj", [("2", "Opens."), ("4", "“This property”."), ("1", "Failure."), ("3", "Contrast.")], why_title="Why each sentence goes where it does")
P.va(20, summ(20), O(20), "MCQ", "1", "Summary", "Hard", "Two puzzles, not all disparities.",
 steps(("Choosing", p("Option 1 keeps both puzzles (why and which) and that egalitarians don’t oppose all differences."))) + final("Option 1"),
 "summary", [("2", "‘Injustices’ shifts the topic."), ("3", "Drops ‘which’."), ("4", "Says ‘focuses on proving’, missing the difficulty.")])
P.va(21, summ(21), O(21), "MCQ", "1", "Summary", "Medium", "Many sources of one fear.",
 steps(("Choosing", p("Option 1 names the fear and its varied sources."))) + final("Option 1"),
 "summary", [("2", "Only three causes."), ("3", "A side point."), ("4", "Drops the fear.")])
P.va(23, pj(23), [], "TITA", "2413", "Para_Jumble", "Easy", "Premise, consequence, shocks, critique.",
 steps(("Order", p("2 the machine premise; 4 ‘so’ rational actors; 1 back to stability; 3 ‘this naive approach’."))) + final("2413"),
 "pj", [("2", "Opens."), ("4", "“So”."), ("1", "Equilibrium."), ("3", "Critique.")], why_title="Why each sentence goes where it does")
P.va(24, ms(24), MSO, "MCQ", "1", "Missing_Sentence", "Medium", "Ubiquity, then numbers.",
 steps(("Choosing", p("‘Ubiquitous and consequential’ sums up the opening claim and leads into the gene counts: blank 1."))) + final("Option 1"),
 "missing", [("2", "Inside the numbers."), ("3", "Inside the comparison."), ("4", "Mid-list of effects.")])

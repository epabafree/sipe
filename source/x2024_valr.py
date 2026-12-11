# -*- coding: utf-8 -*-
# XAT 2024: Verbal & Logical Ability (Q50–75).
from fmt import steps, final, p
from x2024 import X
from xatlib import lst

RC = p("Answer from what the passage says. Eliminate options that overstate (‘all’, ‘only’, ‘always’), bring in ideas the passage never raises, or swap cause and effect.")
GRAM = p("Check each sentence for agreement (indefinite pronouns like ‘everybody’ and ‘either’ are singular), pronoun case (‘told him and me’), and extra prepositions (‘keep off the grass’).")
PJ = p("Find the opening sentence, then chain by links: pronouns, time words (‘Back then’, ‘once again’), and words like ‘also’.")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(50, "B", ["VA::Fill_in_the_Blanks"], "Medium", "Feeling like a fake can signal growth; clinging to the ‘real you’ can block it.",
 steps(("Fit", p("‘Feeling like a fake can be a sign of growth, and clinging too tightly to … one’s authentic self can hinder that growth.’"))) + fin("B"),
 [("1", "‘Enhance’ reverses the contrast."), ("3", "‘Support’ reverses it."), ("4", "‘Stupidity’ makes no sense."), ("5", "‘Smartness … increase’ breaks the contrast.")])
X.q(51, "B", ["VA::Fill_in_the_Blanks"], "Easy", "Who evolved and moved to cities?",
 steps(("Fit", p("‘As generations evolved and moved to cities, close proximity changed how we viewed and assessed each other.’"))) + fin("B"),
 [("1", "‘Each situation’ is odd."), ("3", "‘Each life’ is odd."), ("4", "‘Destroyed’ is too strong."), ("5", "‘Each nation’ doesn’t fit proximity.")])
X.q(52, "A", ["VA::Grammar"], "Easy", "‘At about’ and ‘off of’.",
 steps(("Wrong", p("A: ‘at about 9:00’ doubles up; say ‘at 9:00’ or ‘about 9:00’. B: ‘Keep off the grass’ (no ‘of’).")),
       ("Right", p("C, D and E are fine."))) + fin("A"),
 [("2", "C is correct."), ("3", "Both correct."), ("4", "Both correct."), ("5", "E is correct.")], q=lst(X.text(52)), concept=GRAM)
X.q(53, "C", ["VA::Grammar"], "Medium", "Singular indefinites, pronoun case.",
 steps(("Wrong", p("B: ‘Nobody … has his or her report’. D: ‘Both … are’. F: ‘told him and me’.")),
       ("Right", p("A, C and E (‘It is I who am next’)."))) + fin("C"),
 [("1", "B, D, F are all wrong."), ("2", "B and D are wrong."), ("4", "F is wrong."), ("5", "D and F are wrong.")], q=lst(X.text(53)), concept=GRAM)
X.q(54, "C", ["VA::Para_Jumble"], "Medium", "Start with the 1990s change.",
 steps(("Order", p("B: server rooms replaced mainframes in the 1990s. A: back then, firms owned them on site. D: they ran on IBM and HP chips. C: these were supplemented by Intel’s. E: things changed again with Amazon."))) + fin("C"),
 [("1", "A’s ‘Back then’ needs B first."), ("2", "E cannot open."), ("4", "Reverse order."), ("5", "E must close.")], q=lst(X.text(54)), concept=PJ)
X.q(55, "A", ["VA::Para_Jumble"], "Medium", "B is the general claim; A and D are examples; C and E are the benefits.",
 steps(("Order", p("B: your fears make sense given your past. A, D: examples (trauma, sudden death). C: instead of self-blame, compassion. E: and you may find more strength."))) + fin("A"),
 [("2", "E’s ‘also’ can’t open."), ("3", "Same problem."), ("4", "Examples before the claim."), ("5", "E can’t open.")], q=lst(X.text(55)), concept=PJ)
X.q(56, "D", ["LR::Critical_Reasoning"], "Medium", "‘Fear can be constructive.’",
 steps(("Point", p("Fear drives us; like desire, it can be destructive or constructive (fear of hurting another)."))) + fin("D"),
 [("1", "‘Generally’ overstates."), ("2", "Not the passage’s conclusion."), ("3", "‘Extraordinary achievements’ is not said."), ("5", "Adds a condition.")], concept=CR)
X.q(57, "E", ["VA::Paragraph_Structure"], "Medium", "Paragraph 1 makes witty claims; paragraph 2 explains one of them.",
 steps(("Relationship", p("The first draws the reader in with rules of thumb; the second elaborates the employee-appreciation one."))) + fin("E"),
 [("1", "It isn’t redundant."), ("2", "Tone labels miss the link."), ("3", "Elaboration, not evidence."), ("4", "It stands on its own.")])
X.q(58, "E", ["LR::Critical_Reasoning"], "Medium", "Awareness of ignorance is the ‘coming of age’.",
 steps(("Point", p("Knowing how much we don’t know drives the search for more."))) + fin("E"),
 [("1", "A paradox the passage doesn’t claim."), ("2", "Not about becoming scientists."), ("3", "Past progress isn’t the claim."), ("4", "Invention isn’t discussed.")], concept=CR)
X.q(59, "A", ["LR::Critical_Reasoning"], "Hard", "Reflection is necessary for mastery.",
 steps(("Logic", p("‘Only through’ thinking it over can you possess knowledge: mastery → reflection. So wanting mastery requires reflection."))) + fin("A"),
 [("2", "Treats necessary as sufficient."), ("3", "Reverses the conditional."), ("4", "‘Might’ is too weak; mastery requires it."), ("5", "Claims causation.")], concept=CR)
X.q(60, "D", ["VA::Reading_Comprehension"], "Medium", "‘We will never experience the highs … never know the depth of their lows.’",
 steps(("Summary", p("Fans can empathise but can’t truly understand what athletes go through."))) + fin("D"),
 [("1", "‘Moving on’ is one note."), ("2", "Overstates."), ("3", "Not discussed."), ("5", "Judging is not the theme.")])

POEM = ("<p>In the darkened room<br>a woman<br>cannot find her reflection in the mirror<br>waiting as usual<br>at the edge of sleep</p>"
        "<p>In her hands she holds<br>the oil lamp<br>whose drunken yellow flames<br>know where her lonely body hides</p>")
X.group("61-62", "The woman with the lamp", context=POEM, directions="Read the following poem and answer the TWO questions that follow.",
 concept=p("Read the images literally first (darkness, a missing reflection, the lamp), then ask what feeling they build."))
X.q(61, "E", ["VA::Reading_Comprehension"], "Medium", "She can’t find herself in the mirror; her body ‘hides’.",
 steps(("Theme", p("Isolation and estrangement from herself."))) + fin("E"),
 [("1", "Too general."), ("2", "Suffering isn’t described."), ("3", "‘Celebrates’ is wrong."), ("4", "No one restrains her.")])
X.q(62, "D", ["VA::Reading_Comprehension"], "Hard", "The flames ‘know’ where she is when the mirror shows nothing.",
 steps(("Meaning", p("The wavering flames hold, in a blurred way, what she can no longer see of herself: distorted memories that keep her identity."))) + fin("D"),
 [("1", "Too literal."), ("2", "‘Nameless’ adds a detail."), ("3", "Literal."), ("5", "She isn’t pursuing anything.")])

X.group("63-64", "Stories against reductive thinking", concept=RC)
X.q(63, "D", ["VA::Reading_Comprehension"], "Medium", "We ‘needed help overcoming those reductive instincts when it really matters’.",
 steps(("Point", p("Heuristics work for small decisions; for big ones we must get past them."))) + fin("D"),
 [("1", "Not ‘every situation’."), ("2", "Overstates."), ("3", "The passage says the opposite."), ("5", "That was early storytelling, not the instincts themselves.")])
X.q(64, "C", ["VA::Reading_Comprehension"], "Medium", "The novel’s truth lies in unexpected forces at meaningful moments.",
 steps(("Point", p("It shows complexity that becomes meaningful at key moments."))) + fin("C"),
 [("1", "Engagement isn’t the reason."), ("2", "Not about quantity."), ("4", "Partly true but misses meaning."), ("5", "No fantasy.")])

X.group("65-66", "Beauty as capital", concept=RC)
X.q(65, "D", ["VA::Reading_Comprehension"], "Medium", "Who defines beauty in the passage?",
 steps(("Passage", p("Powerful interests and the economy shape beauty, not the individual perceiver."))) + fin("D"),
 [("1", "It is embodied and commodified."), ("2", "‘Earned reward’."), ("3", "‘Whatever power decides’."), ("5", "The standards come from outside.")])
X.q(66, "D", ["VA::Reading_Comprehension"], "Hard", "Conversion needs prophets and products.",
 steps(("Point", p("If beauty can be gained, someone sells the means: a market of providers."))) + fin("D"),
 [("1", "They are antithetical, not supporting."), ("2", "Too general."), ("3", "Misses the market."), ("5", "Imitation isn’t the mechanism.")])

X.group("67-69", "Three political languages", concept=RC)
X.q(67, "C", ["VA::Reading_Comprehension"], "Medium", "Institutions guide people to civilised behaviour.",
 steps(("Meaning", p("Acceptability rests on conduct shaped by institutions, not identity."))) + fin("C"),
 [("1", "Peace isn’t the theme."), ("2", "Too harsh."), ("4", "That would be government coercion."), ("5", "Not said.")])
X.q(68, "B", ["VA::Reading_Comprehension"], "Medium", "Each frame sets up an axis of favourable and unfavourable.",
 steps(("Meaning", p("A moral frame defines right and wrong for its believer."))) + fin("B"),
 [("1", "‘Right to question’ is not said."), ("3", "Not claimed."), ("4", "A consequence, not the meaning."), ("5", "A consequence.")])
X.q(69, "A", ["VA::Reading_Comprehension"], "Medium", "Learning others’ languages exposes your side’s assumptions and their coherence.",
 steps(("Conclusion", p("Understanding the frames, including your own, lets you see others’ views as coherent."))) + fin("A"),
 [("2", "Overstates."), ("3", "Reverses it."), ("4", "‘Solved’ goes too far."), ("5", "‘Most problems’ overstates.")])

X.group("70-72", "Engines of misbelief", concept=RC)
X.q(70, "E", ["VA::Reading_Comprehension"], "Medium", "The ignorant mind is sure of itself.",
 steps(("Point", p("Misinformed minds feel certain; they don’t breed scepticism."))) + fin("E"),
 [("1", "Stated: clutter."), ("2", "Pattern recognisers."), ("3", "Profligate theorisers."), ("4", "Inability to detect our ignorance.")])
X.q(71, "D", ["VA::Reading_Comprehension"], "Medium", "We form misbeliefs and spread them (the misattributed quote).",
 steps(("Meaning", p("We are built to produce and pass on wrong beliefs."))) + fin("D"),
 [("1", "Not the point."), ("2", "Too narrow."), ("3", "Misses the producing role."), ("5", "‘Always’ overstates.")])
X.q(72, "C", ["VA::Reading_Comprehension"], "Medium", "‘What you know for sure that just ain’t so.’",
 steps(("Agree", p("Be sceptical of beliefs however true they feel."))) + fin("C"),
 [("1", "Pattern-seeing is a strength."), ("2", "Narrower."), ("4", "Overstates."), ("5", "About others, not ourselves.")])

X.group("73-75", "Banking immunity", concept=RC)
X.q(73, "B", ["VA::Reading_Comprehension"], "Medium", "Is survival of the community claimed?",
 steps(("Point", p("The passage is about protection, not that a community’s survival depends on herd immunity."))) + fin("B"),
 [("1", "Stated."), ("3", "Stated."), ("4", "Stated."), ("5", "Stated.")])
X.q(74, "D", ["VA::Reading_Comprehension"], "Medium", "Contributions are ‘donations to those who cannot … be protected’.",
 steps(("Meaning", p("A safety net for the vulnerable."))) + fin("D"),
 [("1", "Individual, not collective."), ("2", "Misses who benefits."), ("3", "Not discussed."), ("5", "Access is not the point.")])
X.q(75, "E", ["VA::Reading_Comprehension"], "Medium", "‘A common trust as much as a private account.’",
 steps(("Agree", p("Immunity is shared and everyone helps keep others healthy."))) + fin("E"),
 [("1", "Crises are not discussed."), ("2", "Gratitude is not the claim."), ("3", "‘Obligation’ goes further."), ("4", "Transactional is the wrong word.")])

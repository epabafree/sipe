# -*- coding: utf-8 -*-
# XAT 2026: Verbal & Logical Ability (Q50–75).
from fmt import steps, final, p, ev
from x2026 import X

RC = p("Answer from what the passage says, not from what sounds wise. Eliminate options that overstate (‘all’, ‘must’, ‘always’) or that swap the passage’s cause and effect.")
GRAM = p("Check each sentence for the usual traps: subject–verb agreement with indefinite pronouns, verbs that take no preposition (describe, request, discuss), fixed prepositions (insist on, accustomed to + -ing), and Indian-English usages such as ‘revert to me’.")
PJ = p("Find the sentence that opens the topic, then chain by links: pronouns (‘it’, ‘these’), contrast words (‘But’, ‘Even’), and ‘For one thing’ / ‘By one estimate’ that need a claim before them.")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions (to conclude) or that directly denies its key link (to contradict).")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(50, "D", ["VA::Grammar"], "Easy", "Check agreement, prepositions and idiom in each sentence.",
 steps(("Wrong", p("1: ‘Everybody’ is singular, so ‘was late’. 3: ‘revert to me’ is non-standard for ‘reply to me’, and ‘at the earliest possible’ is incomplete. 5: ‘accustomed to working’.")),
       ("Right", p("2 and 4 are correct."))) + fin("D"),
 [("1", "5 is wrong."), ("2", "1 and 3 are wrong."), ("3", "1 is wrong."), ("5", "3 and 5 are wrong.")], concept=GRAM)
X.q(51, "D", ["VA::Fill_in_the_Blanks"], "Easy", "Look for the idiom in the first blank.",
 steps(("Blank 1", p("‘make sense of’ is the idiom.")),
       ("Blank 2–4", p("We understand new things by ‘mapping’ them onto old structures; analogy is far from a ‘minor’ shortcut; we grow in ‘understanding’."))) + fin("D"),
 [("1", "‘make meaning of’ is unidiomatic."), ("2", "‘make use of them by engaging them onto’ doesn’t work."), ("3", "‘make fun of’ changes the sense."), ("5", "‘make most of’ needs ‘the’.")],
 opts=[o.split("[[IMG")[0].strip() for o in X.opts(51)], concept=p("Settle the blank with a fixed idiom first; it usually eliminates most options at once."))
X.q(52, "C", ["VA::Visual_Interpretation"], "Medium", "Why would sheep admire a wolf who promises to eat them?",
 steps(("The cartoon", p("The sheep praise the wolf because he is blunt about his intention, even though that intention is to eat them.")),
       ("Message", p("People reward someone who sounds certain and ‘straight-talking’, even when it works against their own interests."))) + fin("C"),
 [("1", "The truth here harms the sheep."), ("2", "No altruistic promise is shown."), ("4", "The wolf is not a hypocrite."), ("5", "Prescribes, doesn’t explain.")],
 q="A cartoon shows a flock of sheep grazing on a hillside. Several of them gaze approvingly at a roadside billboard featuring a wolf in a business suit, with the slogan “I AM GOING TO EAT YOU”. The caption, spoken by one of the sheep, reads: “He tells it like it is.”\n\nWhich of the following options BEST explains the underlying message of the cartoon?",
 opts=[o.replace("cer titude", "certitude") for o in X.opts(52)], concept=CR)
X.q(53, "B", ["VA::Para_Jumble"], "Medium", "‘For one thing’ must follow the opening claim.",
 steps(("Order", p("1 states the claim. 4 gives the first failing (‘For one thing’). 3 says people miss the socialising. 5 notes that even a little remote work cuts face-to-face contact. 2 backs it with a number (‘By one estimate’)."))) + fin("B"),
 [("1", "5 cannot open."), ("3", "2 before 5 breaks the support."), ("4", "2 cannot open."), ("5", "3 cannot open.")], concept=PJ)
X.q(54, "A", ["VA::Grammar"], "Easy", "Watch for unnecessary prepositions.",
 steps(("Wrong", p("1: ‘described the journey’. 4: ‘requested more time’. 6: ‘insisted on an apology’.")),
       ("Right", p("2, 3 and 5 are fine."))) + fin("A"),
 [("2", "All three are correct."), ("3", "3 is correct."), ("4", "2 and 5 are correct."), ("5", "2 is correct.")], concept=GRAM)
X.q(55, "D", ["LR::Critical_Reasoning"], "Easy", "The claim: reliable people get opportunities without asking.",
 steps(("Contradiction", p("If opportunities come only to those who chase them, being reliable is not enough, which denies the excerpt."))) + fin("D"),
 [("1", "Supports it."), ("2", "Supports it."), ("3", "Supports it."), ("5", "Reverses the logic without denying it.")], concept=CR)
X.q(56, "B", ["VA::Para_Jumble"], "Medium", "The crime-drama analogy explains ‘a better way’.",
 steps(("Order", p("1 hints at a better way. 5 explains it through DNA traces. 4: ecologists thought of this, which works for droppings. 3: but droppings must be found and reveal one animal. 2: what would help is sampling a whole habitat at once."))) + fin("B"),
 [("1", "2 cannot open."), ("3", "‘these, too’ needs a referent."), ("4", "4 must follow the DNA idea."), ("5", "‘this’ in 4 has no referent.")],
 q=X.text(56).replace("at one go. 3.", "at one go.\n\n3.").replace("business. Which", "business.\n\nWhich"), concept=PJ)
X.q(57, "C", ["LR::Critical_Reasoning"], "Medium", "Link the two claims: émigré scientists, and science building the economy.",
 steps(("Chain", p("Immigrants are a large share of US science Nobels, and that science helped build the economy. So deterring talented immigrants would hurt the economy.")),
       ("Why not 4", p("The passage speaks of elite scientists, not immigrants in general, and ‘immensely’ goes further than the evidence."))) + fin("C"),
 [("1", "‘All’ overstates it."), ("2", "Prescribes a duty not in the passage."), ("4", "Too broad."), ("5", "The reverse of the passage’s drift.")], concept=CR)
X.q(58, "B", ["LR::Critical_Reasoning"], "Medium", "The passage contrasts accepted failure in start-ups with the taboo of a pay cut.",
 steps(("Point", p("If failure can be a step to success, a pay cut in a career switch is a risk worth taking.")),
       ("Choice", p("Option 2 is the only conclusion that follows without adding new claims."))) + fin("B"),
 [("1", "‘cannot’ overstates it."), ("3", "Not stated."), ("4", "Not stated."), ("5", "Not stated.")], concept=CR)

X.group("59-61", "The weaknesses of liberal democracy", concept=RC)
X.q(59, "B", ["RC::Politics"], "Medium", "Why does it take so long?",
 steps(("Passage", ev(2, "because liberal democracy restrains majorities, it slows the achievement of goals that majorities support")),
       ("Choice", p("The restraints exist so that other views are weighed before a decision. Option 2 states that general reason; option 3 narrows it to protecting minorities."))) + fin("B"),
 [("1", "Not described as conservative."), ("3", "Narrower than the passage."), ("4", "Not a ranking of views."), ("5", "The highway example is an illustration.")])
X.q(60, "E", ["RC::Politics"], "Hard", "Tolerance leads to treating others as civic equals.",
 steps(("Link", p("Tolerating views we dislike (problem 2) means accepting their holders as equals in civic life (problem 3).")),
       ("Choice", p("Option 5 shows that step: tolerance shown by letting them live among us as equals."))) + fin("E"),
 [("1", "Stops at permitting the views."), ("2", "Restates problem 2."), ("3", "Restates problem 2."), ("4", "‘multiple identities’ is not the point.")])
X.q(61, "E", ["RC::Politics"], "Hard", "What makes compromise hard to bear?",
 steps(("Passage", ev(6, "If what I want is good and true, why should I agree that public decisions must incorporate competing views?")),
       ("Choice", p("Compromise means accepting less than what we hold as rightfully ours in a system meant to secure our liberty, which feels inconsistent with that liberty."))) + fin("E"),
 [("1", "Too general."), ("2", "That is problem 3."), ("3", "That is problem 2."), ("4", "Close, but misses the clash with liberty that the paragraph builds to.")])

X.group("62-64", "Negotiating meaning", concept=RC)
X.q(62, "E", ["RC::Language"], "Medium", "What does a metaphor do for unshared experience?",
 steps(("Passage", ev(1, "Metaphorical imagination is a crucial skill in creating rapport and in communicating the nature of unshared experience")),
       ("Choice", p("It turns what the listener hasn’t experienced into something they can relate to."))) + fin("E"),
 [("1", "Limits it to lived experience."), ("2", "Simplicity is not claimed."), ("3", "Empathy is not the stated role."), ("4", "Not about aligning knowledge.")])
X.q(63, "C", ["RC::Language"], "Medium", "Understanding needs bending one’s world view.",
 steps(("Passage", ev(2, "With enough flexibility in bending your world view and with luck and skill and charity, you may achieve some mutual understanding")),
       ("Choice", p("Option 3: real understanding needs us to see the limits of our own view."))) + fin("C"),
 [("1", "Only the last example."), ("2", "‘overview’ is not discussed."), ("4", "Too narrow."), ("5", "Metaphor is a tool, not the premise.")])
X.q(64, "D", ["RC::Language"], "Medium", "What does the CONDUIT model assume?",
 steps(("Passage", ev(2, "it is assumed that the words in the file have meaning in themselves")),
       ("Choice", p("Option 4."))) + fin("D"),
 [("1", "Not the stated flaw."), ("2", "Reverses it."), ("3", "Not stated."), ("5", "Partly true, but the passage pins it on fixed meanings.")])

X.group("65-67", "Why trolls troll", concept=RC)
X.q(65, "B", ["RC::Society"], "Medium", "Who becomes a target?",
 steps(("Passage", ev(1, "regard public displays of sentimentality, political conviction, and/or ideological rigidity as a call to trolling arms")),
       ("Choice", p("Trolls go after people who visibly care about things."))) + fin("B"),
 [("1", "Weakness is not the criterion."), ("3", "Not stated."), ("4", "Not stated."), ("5", "Not stated.")])
X.q(66, "C", ["RC::Society"], "Medium", "What does anonymity let trolls do?",
 steps(("Passage", ev(2, "anonymity allows trolls to engage in behaviors they would never replicate in professional or otherwise public settings")),
       ("Choice", p("Option 3 captures acting against social norms in secret."))) + fin("C"),
 [("1", "‘caricatured versions’ is not stated."), ("2", "Too general."), ("4", "Misses the social-norm angle."), ("5", "Not stated.")])
X.q(67, "E", ["RC::Society"], "Hard", "What lesson do trolls think they teach?",
 steps(("Passage", ev(3, "Maybe next time they won’t be such obvious trollbait")),
       ("Choice", p("The ‘favour’ is teaching targets not to show themselves online again."))) + fin("E"),
 [("1", "Broader than the passage."), ("2", "Not the lesson."), ("3", "Not stated."), ("4", "Introspection is not the aim.")])

X.group("68-70", "Knowledge and the bomb", concept=RC)
X.q(68, "C", ["RC::Science"], "Medium", "Is science good, bad or neither?",
 steps(("Passage", ev(1, "the scientific method doesn’t filter for benevolence")),
       ("Choice", p("Science is neither moral nor immoral: amoral."))) + fin("C"),
 [("1", "Says it is not good; the passage says it is neutral."), ("2", "Not stated."), ("4", "Bohr says its goal is not universal truth."), ("5", "Opposite of the point.")])
X.q(69, "B", ["RC::Science"], "Medium", "Oppenheimer’s line settles it.",
 steps(("Passage", ev(1, "the deep things in science are not found because they are useful; they are found because it was possible to find them")),
       ("Choice", p("So ‘driven by utility’ is definitely not true."))) + fin("B"),
 [("1", "Bohr’s ‘removal of prejudices’."), ("3", "Bohr’s ‘basis for civilization’."), ("4", "‘not always comfortable’."), ("5", "‘To stop it, you would have had to stop physics.’")])
X.q(70, "A", ["RC::Science"], "Medium", "What drives scientists in the passage?",
 steps(("Choice", p("Scientists pursued physics ‘in all innocence’ of weapons; discovery follows from what can be found, not from its effects."))) + fin("A"),
 [("2", "‘do not care’ overstates."), ("3", "Not discussed."), ("4", "Not claimed."), ("5", "Responsibility is not discussed.")])

X.group("71-73", "Comparison and self-esteem", concept=RC)
X.q(71, "B", ["RC::Psychology"], "Medium", "Which systems does each comparison activate?",
 steps(("Passage", ev(4, "Temporal comparison activates the same reward circuits as social comparison but avoids the threat systems associated with social ranking")),
       ("Choice", p("Option 2."))) + fin("B"),
 [("1", "Reversed."), ("3", "Temporal avoids threat circuits."), ("4", "Reversed."), ("5", "Not discussed.")])
X.q(72, "A", ["RC::Psychology"], "Medium", "How do people with high self-esteem read upward comparison?",
 steps(("Passage", ev(1, "Individuals with high self-esteem are more likely to interpret upward comparison as informative rather than threatening")),
       ("Choice", p("Option 1: comparison becomes a chance to grow."))) + fin("A"),
 [("2", "‘must’ overstates."), ("3", "Reversed."), ("4", "The loop is for low self-esteem."), ("5", "Not stated.")])
X.q(73, "D", ["RC::Psychology"], "Medium", "Find the claim the passage never makes.",
 steps(("Choice", p("The passage never says people with high self-esteem don’t need temporal comparison."))) + fin("D"),
 [("1", "Mindset paragraph."), ("2", "Paragraph 2."), ("3", "‘selective comparison’."), ("5", "Paragraph 1.")])

X.group("74-75", "A poem about old newspapers", concept=p("Read a poem for what its images stand for; pick the option that explains the image without adding a story the poem doesn’t tell."))
X.q(74, "E", ["RC::Poetry"], "Hard", "What could hide in old newspapers?",
 steps(("Image", p("The stacked papers are alive with snakes that turn to look at the reader: buried stories that can rise up and confront the present."))) + fin("E"),
 [("1", "‘suppressed truths’ narrower than the image."), ("2", "Not about society’s voices."), ("3", "Decay of knowledge is not the image."), ("4", "The threat is now, not in future.")])
X.q(75, "A", ["RC::Poetry"], "Hard", "The speaker suggests getting rid of the pile.",
 steps(("Reading", p("Only option 1 talks of acting on the unsettling past; the others all advise avoiding it, which the closing line does not."))) + fin("A"),
 [("2", "Advises avoidance."), ("3", "Advises delusion."), ("4", "Advises against facing it."), ("5", "Advises avoidance.")])

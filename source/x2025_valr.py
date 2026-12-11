# -*- coding: utf-8 -*-
# XAT 2025: Verbal & Logical Ability (Q50–75).
import re
from fmt import steps, final, p, ev
from x2025 import X

RC = p("Answer from what the passage says, not from what sounds wise. Eliminate options that overstate (‘all’, ‘only’, ‘always’), that bring in ideas the passage never raises, or that swap its cause and effect.")
GRAM = p("Check each sentence for the usual traps: verbs that take no preposition (discuss, emphasise), fixed prepositions (good at, since + a point in time), fewer vs less, ‘who’ for people, and collective nouns such as ‘media’ that take plural verbs.")
PJ = p("Find the sentence that opens the topic, then chain by links: pronouns (‘it’, ‘their’, ‘that’), contrast words (‘But’), and phrases that need something before them (‘the final ingredient’, ‘also’).")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions or overstatement.")
DIR3 = "Read the following passage and answer the THREE questions that follow."
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")


def lst(t):
    """Re-flow a question made of lettered statements: intro, one statement per paragraph, then the question."""
    t = t.replace("F .", "F.").replace("\n\n—", "—")
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=[A-F]\. )", "\n\n", t)
    t = re.sub(r"\s(?=(?:Which of the following|From the options))", "\n\n", t)
    return t


X.q(50, "E", ["VA::Grammar"], "Easy", "Look for an extra or wrong preposition.",
 steps(("Wrong", p("B: ‘discussed the new project’ (discuss takes no ‘about’). C: ‘good at data interpretation’. E: ‘emphasized the need’ (no ‘on’ after the verb).")),
       ("Right", p("A, D and F are correct."))) + fin("E"),
 [("1", "B and C are wrong."), ("2", "B and C are wrong."), ("3", "C and E are wrong."), ("4", "B and C are wrong.")], q=lst(X.text(50)), concept=GRAM)
X.q(51, "D", ["VA::Grammar"], "Easy", "Countable nouns, points in time, and pronouns for people.",
 steps(("Wrong", p("A: ‘fewer cars’ (cars are countable). C: ‘since Monday’ for a starting point. E: ‘the girl who won’ is the standard choice for a person.")),
       ("Right", p("B, D and F (‘media’ is plural) are correct."))) + fin("D"),
 [("1", "E uses ‘that’ for a person."), ("2", "A needs ‘fewer’."), ("3", "C and E are wrong."), ("5", "A and E are wrong.")], q=lst(X.text(51)), concept=GRAM)
X.q(52, "E", ["VA::Fill_in_the_Blanks"], "Medium", "The passage accuses adults of a double standard.",
 steps(("Blanks 1–2", p("‘each successive generation … forget what it feels like to be young’.")),
       ("Blank 3", p("‘most adults’ looking back on their youth.")),
       ("Blank 4", p("Excusing their own past while condemning the young is ‘hypocritically’ sounding the alarm."))) + fin("E"),
 [("1", "‘carefully’ misses the double standard."), ("2", "‘old … older’ make no sense."), ("3", "‘naturally’ misses the criticism."), ("4", "‘cautiously’ misses it too.")])
X.q(53, "D", ["VA::Para_Jumble"], "Medium", "‘The final ingredient’ opens; ‘Their inhabitants’ needs ecosystems before it.",
 steps(("Order", p("B names energy as the last need. A: on Europa it won’t be sunlight. E: that is a problem. C: on Earth nearly all life depends on photosynthesis, even deep-ocean ecosystems. D: their inhabitants use chemicals made by sunlit surface life."))) + fin("D"),
 [("1", "D cannot open."), ("2", "E needs a problem before it."), ("3", "A’s ‘Whatever that might be’ needs B."), ("5", "E cannot open.")],
 q=lst(X.text(53)), concept=PJ)
X.q(54, "C", ["LR::Critical_Reasoning"], "Medium", "Strength is known only by resisting.",
 steps(("Point", p("We learn the strength of temptation, of an army or of the wind only by resisting it.")),
       ("Conclusion", p("So until our beliefs are tested, we don’t know what they really are."))) + fin("C"),
 [("1", "‘Judge ourselves’ goes beyond the passage."), ("2", "Labels are not the subject."), ("4", "‘Most of the population’ overstates it."),
  ("5", "Reverses the logic: knowing temptation comes from resisting it.")], concept=CR)
X.q(55, "B", ["VA::Para_Jumble"], "Hard", "‘Into the uncompromising environment came …’ opens with a setting; the Belgian detail closes.",
 steps(("Order", p("C introduces the euro as a shock. E: Germany shaped the entry tests to keep Italy out. A: the tests looked impossible for Italy. D: but Spain’s move made Prodi push for entry. B: Belgium’s debt and a special tax helped."))) + fin("B"),
 [("1", "‘Also’ in B needs a helping factor before it."), ("3", "D’s ‘But’ needs the obstacle first."), ("4", "A must come before D."), ("5", "B cannot come second.")],
 q=lst(X.text(55)), concept=PJ)
X.q(56, "E", ["LR::Critical_Reasoning"], "Medium", "Art says the unsayable without saying it.",
 steps(("Point", p("Art exists so that what cannot be put into words can still be expressed.")),
       ("Inference", p("Option 5: art expresses what humans cannot communicate in words."))) + fin("E"),
 [("1", "Art keeps the mystery, it doesn’t unfold it."), ("2", "Art does express it, indirectly."), ("3", "Not about unintelligible language."),
  ("4", "Not discussed.")], concept=CR)
X.q(57, "E", ["LR::Critical_Reasoning"], "Medium", "Why are bored employees ignored?",
 steps(("Chain", p("Bored employees still produce good results, and their complaints are ignored.")),
       ("Inference", p("Good results lead organisations to overlook their state of mind."))) + fin("E"),
 [("1", "The listlessness is around bored employees, not good performers as such."), ("2", "Urgency is not stated."), ("3", "Mixes up the passage’s terms."),
  ("4", "‘Must’ overstates it.")], concept=CR)
X.q(58, "A", ["VA::Visual_Interpretation"], "Medium", "Compare the two thought bubbles.",
 steps(("The cartoon", p("The boy thinks the dog is simply joyful; the dog thinks it is shouldering the boy’s sadness.")),
       ("Message", p("Each reads the other through his own assumptions, and both may be wrong."))) + fin("A"),
 [("2", "Duty is not the point."), ("3", "Romanticises the dog’s burden."), ("4", "‘Mostly arbitrary’ overstates it."), ("5", "About reading others, not identity.")],
 q="A cartoon shows a boy throwing a ball for his dog. The boy’s thought bubble reads: “I love how he finds joy in the simple things.” The dog, bounding after the ball, thinks: “The emotional burden of alleviating his depression is crushing me.” (Cartoon by Tom Toro, originally published in The New Yorker on November 18, 2024.)\n\nWhich of the following options BEST explains the underlying message depicted in the cartoon?",
 concept=CR)

X.group("59-61", "Why we laugh", directions=DIR3, concept=RC)
X.q(59, "B", ["VA::Reading_Comprehension"], "Medium", "‘Laughter has no greater foe than emotion.’",
 steps(("Meaning", ev(2, "Indifference is its natural environment, for laughter has no greater foe than emotion") +
        p("A calm, unmoved observer can see the comic; one who is emotionally involved cannot."))) + fin("B"),
 [("1", "Context is not the issue."), ("3", "Not about edgy comedy."), ("4", "Takes ‘disturbing’ literally."), ("5", "Reverses the idea.")])
X.q(60, "E", ["VA::Reading_Comprehension"], "Hard", "Who needs the ‘anesthesia’: the laughing observer or the experience?",
 steps(("Passage", ev(2, "the comic demands something like a momentary anesthesia of the heart") +
        p("The numbing is in the observer. Option 5 shifts it to the experiences, and adds ‘only’.")),
       ("Others", p("A, B, C and D are all close restatements of the passage."))) + fin("E"),
 [("1", "Stated."), ("2", "Stated: objects are funny through resemblance to man."), ("3", "Stated: emotion is laughter’s foe."), ("4", "Stated in the opening.")])
X.q(61, "A", ["VA::Reading_Comprehension"], "Medium", "Step back from life and ‘many a drama will turn into a comedy’.",
 steps(("Link", p("Close sympathy makes life grave; detached viewing makes it comic. Option 1 says the same in film terms."))) + fin("A"),
 [("2", "Not the passage’s idea."), ("3", "Says nothing about detachment."), ("4", "Self-mockery is not discussed."), ("5", "Escape is not the theme.")])

X.group("62-64", "Character skills and success", concept=RC)
X.q(62, "A", ["VA::Reading_Comprehension"], "Medium", "Character = acting on values over instincts.",
 steps(("Passage", p("Personality is our tendency; character is our capacity to put values above instincts and to transcend that tendency.")),
       ("Choice", p("Option 1 restates this."))) + fin("A"),
 [("2", "‘Always’ overstates it."), ("3", "The passage keeps both in play."), ("4", "Nothing is abandoned."), ("5", "Principles need not clash with personality.")])
X.q(63, "C", ["VA::Reading_Comprehension"], "Medium", "Which claim is backed by the study and the close?",
 steps(("Evidence", p("Profits grew 30% over two years with character training, nearly triple the cognitive gain, and the author urges everyone to build these skills.")),
       ("Inference", p("Lasting success needs strong character skills."))) + fin("C"),
 [("1", "‘Always reactive’ overstates."), ("2", "The author says knowing is not enough."), ("4", "Compensation is not claimed."), ("5", "Belief is not mentioned.")])
X.q(64, "C", ["VA::Reading_Comprehension"], "Medium", "They learned to anticipate, not react.",
 steps(("Passage", p("Founders anticipated market changes, created new products and stayed resilient when money was short.")),
       ("Choice", p("All of this is preparation for an uncertain future, which covers more than option 5’s single point."))) + fin("C"),
 [("1", "Not the reason given."), ("2", "Not argued."), ("4", "Not argued."), ("5", "One of the effects, not the overall reason.")])

X.group("65-67", "In-groups and out-groups", directions=DIR3, concept=RC)
X.q(65, "D", ["VA::Reading_Comprehension"], "Easy", "What do both species do, by whatever means?",
 steps(("Common ground", p("Rodents (by smell) and humans (by culture) both sort others into in-group and out-group."))) + fin("D"),
 [("1", "Only rodents rely on pheromones."), ("2", "Not discussed."), ("3", "Humans go beyond kin."), ("5", "Hostility is said of chimps.")])
X.q(66, "E", ["VA::Reading_Comprehension"], "Medium", "Human group identity depends on circumstance.",
 steps(("Meaning", p("Unlike other animals, humans form ‘us and them’ by culture and chance: where and when they live.")),
       ("Choice", p("Option 5."))) + fin("E"),
 [("1", "Too narrow."), ("2", "Not in the passage."), ("3", "Off-topic."), ("4", "Change over time alone misses place and situation.")])
X.q(67, "D", ["VA::Reading_Comprehension"], "Medium", "Which battle moves him depends on where he grew up.",
 steps(("Example", p("Had his family stayed in Russia, he would be moved by Stalingrad instead of Pearl Harbor.")),
       ("Meaning", p("How we feel about events follows our emotional ties to them."))) + fin("D"),
 [("1", "History isn’t being interpreted erratically."), ("2", "Lineage is the point he rejects."), ("3", "Too sweeping."), ("5", "Off-topic.")])

X.group("68-70", "Greedy work and the pay gap", directions=DIR3, concept=RC)
X.q(68, "B", ["VA::Reading_Comprehension"], "Easy", "Look for the sweeping claim.",
 steps(("Option 2", p("‘The root of all problems in the world’ goes far beyond a passage about jobs and pay."))) + fin("B"),
 [("1", "Follows from on-call vs flexible roles."), ("3", "Women still pursue demanding careers."), ("4", "Greedy work is the passage’s subject."),
  ("5", "Greedy jobs pay disproportionately more.")])
X.q(69, "C", ["VA::Reading_Comprehension"], "Medium", "Define greedy work as the passage does.",
 steps(("Passage", p("Jobs with long hours and little flexibility pay disproportionately more; the associate who goes to every meeting gets the bonus.")),
       ("Choice", p("Option 3."))) + fin("C"),
 [("1", "‘Only’ overstates."), ("2", "Reverses cause and effect."), ("4", "Corporations are not blamed."), ("5", "Prescribes, not stated.")])
X.q(70, "B", ["VA::Reading_Comprehension"], "Medium", "The last lines link greedy work, couple equity and gender norms.",
 steps(("Summary", p("Greedy work pushes couples to specialise; inherited norms put the care role on women, and the pay gap persists."))) + fin("B"),
 [("1", "Not about fame."), ("3", "‘Single most important’ overstates."), ("4", "No ‘men’s club’ is described."), ("5", "‘Most formidable enemy’ overstates.")])

POEM = X.G["71-72"]["text"].split("Comprehension:", 1)[1].strip()
POEM = "<p>" + "<br>".join(x.strip() for x in POEM.split("\n\n") if x.strip()) + "</p>"
X.group("71-72", "The ceiling fan", context=POEM, directions="Read the following poem and answer the TWO questions that follow.",
 concept=p("Read the images literally first (a shaking fan, ‘hot ideas’, ‘crazy eyes’), then ask what feeling they build together."))
X.q(71, "B", ["VA::Reading_Comprehension"], "Medium", "The fan shakes, strains and wants to fly loose.",
 steps(("Images", p("A fan set too high, trembling; someone whose presence heats the room; the fan dreaming of breaking free.")),
       ("Theme", p("Rising unease and fear as stability slips."))) + fin("B"),
 [("1", "No balance is restored."), ("3", "No argument is staged."), ("4", "Escape is not the focus."), ("5", "No quest for self.")])
X.q(72, "E", ["VA::Reading_Comprehension"], "Medium", "Why must the room be ‘cooled down’?",
 steps(("Meaning", p("The person’s charged ideas raise the temperature: the room is tense, and the fan must work harder to calm it."))) + fin("E"),
 [("1", "Too literal."), ("2", "Ignores the strain and unease."), ("3", "Self-doubt is not suggested."), ("4", "‘Hostile’ and ‘unwelcomed’ go too far.")])

X.group("73-75", "Meritocracy and equal opportunity", concept=RC)
X.q(73, "A", ["VA::Reading_Comprehension"], "Medium", "Look for the option that contradicts the complaint the passage reports.",
 steps(("Passage", p("Critics say the wealthy pass on advantages and rig the system, turning meritocracy into a hereditary aristocracy.")),
       ("Option 1", p("Says wealth cannot undermine meritocracy: the opposite."))) + fin("A"),
 [("2", "Stated."), ("3", "Stated."), ("4", "Stated in the opening."), ("5", "Stated at the end.")])
X.q(74, "B", ["VA::Reading_Comprehension"], "Hard", "The complaint is about the gap between ideal and practice.",
 steps(("Passage", p("Advantages are passed on, and institutions that claim to select on merit favour the well-connected.")),
       ("Conclusion", p("In an unequal society, attempts at meritocracy end up reproducing inequality."))) + fin("B"),
 [("1", "‘Utopian’ is not the passage’s word or idea."), ("3", "Not discussed."), ("4", "People do understand it; they disagree on what it needs."),
  ("5", "Speculation.")])
X.q(75, "A", ["VA::Reading_Comprehension"], "Medium", "Why do defenders say affirmative action is needed?",
 steps(("Passage", p("It is needed to make equal opportunity real for groups that faced discrimination or disadvantage.")),
       ("Problem they see", p("A purely meritocratic system ignores those initial disadvantages."))) + fin("A"),
 [("2", "The rich-rigging complaint is a different one."), ("3", "Rewarding outcomes isn’t their objection."), ("4", "‘Intentionally’ goes too far."),
  ("5", "Too vague: the passage points to unequal starting points.")])

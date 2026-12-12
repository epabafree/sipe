# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 1: Verbal Ability & Logical Reasoning (Q1–34).
from fmt import steps, final, p
from xcl1 import X

RC = p("Answer from what the passage says. Eliminate options that overstate, bring in ideas the passage never raises, or reverse its logic.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")
def rom(t):
    """Put roman-numbered statements on their own lines."""
    import re
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=(?:I|II|III|IV|V|VI|i|ii|iii|iv|v)\.\s?)", "\n\n", t)
    return re.sub(r"\s(?=(?:Assuming|Which of the|Read the|Choose the))", "\n\n", t)

X.group("1-4", "The Theory of Constraints", directions="Read the passage and answer questions 1 to 4.", concept=RC)
X.q(1, "B", ["VA::Reading_Comprehension"], "Easy", "TOC scales everything to the bottleneck, leaving faster areas idle.",
 steps(("Unlikely focus", p("Running every machine flat out is exactly what TOC rejects: it piles up inventory without raising throughput."))) + fin("B"),
 [("1", "TOC keeps operating expense low."), ("3", "It accepts idle workers for more sales."), ("4", "Its whole aim."), ("5", "Its centre.")])
X.q(2, "C", ["VA::Reading_Comprehension"], "Medium", "You can only find and fix a bottleneck if processes are well defined.",
 steps(("Essential", p("TOC works stage by stage on dependent events; without clearly defined processes there is no bottleneck to identify."))) + fin("C"),
 [("1", "That is the efficiency mindset TOC rejects."), ("2", "Low efficiency isn’t a precondition."), ("4", "TOC allows for statistical fluctuation."), ("5", "Inventory hurts the bottom line.")])
X.q(3, "C", ["VA::Reading_Comprehension"], "Easy", "‘Scale their entire production to the process … with the lowest capacity.’",
 steps(("Justified", p("C restates the core rule."))) + fin("C"),
 [("1", "TOC starts from the money-making measures."), ("2", "It doesn’t abandon schedules or predict precisely."), ("4", "It uses both principles."), ("5", "That describes the traditional model.")])
X.q(4, "E", ["VA::Reading_Comprehension"], "Medium", "Why can lower ‘efficiency’ raise profit?",
 steps(("Defence", p("System throughput is set by the slowest area, so running faster areas harder adds only inventory."))) + fin("E"),
 [("1", "TOC looks at the whole system."), ("2", "Extra inventory is a cost."), ("3", "TOC does care about operating expense."), ("4", "True but not the reason.")])
X.q(5, "D", ["VA::Fill_in_the_Blanks"], "Medium", "Qualia are claimed (‘so-called’) to be irreducible; an orthodoxy is later challenged.",
 steps(("Fit", p("supposedly irreducible; a touchstone for research; an orthodoxy challenged; a totemic (revered but unexamined) term."))) + fin("D"),
 [("1", "‘necessarily’ contradicts ‘so-called’."), ("2", "‘upheld’ doesn’t fit ‘for using’."), ("3", "‘championed for using’ is illogical."), ("5", "‘lauded’ clashes with the criticism.")])
X.q(6, "D", ["VA::Grammar"], "Easy", "zero in on; less than; check on.",
 steps(("Idioms", p("‘zeroed in on’, ‘less than twenty-five’, ‘checked on’."))) + fin("D"),
 [("1", "‘less to’ is wrong."), ("2", "‘less to’ is wrong."), ("3", "‘less to’ is wrong."), ("5", "‘zeroed in at’ is wrong.")])
X.q(7, "B", ["VA::Grammar"], "Easy", "‘Whether … or not’; ‘ferret out’; ‘at your own risk’.",
 steps(("Idioms", p("Whether, out, at."))) + fin("B"),
 [("1", "‘If … or not’ is loose; ‘for your own risk’ is wrong."), ("3", "‘ferret for’ isn’t idiomatic here."), ("4", "‘If … or not’."), ("5", "‘ferret for’.")])
X.q(8, "D", ["VA::Analogy"], "Medium", "Four pairs are a verb and its opposite.",
 steps(("Odd one", p("restrain/release, circumscribe/allow, control/liberate, upbraid/praise are verb antonyms. Circumspect/indiscreet are adjectives."))) + fin("D"),
 [("1", "Verb antonyms."), ("2", "Verb antonyms."), ("3", "Verb antonyms."), ("5", "Verb antonyms.")])

X.group("9-10", "Marvels in a natural history", directions="Read the passage and answer questions 9 and 10.", concept=RC)
X.q(9, "C", ["VA::Reading_Comprehension"], "Hard", "Superstitious narrations may shed light on Nature, but should be kept separate.",
 steps(("Inference", p("Effects attributed to superstition may partly reflect natural causes, yet such narrations must be ‘sorted by themselves’, not mixed with natural ones."))) + fin("C"),
 [("1", "Overstates."), ("2", "Not said."), ("4", "Not said."), ("5", "Reverses the relation.")])
X.q(10, "A", ["VA::Reading_Comprehension"], "Medium", "He justifies including marvels and superstition, with conditions.",
 steps(("Main concern", p("A defence of the work’s use of marvels and superstitious accounts."))) + fin("A"),
 [("2", "He defends it."), ("3", "The two reasons serve the defence."), ("4", "Too narrow."), ("5", "He doesn’t condemn it.")])
X.q(11, "E", ["LR::Critical_Reasoning"], "Medium", "No theory agrees with all facts, so the rule is dogma.",
 steps(("Agree", p("Then contradicting some experience is no reason, by itself, to replace a theory."))) + fin("E"),
 [("1", "Not about domains."), ("2", "Not discussed."), ("3", "Aristotle is mentioned only as origin."), ("4", "That defends replacement.")])
X.q(12, "D", ["LR::Critical_Reasoning"], "Medium", "The author calls the replacement rule dogma.",
 steps(("Challenge", p("A principled reason to replace theories (explaining strictly more facts) undercuts the charge of dogma."))) + fin("D"),
 [("1", "Doesn’t address replacement."), ("2", "Irrelevant."), ("3", "Irrelevant."), ("5", "Agrees with the author.")])
X.q(13, "B", ["VA::Fill_in_the_Blanks"], "Medium", "Such theories explain away what they cannot acknowledge.",
 steps(("Fit", p("explaining, or even acknowledging; they are whisked away; what our minds judged them to be; something consistent with materialist preconceptions."))) + fin("B"),
 [("1", "‘exempting’ makes no sense."), ("3", "‘rooted for’ is the opposite."), ("4", "‘incompatible with preconceptions’ reverses it."), ("5", "‘innovating’ doesn’t fit.")])
X.q(14, "D", ["LR::Logical_Deduction"], "Medium", "Perceptions depend on worldview; worldview comes from arranging perceptions by imagination.",
 steps(("I", p("Worldview is built from perceptions: follows.")), ("III", p("Imagination arranges them: follows.")), ("II, IV", p("Neither ‘every image’ nor ‘unlimited imagination’ is stated."))) + fin("D"),
 [("1", "Misses III."), ("2", "IV doesn’t follow."), ("3", "IV doesn’t follow."), ("5", "II and IV don’t follow.")], q=rom(X.text(14)))
X.q(15, "A", ["LR::Critical_Reasoning"], "Medium", "The claim: early parental contact matters less than thought.",
 steps(("Strengthen", p("Orphans without parental contact growing up well-adjusted supports it."))) + fin("A"),
 [("2", "Weakens it."), ("3", "‘Some’ prodigies is weak."), ("4", "About forgetting, not development."), ("5", "Doesn’t mention parents.")])
X.q(16, "B", ["LR::Critical_Reasoning"], "Medium", "Find evidence that a parent relationship matters.",
 steps(("Weaken", p("Well-balanced adults consistently had a stable parent relationship."))) + fin("B"),
 [("1", "Strengthens."), ("3", "Strengthens."), ("4", "Irrelevant."), ("5", "Not about parents specifically.")])
X.q(17, "C", ["VA::Reading_Comprehension"], "Hard", "EXCEPT question: find what is not implied.",
 steps(("Not implied", p("Secondary meanings do add weight to the matter dealt with; nothing says they don’t indicate the subject."))) + fin("C"),
 [("1", "Implied by ‘manifold implications’."), ("2", "Implied."), ("4", "Implied."), ("5", "Implied.")])
X.q(18, "C", ["LR::Critical_Reasoning"], "Medium", "Classical music raises spending; he stocks every price range.",
 steps(("Oversight", p("If classical music shifts buyers to expensive wines with fewer items, stocking more cheap items is a mistake."))) + fin("C"),
 [("1", "Not an oversight."), ("2", "Nothing about spending."), ("4", "Supports wide stock."), ("5", "Irrelevant.")])
X.q(19, "B", ["VA::Vocabulary"], "Hard", "Truculent (aggressive) rebels react to truisms; ‘tug at the heartstrings’.",
 steps(("Fit", p("no trouble understanding; truculent rebels; the truisms of the politician; a tug at the heartstrings."))) + fin("B"),
 [("1", "‘telic understanding’ is meaningless."), ("3", "Nonsense fits."), ("4", "‘torpid’ rebels don’t react violently."), ("5", "‘tryst understanding’.")])
X.q(20, "D", ["VA::Vocabulary"], "Medium", "tripped up; tinge (slant) his statement; trot out the truth.",
 steps(("Fit", p("He tripped up the witness; the witness had tried to tinge his statement; now he had to trot out the truth."))) + fin("D"),
 [("1", "‘trotted up’ isn’t idiomatic."), ("2", "‘tinged up’."), ("3", "‘trust out’."), ("5", "‘tied up the witness’ is literal.")])
X.q(21, "B", ["VA::Grammar"], "Hard", "‘then’ sits in parenthetical commas.",
 steps(("Punctuated", p("The greater the reliance on pre-capitalist economic relations, then, the more successful capitalism is in raising the rate of surplus value. Let us note that if the process of relying on household production were carried to its limit, the value of variable capital would disappear, and with it wage labor.")),
       ("Sequence", p(", , . , , ."))) + fin("B"),
 [("1", "Extra full stop."), ("3", "Colon and dash misplace the break."), ("4", "Too few marks."), ("5", "Semicolon misplaced.")],
 opts=[", . . , , , .", ", , . , , .", ": , - , . .", ", , . : .", ", , . ; ."],
 q="Some sentences are given below continuously. Identify the best sequence of punctuation marks (capitalisation has been ignored). In the options, each mark is listed in the order it would appear.\n\nthe greater the reliance on pre-capitalist economic relations then the more successful capitalism is in raising the rate of surplus value let us note that if the process of relying on household production were carried to its limit the value of variable capital would disappear and with it wage labor")
X.q(22, "B", ["VA::Fill_in_the_Blanks"], "Easy", "Parents tried to stop him, then gave up objecting.",
 steps(("Fit", p("dissuade me from …; ceased to remonstrate (protest)."))) + fin("B"),
 [("1", "‘convince from’ is wrong."), ("3", "‘persuade from’ is wrong."), ("4", "‘ceased to hamper’ needs an object."), ("5", "‘reason me from’.")],
 q="My parents wished to _________ me from taking up the project, but realising that my mind was made up ceased to ____________.\n\nThe option that best fills the blanks in the above sentence would be:")
X.q(23, "D", ["VA::Idioms"], "Medium", "Match each idiom to its context.",
 steps(("Odd", p("‘Haul over the coals’ means to scold severely, not to speed up a process."))) + fin("D"),
 [("1", "‘Half a bubble off plumb’ (a bit crazy) fits playful children."), ("2", "A square deal is a fair one."), ("3", "Police slang for checking a suspect."), ("5", "‘In the bag’: a deal sealed.")])
X.q(24, "B", ["VA::Para_Jumble"], "Hard", "Start with the contrast between the two ethics.",
 steps(("Order", p("IV contrasts justice with care; III (‘therefore’) draws the connection point; I explains mediated concern; II (‘So’) sums up both views."))) + fin("B"),
 [("1", "I can’t open."), ("3", "III needs IV."), ("4", "I can’t open."), ("5", "II summarises and must close.")], q=rom(X.text(24)))
X.q(25, "C", ["VA::Para_Jumble"], "Hard", "Event → reaction → analysts → quotes.",
 steps(("Order", p("IV names the PM and blames SaS; II her press conference; III the big question for analysts; V one analyst; I ‘But’ another analyst; VI ‘she said’ closes Kobzova’s quote."))) + fin("C"),
 [("1", "VI quotes Kobzova and must follow I."), ("2", "V can’t open."), ("4", "III needs the event first."), ("5", "I begins with ‘But’.")], q=rom(X.text(25)))
X.q(26, "D", ["LR::Critical_Reasoning"], "Medium", "The leap: party members’ views decide the president’s actions.",
 steps(("Assumption", p("The president from the party will follow the majority view of its members."))) + fin("D"),
 [("1", "Not needed."), ("2", "The claim is conditional on election."), ("3", "Not needed."), ("5", "Not needed.")])

X.group("27-28", "Do motives matter?", directions="Read the passage and answer questions 27 and 28.", concept=RC)
X.q(27, "A", ["VA::Reading_Comprehension"], "Easy", "It discusses a book’s structure, chapters and argument.",
 steps(("Source", p("A review of Sverdlik’s book."))) + fin("A"),
 [("2", "It describes a treatise."), ("3", "Not an opinion piece."), ("4", "No debate format."), ("5", "No interview.")])
X.q(28, "C", ["VA::Reading_Comprehension"], "Medium", "‘We don’t want to say motives always matter’, but some do.",
 steps(("Reply", p("Some motives (malice, racism) seem able to change rightness."))) + fin("C"),
 [("1", "Contradicts the passage."), ("2", "He gives his own view."), ("4", "‘Always’ is rejected."), ("5", "Not said.")])
X.q(29, "B", ["LR::Critical_Reasoning"], "Medium", "Improvements during the trial faded after it.",
 steps(("Consistent", p("Trial results overstate the treatment effect: the outcomes are upwardly biased."))) + fin("B"),
 [("1", "Attention from researchers, not fellow patients."), ("3", "Contradicts the data."), ("4", "No problem with the questionnaire is mentioned."), ("5", "Improvement was attributed to attention, not real tolerance.")])

X.group("30-31", "Stake and Blurb on reality", directions="Read the conversation and answer questions 30 and 31.", concept=RC)
X.q(30, "A", ["VA::Reading_Comprehension"], "Hard", "Blurb: all truths are compatible and form one whole.",
 steps(("Objection", p("iv says conflicting ideas can all be close to reality: Blurb holds that true answers cannot conflict."))) + fin("A"),
 [("2", "iii and v aren’t Stake’s claims."), ("3", "v isn’t Stake’s."), ("4", "i, ii are about reality vs experience."), ("5", "iii isn’t Stake’s.")], q=rom(X.text(30)))
X.q(31, "D", ["VA::Reading_Comprehension"], "Hard", "Stake: intelligence transforms raw experience; dream worlds are nearer reality than perceptual chaos.",
 steps(("Consistent", p("Dream worlds, built from transformed experience rather than raw perception, help us conceive reality."))) + fin("D"),
 [("1", "He says only ‘some’ are nearer desire."), ("2", "Not said."), ("3", "Experience supplies the materials."), ("5", "The universe is strange to the soul.")])

X.group("32-34", "Five reviews of a self-help book", directions="Read the reviews and answer questions 32 to 34.",
 context=X.G["32-34"]["text"].replace("numbers. A.", "letters.\n\nA.").replace(" B.\n\n", "\n\nB. ").replace(" C.\n\n", "\n\nC. ").replace(" D.\n\n", "\n\nD. ").replace("E.\n\n", "E. ").replace("A.\n\n", "A. "),
 concept=RC)
REV = ["Review A", "Review B", "Review C", "Review D", "Review E"]
X.q(32, "D", ["VA::Reading_Comprehension"], "Medium", "Who judges this book on its own merits?",
 steps(("Objective", p("D notes the changes and the jargon but judges it well-researched: balanced and specific."))) + fin("D"),
 [("1", "Praises it by contrast with ‘most other self-help books’."), ("2", "Damns it as one of its ‘ilk’."), ("3", "Fixed on the original."), ("5", "About Carnegie, not the book.")], opts=REV)
X.q(33, "C", ["VA::Reading_Comprehension"], "Medium", "‘Incomprehensible to the ordinary reader.’",
 steps(("Assumption", p("C assumes the readers are ordinary people put off by jargon."))) + fin("C"),
 [("1", "No readership assumption."), ("2", "About the genre."), ("4", "Mentions jargon without assuming readers."), ("5", "Lists famous fans.")], opts=REV)
X.q(34, "E", ["VA::Reading_Comprehension"], "Easy", "Praise for Carnegie, nothing on the new book.",
 steps(("Eulogy", p("E celebrates Carnegie’s influence without reviewing the book."))) + fin("E"),
 [("1", "Reviews content."), ("2", "Critical."), ("3", "Critical."), ("4", "Reviews content.")], opts=REV)

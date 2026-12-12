# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 2: English Language Ability & Logical Reasoning (Q26–57).
import re
from fmt import steps, final, p
from xcl2 import X

RC = p("Answer from what the passage says. Eliminate options that overstate, bring in ideas the passage never raises, or reverse its logic.")
CR = p("Pin down the conclusion and the evidence; the right answer bridges or breaks the gap between them.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")
def rom(t):
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=(?:I|II|III|IV|V|i|ii|iii|iv|v|A|B|C|D|E)\.\s)", "\n\n", t)
    return re.sub(r"\s(?=(?:Which of the|Read the sentences given|According to))", "\n\n", t)
def split(gid, marker):
    t = X.G[gid]["text"]; i = t.find(marker)
    return t[i + len(marker):].strip()

X.q(26, "D", ["LR::Critical_Reasoning"], "Hard", "From smaller white areas to the hippocampus governing aesthetics.",
 steps(("Assumptions", p("III: the white area (a distinguishing feature) measures aesthetic sense. IV: the artisans were trained alike, so skill doesn’t explain the difference.")),
       ("Not needed", p("I and V are too strong; II is narrower than III."))) + fin("D"),
 [("1", "I is too strong."), ("2", "V isn’t assumed."), ("3", "II is too specific."), ("5", "I is too strong.")], q=rom(X.text(26)))
X.q(27, "B", ["VA::Idioms"], "Easy", "Low-hanging fruit: the easiest target.", steps(("Inference", p("This group is easy to sell to."))) + fin("B"),
 [("1", "Not about profit."), ("3", "Not implied."), ("4", "Not implied."), ("5", "Not implied.")])
X.q(28, "E", ["VA::Grammar"], "Medium", "Ability and past fact, in parallel.",
 steps(("Fit", p("‘never could, and never did, take such measures’: both pair with the bare verb ‘take’."))) + fin("E"),
 [("1", "‘never had take’ is wrong."), ("2", "‘never had take’."), ("3", "‘would have take’."), ("4", "‘has take’.")])
X.q(29, "B", ["VA::Analogy"], "Easy", "Four pairs are opposites.",
 steps(("Odd", p("Eloquent and irascible (quick-tempered) aren’t opposites."))) + fin("B"),
 [("1", "Opposites."), ("3", "Opposites."), ("4", "Opposites."), ("5", "Opposites.")])
X.q(30, "A", ["LR::Critical_Reasoning"], "Medium", "Fatal and non-fatal rates move oppositely.",
 steps(("Inference", p("Looking at only one kind of injury would mislead, so a study should consider both."))) + fin("A"),
 [("2", "A possible cause, not an inference."), ("3", "Not supported."), ("4", "Speculation."), ("5", "Not supported.")])
X.q(31, "D", ["VA::Grammar"], "Easy", "Third conditional: had + past participle, would have + past participle.",
 steps(("Correct", p("If only he had started … he would have met the deadline by now."))) + fin("D"),
 [("1", "‘will meet’."), ("2", "‘had been starting’, ‘will’."), ("3", "‘will start’."), ("5", "‘shall have’.")])
X.q(32, "E", ["VA::Para_Jumble"], "Medium", "Objective → working capital → so reduce it → it’s mostly inventory → hence cut inventory.",
 steps(("Order", p("D, A, E, C, B."))) + fin("E"), [("1", "A can’t open."), ("2", "E must precede C."), ("3", "C can’t open."), ("4", "C can’t open.")], q=rom(X.text(32)))
X.q(33, "C", ["VA::Para_Jumble"], "Medium", "Define, describe the old flows, contrast with today.",
 steps(("Order", p("IV, II, III, I, V."))) + fin("C"), [("1", "IV must introduce."), ("2", "II before III."), ("4", "IV first."), ("5", "I needs context.")], q=rom(X.text(33)))

X.group("34-35", "Custom and character", context=split("34-35", "34-35 "), directions="Read the passage and answer questions 34 and 35.", concept=RC)
X.q(34, "C", ["VA::Reading_Comprehension"], "Hard", "Custom touches only matters of small moment; the perversion of sentiment is not great.",
 steps(("Central idea", p("Core standards of conduct are not much altered by custom."))) + fin("C"),
 [("1", "A minor point."), ("2", "He says the perversion isn’t great."), ("4", "Prescriptive."), ("5", "Opposite.")])
X.q(35, "B", ["VA::Reading_Comprehension"], "Hard", "He holds that truth and justice are expected of everyone and custom changes little.",
 steps(("Disagree", p("i (norms from personal experience), ii (identical everywhere) and iii (custom as an individual state of mind) all clash with his view; iv fits it."))) + fin("B"),
 [("1", "Misses iii."), ("3", "iv agrees."), ("4", "Misses ii."), ("5", "iv agrees.")], q=rom(X.text(35)))

X.group("36-37", "Real and sensual objects", context=split("36-37", "36 - 37 "), directions="Read the passage and answer questions 36 and 37.", concept=RC)
X.q(36, "D", ["VA::Reading_Comprehension"], "Hard", "Only one statement is true.",
 steps(("True", p("The sensual zebra stays before us even though the real zebra withdraws."))) + fin("D"),
 [("1", "That is said of sensual objects."), ("2", "Phenomena, not real objects."), ("3", "Moods are allowed."), ("5", "Profiles are needed.")])
X.q(37, "A", ["VA::Reading_Comprehension"], "Hard", "Buffered causation dams sensual interactions.",
 steps(("Accordance", p("I matches; II overreaches; III misstates (real objects are deprived of causal links, they don’t ‘deny’ them)."))) + fin("A"),
 [("2", "II overreaches."), ("3", "Both fail."), ("4", "III fails."), ("5", "III fails.")], q=rom(X.text(37)))
X.q(38, "B", ["LR::Critical_Reasoning"], "Medium", "The bias: mothers judged less competent.",
 steps(("Doesn’t support", p("Women allowed part-time but barred from management is a policy about hours, not a judgement of mothers’ competence."))) + fin("B"),
 [("1", "Supports it."), ("3", "Supports it."), ("4", "Caregiver bias."), ("5", "Supports it.")])
X.q(39, "B", ["LR::Critical_Reasoning"], "Medium", "Claim: time off doesn’t hurt and even helps.",
 steps(("Weaken", p("If 24/7 availability is essential to get ahead, time off hurts."))) + fin("B"),
 [("1", "Describes expectations only."), ("3", "A belief, not an effect."), ("4", "Neutral."), ("5", "A doesn’t weaken.")])
X.q(40, "D", ["LR::Critical_Reasoning"], "Medium", "Intrinsic factors: growth and achievement.",
 steps(("Motivates", p("A greater challenge (more expected output) taps achievement."))) + fin("D"),
 [("1", "Environmental."), ("2", "Removes challenge."), ("3", "Fear."), ("5", "Environmental.")])
X.q(41, "E", ["LR::Critical_Reasoning"], "Hard", "Openly structured incentives vs hidden kickbacks.",
 steps(("Least corrupt", p("A contingency fee and student-linked incentives align with the client’s or student’s interest."))) + fin("E"),
 [("1", "A hidden payment."), ("2", "Only part."), ("3", "Conflict of interest."), ("4", "Only part.")])
X.q(42, "A", ["VA::Para_Jumble"], "Hard", "Paradox → example → it’s backward → explanation → Smith’s world.",
 steps(("Order", p("A, E, B, C, D."))) + fin("A"), [("2", "B needs E."), ("3", "C needs B."), ("4", "E needs A."), ("5", "B can’t open.")], q=rom(X.text(42)))
X.q(43, "C", ["LR::Critical_Reasoning"], "Medium", "The argument assumes customers will buy tetra packs.",
 steps(("Weaken", p("If customers refuse tetra-pack milk, stocking it doesn’t make business sense."))) + fin("C"),
 [("1", "Irrelevant."), ("2", "Supply, not demand."), ("4", "Still buys some."), ("5", "Long-run savings may cover it.")])
X.q(44, "B", ["LR::Critical_Reasoning"], "Easy", "One bad visit → never again.",
 steps(("Method", p("She generalises her future behaviour from one instance."))) + fin("B"),
 [("1", "No."), ("3", "Reversed."), ("4", "Not inevitable."), ("5", "Not assumed.")],
 q=X.text(44).replace("Mrs. visits", "Mrs. X visits"))
X.q(45, "D", ["LR::Critical_Reasoning"], "Medium", "Claim: a degree doesn’t ensure success.",
 steps(("Support", p("If the successful respondents owed their success to family business, the degree did even less."))) + fin("D"),
 [("1", "Restates."), ("2", "Weakens it."), ("3", "Muddies the data."), ("5", "Irrelevant.")])

X.group("46-48", "Moral scepticism", context=split("46-48", "46 - 48 "), directions="Read the passage and answer questions 46 to 48.", concept=RC)
X.q(46, "A", ["VA::Reading_Comprehension"], "Hard", "Sceptics shift the burden of proof onto anyone making a positive claim.",
 steps(("Example", p("I: whoever claims there is fire must show the smoke."))) + fin("A"),
 [("2", "III shifts the burden the wrong way."), ("3", "V asks for one case, not a justification."), ("4", "II is an ordinary inference."), ("5", "IV is about action.")], q=rom(X.text(46)))
X.q(47, "E", ["VA::Reading_Comprehension"], "Medium", "The third paragraph.",
 steps(("Inferred", p("Dogmatic scepticism makes a universal claim against common sense, so it seems to carry the burden of proof."))) + fin("E"),
 [("1", "They deny justification outright."), ("2", "They can, not must."), ("3", "Not said."), ("4", "Not said.")])
X.q(48, "C", ["VA::Vocabulary"], "Easy", "Scepticism need not spoil substantive beliefs.", steps(("Meaning", p("‘infect’ = corrupt."))) + fin("C"),
 [("1", "Positive."), ("2", "Wrong sense."), ("4", "Close but weaker."), ("5", "Not the sense.")])
X.q(49, "B", ["VA::Vocabulary"], "Easy", "A philistine is hostile to culture.", steps(("Opposite", p("Civilized."))) + fin("B"),
 [("1", "Majestic."), ("3", "Similar."), ("4", "Unrelated."), ("5", "Unrelated.")])
X.q(50, "D", ["VA::Vocabulary"], "Medium", "Amnesty: an official pardon.",
 steps(("Except", p("Pardon, absolution, reprieve and forgiveness are close; mercy is a quality, not the act."))) + fin("D"),
 [("1", "Synonym."), ("2", "Synonym."), ("3", "Close."), ("5", "Close.")])
X.group("51-51", "Positional objectivity", directions="Read the passage and answer question 51.", concept=RC)
X.q(51, "D", ["VA::Reading_Comprehension"], "Hard", "Positionally objective: anyone in that position would judge the same.",
 steps(("Instances", p("I: fans’ elation and disappointment depend on their side. II: patriot and mother are two positions. III is a universally objective judgement."))) + fin("D"),
 [("1", "II also fits."), ("2", "I also fits."), ("3", "III is universal."), ("5", "I and II fit.")], q=rom(X.text(51)))
X.q(52, "D", ["VA::Summary"], "Medium", "Outside opinion has become our yardstick, showing low intellectual self-confidence.",
 steps(("Summary", p("D captures both the yardstick and the cause."))) + fin("D"),
 [("1", "Misses the cause."), ("2", "Too strong."), ("3", "Misses the yardstick."), ("5", "Distorts.")])
X.q(53, "D", ["VA::Summary"], "Medium", "Both families are beyond public criticism.",
 steps(("Summary", p("Their political and economic stature shields them from criticism."))) + fin("D"),
 [("1", "Vague."), ("2", "Too strong."), ("3", "Deference, not respect."), ("5", "Wider than the passage.")])
X.q(54, "C", ["LR::Critical_Reasoning"], "Medium", "The argument: no harm to straight marriage.",
 steps(("Strengthen", p("C directly supports the no-effect claim."))) + fin("C"),
 [("1", "Off-topic."), ("2", "A rights argument."), ("4", "Different claim."), ("5", "Different claim.")])
X.q(55, "D", ["LR::Critical_Reasoning"], "Medium", "The argument: perfection and beauty imply a designer.",
 steps(("Weaken", p("Natural selection explains both function and beauty without a designer."))) + fin("D"),
 [("1", "The argument concedes that."), ("2", "Same."), ("3", "Strengthens."), ("5", "Weaker than D.")])
X.q(56, "E", ["LR::Critical_Reasoning"], "Medium", "Weaken ‘modern medicine is better’.",
 steps(("Weaken", p("If traditional medicine has no side effects while modern drugs have documented dangers, the comparison tips."))) + fin("E"),
 [("1", "Age isn’t testing."), ("2", "Strengthens."), ("3", "Vague."), ("4", "Lawsuits on some drugs.")])
X.q(57, "A", ["VA::Vocabulary"], "Easy", "About to happen.", steps(("Word", p("imminent."))) + fin("A"),
 [("2", "Distinguished."), ("3", "Inherent."), ("4", "Implied."), ("5", "To draw out.")])

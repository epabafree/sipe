# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 2: Decision Making (Q1–25).
from fmt import steps, final, table, p
from xcl2 import X

def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
PEOPLE = p("Prefer actions that address the real cause through proper channels, are proportionate, and keep relationships workable.")
STRAT = p("Use only facts in the case. The answer must follow from what the case says, not from outside knowledge or wishful thinking.")
D = lambda a, b: f"Answer questions {a} and {b} based on the case." if b - a == 1 else f"Answer questions {a} to {b} based on the case."

X.group("1-2", "An out-of-turn house allotment", directions=D(1, 2), concept=PEOPLE)
X.q(1, "D", ["DM::People_Management"], "Medium", "It isn’t clear who influenced the allotment.",
 steps(("Best", p("Raise it with his superior and the VP to whom the Administrative Department reports: the right channel, aimed at fixing the system."))) + fin("D"),
 [("1", "Accuses someone without proof."), ("2", "Hasty and accusatory."), ("3", "Burns his bridges."), ("5", "Revenge, not resolution.")])
X.q(2, "C", ["DM::People_Management"], "Easy", "A valid reason must fit the stated criteria (seniority and need).",
 steps(("Valid", p("An urgent medical need is a legitimate exception under ‘need’."))) + fin("C"),
 [("1", "Favouritism."), ("2", "Not a stated criterion."), ("4", "Would explain Ahuja’s wait, not the juniors’ allotment."), ("5", "Favouritism.")])

X.group("3-7", "A consumer electronics brand loses its way", directions=D(3, 7), concept=STRAT)
X.q(3, "B", ["DM::Strategy"], "Medium", "Strong technology, weak marketing.",
 steps(("Best", p("It relied on technology over distribution and marketing, and people stopped linking the brand with high-end technology."))) + fin("B"),
 [("1", "Price wasn’t said to distort perception."), ("3", "Not the main cause."), ("4", "Describes rivals, not Rexco’s failing."), ("5", "A symptom, not an explanation.")])
X.q(4, "C", ["DM::Strategy"], "Medium", "Which factor is never mentioned?",
 steps(("Missing", p("Scale, distribution, Indianised products and brand image all appear; sales promotions and discounts don’t."))) + fin("C"),
 [("1", "Mentioned for Rideocon."), ("2", "Mentioned."), ("4", "Mentioned (EyeQ)."), ("5", "Mentioned (the survey).")])
X.q(5, "C", ["DM::Strategy"], "Medium", "The plan depends on Rideocon’s outsourcing performance.",
 steps(("Weakest point", p("A poor record as an outsourcing partner directly threatens the arrangement."))) + fin("C"),
 [("1", "Indirect."), ("2", "Helps the plan."), ("4", "Past, vague."), ("5", "Sales strength helps distribution.")])
X.q(6, "C", ["DM::Strategy"], "Hard", "It tried consultants, new ranges, ads, restructuring, outsourcing…",
 steps(("Inference", p("The real challenge was having to roll out strategy after strategy to recover."))) + fin("C"),
 [("1", "Only one part."), ("2", "Not discussed."), ("4", "Not said to be the main challenge."), ("5", "One of many steps.")])
X.q(7, "A", ["DM::Strategy"], "Medium", "Rexco first sold European-style sets; the later ‘Indianise’ push admits it.",
 steps(("Correct", p("Rexco began with a global approach while the Koreans targeted Indian tastes."))) + fin("A"),
 [("2", "Not stated."), ("3", "It neglected CRTs."), ("4", "Not a comparison."), ("5", "Not stated.")])

X.group("8-9", "Reforming a state electricity board", directions=D(8, 9), concept=STRAT)
X.q(8, "D", ["DM::Strategy"], "Medium", "The board had no funds of its own.",
 steps(("Best", p("Partnerships to fund new generation projects."))) + fin("D"),
 [("1", "Doesn’t add capacity."), ("2", "Doesn’t add capacity."), ("3", "Cuts demand, not adds supply."), ("5", "Efficiency, not new capacity.")])
X.q(9, "E", ["DM::Strategy"], "Easy", "Woes = transmission losses and lost revenue.",
 steps(("Odd one", p("Leakage, theft, arrears and unmetered supply all hit revenue; ‘lack of awareness’ is vague and not tied to losses."))) + fin("E"),
 [("1", "T&D loss."), ("2", "Revenue loss."), ("3", "Revenue loss."), ("4", "Revenue loss.")])

X.group("10-11", "Leave for two weddings", directions=D(10, 11), concept=PEOPLE)
X.q(10, "A", ["DM::Ethics"], "Medium", "Extra leave only for emergencies; a wedding isn’t one.",
 steps(("Best", p("Grant their balances, 7 and 17 days: fair to everyone and within the policy."))) + fin("A"),
 [("2", "Breaks the policy."), ("3", "Breaks the policy."), ("4", "Arbitrary."), ("5", "Unfair to others.")])
X.q(11, "A", ["DM::Ethics"], "Easy", "Justify it by the policy.",
 steps(("Best", p("A celebration isn’t an emergency, so the policy applies."))) + fin("A"),
 [("2", "He didn’t grant extra leave."), ("3", "He didn’t."), ("4", "Contradicts his decision."), ("5", "Not what happened.")])

X.group("12-13", "Reviving a cult motorcycle", directions=D(12, 13), concept=STRAT)
X.q(12, "C", ["DM::Strategy"], "Medium", "Fans love the bike’s classic look.",
 steps(("Risky", p("A sleek, aerodynamic redesign would destroy the instantly recognisable build fans value."))) + fin("C"),
 [("1", "Reliability helps."), ("2", "Fixes a complaint."), ("4", "Quality helps."), ("5", "Efficiency helps.")])
X.q(13, "E", ["DM::Strategy"], "Easy", "Change to attract new buyers without losing old ones.",
 steps(("Challenge", p("Modernise without losing the bike’s unique identity."))) + fin("E"),
 [("1", "Half the problem."), ("2", "Half."), ("3", "Half."), ("4", "Not mentioned.")])

X.group("14-15", "A campaign with ultra-thin models", directions=D(14, 15), concept=PEOPLE)
X.q(14, "E", ["DM::Ethics"], "Medium", "Balance her concern with the account and her team.",
 steps(("Best", p("Gently steer client and team towards a campaign centred on the clothes, not the models."))) + fin("E"),
 [("1", "Ignores a real concern."), ("2", "False premise."), ("3", "Defies the client."), ("4", "Lectures the client and risks the account.")])
X.q(15, "A", ["DM::Strategy"], "Medium", "A plausible, temporary reason that doesn’t blame the product or the campaign.",
 steps(("Best", p("Admission season distracts teenagers; the response should pick up."))) + fin("A"),
 [("2", "Blames the product."), ("3", "Generic."), ("4", "Admits the model issue."), ("5", "Blames the product.")])

X.group("16-17", "Farming in Ethiopia", directions=D(16, 17), concept=STRAT)
X.q(16, "C", ["DM::Strategy"], "Medium", "Find the option that would discourage Ethiopia.",
 steps(("Doesn’t explain", p("Being seen as high-risk argues against choosing Ethiopia."))) + fin("C"),
 [("1", "Supports it."), ("2", "Supports it."), ("4", "Supports it."), ("5", "Supports it.")])
X.q(17, "A", ["DM::Strategy"], "Medium", "Why so cheap?",
 steps(("Inference", p("Remote, undeveloped land near war-torn Sudan with little infrastructure: hard to use, so cheap."))) + fin("A"),
 [("2", "Not stated."), ("3", "Not stated."), ("4", "Not stated."), ("5", "Not stated.")])

X.group("18-20", "Premium ice cream in China", directions=D(18, 20), concept=STRAT)
X.q(18, "A", ["DM::Marketing"], "Medium", "What wasn’t done specifically to enter China?",
 steps(("Not done", p("It created the premium category long before, not to enter China."))) + fin("A"),
 [("2", "Done."), ("3", "Done (aligned with western luxury)."), ("4", "Implied by the luxury positioning."), ("5", "D was done.")])
X.q(19, "E", ["DM::Marketing"], "Medium", "Which doesn’t build a luxury brand?",
 steps(("Odd one", p("Trade relationships don’t build a premium consumer brand."))) + fin("E"),
 [("1", "Gifting suits luxury."), ("2", "Premium locations."), ("3", "Quality control."), ("4", "High-end experience.")])
X.q(20, "B", ["DM::Marketing"], "Easy", "Features: buying power, less stigma on wealth, diet change, love of luxury.",
 steps(("Not a feature", p("A tradition of accepting imports isn’t mentioned."))) + fin("B"),
 [("1", "Stated."), ("3", "Stated."), ("4", "Stated."), ("5", "Stated.")])
X.q(21, "D", ["DM::People_Management"], "Hard", "Few young middle managers; top performers are content.",
 steps(("Next step", p("Keep high performers engaged and growing with new responsibilities, building the next line of leaders."))) + fin("D"),
 [("1", "Origin is irrelevant."), ("2", "Ignores the HR gap."), ("3", "Generic."), ("5", "Complacent.")])

AIR = table(["", "Ming", "Ding", "Sing"], [["Plane", "B547", "A549", "C106"], ["Fuel per km", "$1.5", "$1.1", "$1"], ["Per passenger", "$10", "$20", "$30"], ["Fixed", "$700", "$600", "$500"], ["Seats", "30", "25", "20"]])
X.group("22-25", "Flying wedding guests to an island", directions=D(22, 25),
 setsol=steps(("Decode", AIR), ("Cost", p("Cost of one plane = fuel × distance + fixed + per-passenger × passengers."))),
 concept=p("Decode the clues into one table first; then compare plane counts and costs."))
X.q(22, "A", ["DM::Operations"], "Easy", "A549 belongs to Ding.", steps(("Cost", p("1.1 × 200 + 20 × 20 + 600 = $1,220."))) + fin("A", "$1220"), SLIP("2", "3", "4", "5"))
X.q(23, "C", ["DM::Operations"], "Medium", "35 people, 100 km.",
 steps(("Options", p("All by B547 (2 planes): 2 × 850 + 350 = 2,050. All by A549: 2 × 710 + 700 = 2,120. 30 by B547 + 5 by C106: 1,150 + 750 = 1,900. 15 by B547 + 20 by C106: 1,000 + 1,200 = 2,200.")),
       ("Cheapest", p("Option C."))) + fin("C"), SLIP("1", "2", "4", "5"))
X.q(24, "C", ["DM::Operations"], "Medium", "At 500 km, compare single-type fleets.",
 steps(("Per plane", p("B547: 1,450 + 10/passenger; A549: 1,150 + 20; C106: 1,000 + 30.")),
       ("N = 45", p("A549: 2 planes, 3,200. B547: 2 planes, 3,350. C106: 3 planes, 4,350. A549 wins.")), ("Others", p("12 → C106; 30 and 60 → B547."))) + fin("C", "45"),
 SLIP("1", "2", "4", "5"))
X.q(25, "E", ["DM::Operations"], "Medium", "100 guests, 500 km, one airline.",
 steps(("Costs", p("B547: 4 × 1,450 + 1,000 = 6,800. A549: 4 × 1,150 + 2,000 = 6,600. C106: 5 × 1,000 + 3,000 = 8,000.")), ("Saving", p("10,000 − 6,600 = 34%: not listed."))) + fin("E"),
 SLIP("1", "2", "3", "4"))

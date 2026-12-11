# -*- coding: utf-8 -*-
# XAT 2017: Decision Making (Q25–45).
from fmt import steps, final, table, p
from xatlib import nlst
from x2017 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer honest, proportionate actions that address the real issue and keep relationships workable."),
 "strategy": p("Use only facts given in the case. Pick what meets the goal at the lowest cost and risk."),
 "ops": p("Work out the bottleneck first; the schedule that keeps it busy all the time maximises output."),
}
DIR = "Read the situation and answer the questions that follow."

X.group("25-26", "A tip, a post and a firing", directions=DIR, concept=PRIN["people"])
dm(25, "D", "People_Management", "Medium", "What made it spiral?",
 [("Main cause", p("Firing the waitress was disproportionate, and inconsistent with the restaurant’s own post."))],
 [("1", "The pastor started it but didn’t spiral it."), ("2", "A minor lapse."), ("3", "Not the issue."), ("5", "A symptom.")])
dm(26, "B", "People_Management", "Medium", "Own the mistake, keep the principle.",
 [("Best option", p("Apologise and reinstate her, while she apologises for the privacy breach; post both."))],
 [("1", "Ignores her lapse."), ("3", "One-sided."), ("4", "One-sided and conditional."), ("5", "Ignores the anger.")])

X.group("27-28", "Missing money", directions=DIR, concept=PRIN["people"])
dm(27, "E", "Ethics", "Medium", "Which facts point elsewhere?",
 [("3 and 5", p("Her son stopped asking for money and suddenly spends more: another likely culprit."))],
 [("1", "Neutral and doesn’t point away."), ("2", "4 points to Vimla."), ("3", "1 is neutral."), ("4", "4 points to Vimla.")], q=nlst(X.text(27)))
dm(28, "D", "Ethics", "Medium", "Prevent recurrence without accusing on suspicion.",
 [("Order", p("3: signal awareness without accusing; 5: ask directly with a promise of no punishment; 4: an indirect, slightly manipulative hint."))],
 [("1", "Ignoring it allows recurrence."), ("2", "Accusation without proof."), ("3", "Accusation first."), ("5", "Accusation second.")], q=nlst(X.text(28)))
dm(29, "C", "Ethics", "Medium", "The project was won on merit; equal sharing holds.",
 [("Best option", p("A referral isn’t unethical, and they agreed to share equally, so no finder’s fee."))],
 [("1", "No principle was broken."), ("2", "A referral isn’t unethical."), ("4", "Breaks equal sharing."), ("5", "Convoluted.")])

X.group("30-32", "Building a house in Kerala", directions=DIR, concept=PRIN["strategy"])
dm(30, "D", "Operations", "Easy", "Who controls quality?", [("Best option", p("Supervising it themselves gives the most control."))],
 [("1", "The developer controls it."), ("2", "Partly."), ("3", "Least control."), ("5", "They differ.")])
dm(31, "B", "Operations", "Easy", "What makes an unregistered contractor acceptable?",
 [("Best option", p("A good local reputation reduces the risk."))],
 [("1", "It isn’t the best now."), ("3", "About developers."), ("4", "Argues against."), ("5", "Furniture isn’t the issue.")])
dm(32, "C", "Operations", "Hard", "The penalty applies to builders, not to self-supervision or an unregistered contractor.",
 [("Ascending", p("3 (no penalty cover, unregistered) < 1 (developer, penalty) < 2 (developer + own furnishing) < 4 (own supervision)."))],
 [("1", "3 isn’t above 1."), ("2", "1 isn’t highest."), ("4", "4 is highest."), ("5", "4 is highest.")])

DIST = table(["Points", "Students"], [["0–9", "1"], ["10–19", "8"], ["20–29", "5"], ["30–39", "15"], ["40–49", "20"], ["50–59", "20"], ["60–69", "13"], ["70–79", "7"], ["80–89", "9"], ["90–99", "2"]])
X.group("33-35", "Picking three teams", context=X.G["33-35"]["text"].replace("[[IMG:p017_4]]", DIST), directions=DIR,
 concept=p("Ask what the score measures in each game: skill (shooting), skill limited by getting out (cricket), or luck (snakes and ladders)."))
dm(33, "E", "Operations", "Medium", "Snakes and ladders is pure luck.",
 [("Best option", p("Points don’t reflect skill, so any 11 will do."))],
 [("1", "Past luck doesn’t repeat."), ("2", "Same."), ("3", "Same."), ("4", "Same.")])
dm(34, "A", "Operations", "Medium", "Shooting scores measure skill directly.",
 [("Best option", p("Pick the top scorers: the 11 in 80–99."))],
 [("2", "Leaves 9 places open."), ("3", "Lower scorers."), ("4", "Too restrictive and wrong."), ("5", "Ignores skill.")])
dm(35, "E", "Operations", "Hard", "A low cricket score may mean an early dismissal, or a short innings.",
 [("Best option", p("The points count hits before getting out; they don’t separate a good batsman out early from a poor one. None of A–D is justified."))],
 [("1", "Not justified."), ("2", "Not justified."), ("3", "Not justified."), ("4", "Not justified.")])

X.group("36-37", "Parking on campus", context=X.G["36-37"]["text"].replace("The residents\n\nrelied", "The residents relied"), directions=DIR, concept=PRIN["strategy"])
dm(36, "B", "Policy", "Medium", "Free the campus of cars but keep mobility.",
 [("Best option", p("Park outside, with battery vehicles for emergencies: safety, green and access for those who need it."))],
 [("1", "Uses fees he rejected."), ("3", "Process, not solution."), ("4", "Excludes the elderly and sick."), ("5", "Revenue but not satisfaction.")])
dm(37, "A", "Policy", "Medium", "Revenue + fewer cars + satisfaction.",
 [("Best option", p("Charging entry/exit funds an outside lot and cuts car use."))],
 [("2", "Burdens students."), ("3", "Process."), ("4", "No revenue."), ("5", "No revenue.")])

X.group("38-40", "Giri’s restaurant", directions=DIR, concept=PRIN["strategy"])
dm(38, "C", "Strategy", "Medium", "No money or space to expand; the core is popular.",
 [("Best option", p("Focus on Tamil food and quality: what brought the success."))],
 [("1", "Dilutes focus."), ("2", "Off-core."), ("4", "Dilutes."), ("5", "Dilutes most.")])
dm(39, "E", "Strategy", "Medium", "A cheap, visible, reversible trial.",
 [("Best option", p("Add a few Karnataka dishes on a separate menu to test demand."))],
 [("1", "Too narrow a test."), ("2", "Doesn’t test the food."), ("3", "Deceptive."), ("4", "Hidden from customers.")])
dm(40, "A", "Strategy", "Medium", "Rising share and rising total sales.",
 [("Best option", p("A steadily growing share with total sales up means new demand, not cannibalisation."))],
 [("2", "Flat share."), ("3", "Erratic and falling."), ("4", "Declining."), ("5", "Erratic, with falling sales.")])

X.group("41-43", "Shyam’s puri-sabji stall", directions=DIR, concept=PRIN["ops"])
dm(41, "C", "Operations", "Hard", "Bring hot sabji from home so the oven makes only puri.",
 [("Schedule", p("7:00–7:30: three puri batches, 6 plates with the home sabji. 7:30–7:40: reheat the sabji. 7:40–8:00: two more batches, 4 plates.")),
  ("Total", p("10 plates, within the 15 ordered and the handi’s 12."))],
 [("1", "Too few."), ("2", "Too few."), ("4", "Puri can’t keep up."), ("5", "Puri can’t keep up.")])
dm(42, "B", "Operations", "Hard", "Profit = ₹15 a plate × plates − ₹50 transport.",
 [("Capacity", p("Puri is the bottleneck (2 plates per 15 minutes per oven); keeping both ovens busy, with one oven also cooking and reheating sabji, gives at most 22 plates in two hours.")),
  ("Profit", p("22 × 15 − 50 = ₹280."))],
 [("1", "Too low."), ("3", "Ignores transport or overcounts."), ("4", "Ignores transport."), ("5", "Not reachable.")])
dm(43, "D", "Operations", "Hard", "Flexible roles avoid idle ovens.",
 [("Best option", p("When both can make either item, they can switch to whatever is the bottleneck at the moment, maximising plates sold."))],
 [("1", "Aman adds capacity worth more than ₹100."), ("2", "Rigid roles leave gaps."), ("3", "Rigid roles leave gaps."), ("5", "Flexible roles do better.")])

dm(44, "D", "People_Management", "Medium", "Humility starts at the top and in public.",
 [("Best option", p("Everyone, starting with the head, openly sharing weaknesses models humility."))],
 [("1", "Private form-filling."), ("2", "Criticising peers."), ("3", "Top-down criticism."), ("5", "Reward-driven.")])
dm(45, "B", "People_Management", "Medium", "Respond to the substance without making it about the letter.",
 [("Best option", p("Tell students what is being done to improve, without reacting to the anonymous mail."))],
 [("1", "Condemning anonymity discourages feedback."), ("3", "Students aren’t informed."), ("4", "Blames faculty for a letter."), ("5", "Ignores real concerns.")])

# -*- coding: utf-8 -*-
# XAT 2025: Decision Making (Q29–49).
from fmt import steps, final, p
from x2025 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "career": p("A good reason for a career choice speaks to the decision-maker’s own goal and worry, with evidence about outcomes. Perks, other people’s stories and pressure from outside are weak reasons."),
 "people": p("Prefer actions that address the real issue directly, at the lowest level that can fix it, and that keep working relationships intact. Escalate or go public only when direct routes have failed."),
 "ethics": p("When a mistake surfaces, own it fully and fix it at the level of the organisation; do not shift blame to individuals or hide behind technicalities."),
 "strategy": p("Pick the option that meets the stated goal at the lowest cost and risk, using only facts given in the case. A plan that needs time should not be abandoned on its first setback."),
}

# Names in 32–34 replaced with neutral ones.
FIRM = [("Ned Flanders and Homer Simpson Partners Limited", "Fernandes & Sinha Partners Limited"), ("Ned Flanders", "Nikhil Fernandes"),
        ("Homer Simpson", "Harish Sinha"), ("Ms. Lisa Simpleton", "Ms. Leela Simhan"), ("Ned", "Nikhil"), ("Homer", "Harish"), ("Lisa", "Leela")]
def nm(s):
    for a, b in FIRM: s = s.replace(a, b)
    return s

X.group("29-31", "Aarya’s MBA plans", concept=PRIN["career"])
dm(29, "E", "Career_Decisions", "Medium", "She wants career growth; what does the certificate actually deliver?",
 [("Her goal", p("Aarya wants faster career growth, and doubts she has time to crack the MBA entrance exams. The certificate comes with a three-year bond, so it must be worth that.")),
  ("Best option", p("Evidence that people who complete the programme do well in their careers speaks directly to whether it can replace an MBA for her."))],
 [("1", "Appreciation from HR affects selection, not whether the programme is worth it."), ("2", "Shruti’s attempts say nothing about this programme."),
  ("3", "Being manageable doesn’t make it worthwhile."), ("4", "An alumni network is a perk, not her goal.")])
dm(30, "D", "Career_Decisions", "Medium", "What answers her doubt about fitting in, and her lack of interest in agribusiness?",
 [("Trade-off", p("The premier school offers a field she has no interest in; the executive MBA is in general management but is meant for experienced people.")),
  ("Best option", p("A better chance of building a career in a field she cares about is the strongest reason to accept, outweighing the fit concern."))],
 [("1", "Money doesn’t address fit or interest."), ("2", "Avoiding another year of preparation is a weak, negative reason."),
  ("3", "Whether the programme is the flagship doesn’t change her lack of interest."), ("5", "Start-up buzz is not about her career.")])
dm(31, "E", "Ethics", "Easy", "Trust is restored by how an institution handles its own mistake.",
 [("Her concern", p("She sees the episode as a breach of trust.")),
  ("Best option", p("The school admitting the error and doing its best for those affected (deferment, refund, another campus) is what rebuilds trust."))],
 [("1", "A benefit to her, but says nothing about the school’s integrity."), ("2", "Teaching ethics is not practising it."),
  ("3", "Another school’s outcome is irrelevant."), ("4", "Over-offering as a habit makes it worse.")], concept=PRIN["ethics"])

X.group("32-34", "A law firm’s welcome ritual", context=nm(X.G["32-34"]["text"]), concept=PRIN["people"])
dm(32, "D", "People_Management", "Medium", "She wants change without standing out while on probation.",
 [("Constraint", p("Leela must not be singled out as questioning the culture.")),
  ("Best option", p("Joining a group of lawyers petitioning the founders raises the issue openly but collectively, so she is one voice among many."))],
 [("1", "A solo meeting singles her out."), ("2", "Secretly tipping off a newcomer is covert and risky."),
  ("3", "A generic workshop does not end the ritual."), ("5", "Staying silent does not spare this batch.")],
 q=nm(X.text(32)), opts=[nm(o) for o in X.opts(32)])
dm(33, "D", "People_Management", "Medium", "Clear the air with the people who matter, honestly and privately.",
 [("Situation", p("Rumours link Leela to an email she did not send; the founders are angry about anonymity, not about opinions.")),
  ("Best option", p("Meeting the founders and saying openly that she has reservations but did not send the email is honest, direct and fits their stated wish for open opinions."))],
 [("1", "Apologises for something she did not do."), ("2", "Rumours may harden."), ("3", "A public email escalates and spreads the issue."),
  ("5", "Disowns her genuine view.")], q=nm(X.text(33)), opts=[nm(o) for o in X.opts(33)])
dm(34, "D", "People_Management", "Medium", "Keep the purpose (a taste of reality), refresh the form.",
 [("Two goals", p("The founders want to keep exposing newcomers to the profession’s reality while being sensitive to the times.")),
  ("Best option", p("Asking their young lawyers to help design a new ritual keeps its purpose while updating it through the people who recently lived it."))],
 [("1", "A website note is not a welcome."), ("2", "Hands the culture to an outsider and may lose the ‘reality’ element."),
  ("3", "Leaves the dated ritual unchanged."), ("5", "Competitors’ practices may not fit this firm.")], q=nm(X.text(34)), opts=[nm(o) for o in X.opts(34)])

X.group("35-37", "An exposé on a mining company", concept=PRIN["ethics"])
dm(35, "C", "Ethics", "Medium", "Which reason is about the report’s reliability?",
 [("Risk", p("The legal team warns that anonymous sources make the report vulnerable. Ramya needs a reason to trust the report itself.")),
  ("Best option", p("Aditya’s investigations have always strengthened the paper’s reputation: his track record is the best available assurance of the report’s quality."))],
 [("1", "Dismisses legal advice without grounds."), ("2", "Urgency alone doesn’t make it reliable."), ("4", "Another paper’s story is not evidence for this one."),
  ("5", "Competitive pressure is the sensationalism the paper avoids.")])
dm(36, "A", "Ethics", "Medium", "The vital part of the story rests on sources now known to be unreliable.",
 [("Situation", p("Errors cannot be separated from valid points, and the editor admits she approved it hastily.")),
  ("Best option", p("Retracting the article and publishing the editor’s apology owns the mistake at the level where the decision was made, as a responsible paper should."))],
 [("2", "Scapegoats the reporter."), ("3", "Breaks the promise of anonymity."), ("4", "Attacks the company without proof."), ("5", "Defends an article that can’t be stood behind.")])
dm(37, "E", "People_Management", "Medium", "Zubin believes the mining story is a dead end.",
 [("Constraint", p("Zubin wants Aditya’s reputation restored but thinks more work on the mining story will fail.")),
  ("Best option", p("A fresh investigation, with a clean slate, lets Aditya rebuild his name through new work."))],
 [("1", "Anonymity cannot build his reputation."), ("2", "Pushes him out of the paper."), ("3", "Keeps money on a dead end."), ("4", "Sidelines him.")])

X.group("38-40", "Giving young trainers more work", concept=PRIN["people"])
dm(38, "C", "People_Management", "Medium", "Young trainers need sessions without clients losing their trusted trainer.",
 [("Constraint", p("Clients are loyal to senior trainers; the CEO wants young trainers to get more exposure.")),
  ("Best option", p("Requiring seniors to let young trainers take a share of sessions within existing programmes gives them real work while the senior stays in charge of the client."))],
 [("1", "Searching for willing clients is slow and uncertain."), ("2", "Asks clients to give up what they value."),
  ("4", "Reassigning repeat clients risks losing them."), ("5", "Pushes seniors to give up clients outright.")])
dm(39, "E", "People_Management", "Medium", "Her strongest argument is the business risk to the firm.",
 [("Goal", p("Sudha wants Dheeraj to stop reassigning established clients.")),
  ("Best option", p("Telling Dheeraj directly that handing her clients to novices may lose those clients frames it as the firm’s risk, which he must weigh."))],
 [("1", "Attacks his position, not the policy."), ("2", "Undermines her own firm with clients."), ("3", "Puts her revenue above the firm."),
  ("4", "Helps the juniors but does not stop the reassignment.")], q=X.text(39).replace("shor tchanged", "shortchanged"))
dm(40, "B", "People_Management", "Medium", "Win back the client while still supporting young trainers.",
 [("Goal", p("Regain the client without looking opposed to opportunities for juniors.")),
  ("Best option", p("Proposing that Kirti co-train with her keeps Nandini with the client and helps Kirti improve."))],
 [("1", "Openly opposes the policy."), ("3", "Escalates behind Dheeraj’s back."), ("4", "Pushes Kirti out."), ("5", "Confronts Dheeraj without a solution.")])

X.group("41-43", "Selling concert tickets", concept=PRIN["strategy"])
dm(41, "C", "Strategy", "Medium", "Why should a newcomer wait before big changes?",
 [("Best option", p("Sukanta is new to the eastern market; needing time to learn it is a sound reason to hold off."))],
 [("1", "Tenure alone doesn’t argue against change."), ("2", "Social standing is irrelevant."), ("4", "Argues for change, not delay."),
  ("5", "A long plateau argues for change.")])
dm(42, "A", "Strategy", "Medium", "What makes the accusations unreliable?",
 [("Best option", p("If rival agencies routinely defame each other, the emails are likely just competition, and Adil can ignore them."))],
 [("2", "A sales promise says nothing about fake tickets."), ("3", "Size doesn’t prove honesty."), ("4", "Suggests a real leak at the gate."),
  ("5", "About free entry, not the accusations.")])
dm(43, "B", "Strategy", "Medium", "The move was expected to hurt in the short run.",
 [("Context", p("Adil authorised the change knowing it would cause short-term pain and take a couple of years.")),
  ("Best option", p("Giving the new team time to deliver is consistent with that decision."))],
 [("1", "Reverses a long-term plan after one season."), ("3", "Takes a rival’s agency with no reason."), ("4", "Abandons the investment."),
  ("5", "Threats don’t build capability.")], q=X.text(43).replace("unchar tered", "uncharted"))

X.group("44-46", "Renovating a town hospital", concept=PRIN["strategy"])
dm(44, "B", "Operations", "Medium", "Which services can pause or move with the least harm to patients?",
 [("Low impact", p("B: plenty of food joints have come up nearby. C: administrators already work remotely. D: pharmacies around the hospital can supply routine medicines.")),
  ("High impact", p("A halves outpatient care. E shuts the town’s most trusted lab."))],
 [("1", "A halves outpatient care."), ("3", "A halves outpatient care."), ("4", "E closes the prized lab."), ("5", "A and E both hurt.")])
dm(45, "C", "Operations", "Medium", "Supplies must keep flowing and the renovation may overrun.",
 [("Best option", p("Shutting the cafeteria (food is available nearby) and moving the store into that space keeps supplies on site for as long as the work takes."))],
 [("1", "Halves emergency services."), ("2", "Shuts the hospital."), ("4", "An hour away and only for seven days."),
  ("5", "A new building takes far longer than the renovation.")])
dm(46, "D", "Operations", "Medium", "Patients are being turned away now, and delays keep growing.",
 [("Best option", p("A specialist team that guarantees completion in three days ends the disruption fastest; the extra cost is small against lost patients and public anger."))],
 [("1", "Scattered sites are costly and confusing."), ("2", "Leaves the end date open."), ("3", "Sends patients 100 km away."),
  ("5", "The renovation is urgent; stopping it stores up trouble.")])

X.group("47-49", "A grocery store in a gated community", concept=PRIN["strategy"])
dm(47, "C", "Strategy", "Medium", "His margin problem comes from the discount he promised.",
 [("Situation", p("Residents use him for daily essentials and urgent buys, not for bulk shopping; the 15% discount was meant to be made up by volume that never came.")),
  ("Best option", p("Removing the discount restores his margin on sales he already makes, and the convenience customers value stays."))],
 [("1", "The rent was his own high bid; renegotiating is unlikely."), ("2", "Residents already know the shop."),
  ("4", "Adds cost without addressing margins."), ("5", "Deeper discounts worsen margins.")])
dm(48, "D", "Strategy", "Medium", "The association lost rent and free vegetables for its staff.",
 [("Best option", p("Discounting the vendor’s rent to bring him back restores both the rent income and the leftovers that kept staff from leaving, and adds competition."))],
 [("1", "Does not bring back the vendor."), ("2", "Gains rent but not the staff benefit."), ("3", "His contract didn’t bar vegetables."),
  ("5", "Imposes a cost the contract never mentioned.")])
dm(49, "C", "Strategy", "Medium", "Rush’em promises 60 minutes in the suburbs.",
 [("Best option", p("Home delivery within 10 minutes across his three communities beats the rival’s speed with his local advantage."))],
 [("1", "He is already losing business."), ("2", "A start-up is a large, risky leap."), ("4", "The rival’s access has nothing to do with his rent."),
  ("5", "Discounts erode the margins he just restored.")])

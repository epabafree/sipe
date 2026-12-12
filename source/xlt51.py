# -*- coding: utf-8 -*-
# Larp Tracker XAT Practice Test 1: Quantitative Ability (Q1–34), Reasoning (Q35–40), Verbal (Q41–50). Four options in Q1–40.
from fmt import steps, final, table, p
from xatlib import Xat

SCHEME = {"right": 1, "wrong": -0.25, "noNeg": [], "freeSkips": None, "name": "XAT-style", "exam": "XAT pacing",
          "rule": "<b>+1</b> for a correct answer and <b>−0.25</b> for a wrong one; an unanswered question scores 0",
          "mins": {"XQA": 45, "DM": 10, "VALR": 20}}
X = Xat(3251, "xlt51.json", key="XLT51", scheme=SCHEME)
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
RC = p("Answer from what the passage says; eliminate options that overstate or import outside ideas.")

X.q(1, "C", ["Number_System::Bases"], "Hard", "Last digits of squares: base 5 ends in 0, 1 or 4; base 6 ends in 0, 1, 3 or 4.",
 steps(("Sums", p("Adding a last digit from {0, 1, 4} to one from {0, 1, 3, 4} gives units digits 0, 1, 2, 3, 4, 5, 7, 8.")), ("Missing", p("6 never appears."))) + fin("C", "6"),
 [("1", "1 + 1 = 2 occurs."), ("2", "0 + 3 = 3 occurs."), ("4", "4 + 4 = 8 occurs.")])
X.q(2, "A", ["Number_System::Divisibility"], "Easy", "Odd numbers not ending in 5.",
 steps(("Count", p("Sum of odd numbers to 99 = 2,500; minus 5 + 15 + … + 95 = 500.")), ("Result", p("2,000."))) + fin("A", "2000"), SLIP("2", "3", "4"))
X.q(3, "B", ["Number_System::Sequences"], "Medium", "Up to n, remove squares and cubes, adding back sixth powers.",
 steps(("Try 87", p("Up to 87: 9 squares, 4 cubes, 2 sixth powers (1, 64): 87 − 9 − 4 + 2 = 76, and 87 itself qualifies."))) + fin("B", "87"), SLIP("1", "3", "4"))
X.q(4, "B", ["Number_System::Divisibility"], "Medium", "Digit sum of 123…m ≡ 1 + 2 + … + m = m(m + 1)/2 (mod 3).",
 steps(("Divisible", p("When m ≡ 0 or 2 (mod 3): m = 3n or 3n − 1."))) + fin("B"), SLIP("1", "3", "4"), q=X.text(4).replace(" I. 3n", "\n\nI. 3n").replace(" II. 3n", "\n\nII. 3n").replace(" III. 3n", "\n\nIII. 3n"))
X.q(5, "C", ["Number_System::Factorials"], "Hard", "50! ends in 12 zeros; x! must end in exactly 6.",
 steps(("x!", p("x! ends in exactly 6 zeros for x = 25 to 29.")), ("Check", p("50! − x! then ends in 6 zeros: 5 values."))) + fin("C", "5"), SLIP("1", "2", "4"))
X.q(6, "D", ["Number_System::HCF_and_LCM"], "Easy", "The other number must contain a (and may have any power of b up to 3).",
 steps(("All fine", p("ab, ab² and ab³ each give LCM ab³ with b³."))) + fin("D"), [("1", "Possible."), ("2", "Possible."), ("3", "Possible.")])
X.q(7, "C", ["Number_System::Digits"], "Medium", "Pairs a + b = 606 with both three-digit.",
 steps(("Last digits", p("The last digits of a and b add to 6 or 16, so the pairs are (0, 6), (1, 5), (2, 4), (3, 3), (7, 9), (8, 8) and so on: products end in 0, 5, 8, 9, 3 or 4.")), ("Missing", p("1, 2, 6 and 7 never occur: 4 digits."))) + fin("C", "4"), SLIP("1", "2", "4"))
X.q(9, "C", ["Number_System::Bases"], "Hard", "Try bases up to 9.",
 steps(("Base 6", p("With A = 1, B = 4: 231₆ × 141₆ = 91 × 61 = 5551 = 41411₆."))) + fin("C", "6"), SLIP("1", "2", "4"))
X.q(10, "A", ["Modern_Maths::Probability"], "Easy", "They contradict when exactly one tells the truth.", steps(("P", p("0.7 × 0.2 + 0.3 × 0.8 = 0.38."))) + fin("A", "0.38"), SLIP("2", "3", "4"),
 opts=["0.38", "0.42", "0.56", "0.62"])
X.group("11-12", "Nearest prime, even and odd", directions="Answer questions 11 and 12 based on the following information.",
 context="f(x) = the nearest prime to x on the number line with f(x) ≥ x.\n\ng(x) = the nearest even number to x with g(x) ≥ x.\n\nh(x) = the nearest odd number to x with h(x) ≤ x.\n\nx is a non-negative number; zero is not counted as even.",
 concept=p("Translate each function into ‘round up to’ or ‘round down to’ and test values."))
X.q(11, "B", ["Algebra::Functions"], "Medium", "f rounds up to a prime, h rounds down to an odd number.",
 steps(("Equal", p("They agree only when x is itself an odd prime: 3, 5, 7, 11, 13, 17, 19, 23.")), ("Count", p("8."))) + fin("B", "8"), SLIP("1", "3", "4"))
X.q(12, "A", ["Algebra::Functions"], "Medium", "For 0 ≤ x ≤ 2 both give 2.", steps(("Beyond 2", p("Above 2, f gives an odd prime and g an even number ≥ 4: never equal."))) + fin("A"), SLIP("2", "3", "4"),
 q="If f(x) = g(x), then")
X.q(13, "C", ["Algebra::Inequalities"], "Easy", "Substitute Y = 500 − 21X.", steps(("Bounds", p("20X < 500 − 21X gives X < 12.2; 23X − 23 > 500 − 21X gives X > 11.9.")), ("X", p("12."))) + fin("C", "12"), SLIP("1", "2", "4"))
X.q(14, "B", ["Algebra::Inequalities"], "Easy", "x² + 1 ≥ 1, so equality forces x = 0.", steps(("Product", p("One factor is x = 0: the product is 0."))) + fin("B", "0"), SLIP("1", "3", "4"),
 q="If |x² + 1| ≤ 1, then find the value of (x + 2)(x + 1)(x)(x − 1)(x − 2)… (1000 terms).", opts=["−1", "0", "−2", "> 0"])
X.q(15, "B", ["Algebra::Equations"], "Medium", "Need 2x − 3 ≥ 0.",
 steps(("Cases", p("x² − 5x − 15 = 0 gives (5 + √85)/2; x² − x − 21 = 0 gives (1 + √85)/2. Both satisfy x ≥ 1.5 and their sign conditions.")), ("Count", p("2."))) + fin("B", "2"), SLIP("1", "3", "4"),
 q="Find the number of real solutions of the equation |x² − 3x − 18| = 2x − 3.")
X.q(17, "A", ["Algebra::Maxima_and_Minima"], "Medium", "The three factors sum to 16 − 6 = 10.", steps(("AM–GM", p("Maximum when each is 10/3: (10/3)³ = 1000/27."))) + fin("A", "1000/27"), SLIP("2", "3", "4"),
 opts=["1000/27", "1331/27", "1250/27", "4096/27"])
X.q(18, "B", ["Algebra::Graphs"], "Easy", "The two curves cross where 2 + x² = 6 − 3x.", steps(("Cross", p("x = 1 (or −4): y = 3 at x = 1, the lowest point of the maximum."))) + fin("B", "3"), SLIP("1", "3", "4"),
 q="If y = max(2 + x², 6 − 3x), then find the smallest value of y.")
X.q(19, "D", ["Algebra::Progressions"], "Hard", "Split each term into a telescoping difference.",
 steps(("Term", p(r"\[\frac{4k + 14}{3(2k+1)(2k+3)(2k+5)}\] \[= \frac{1}{3}\Big[\frac{3}{(2k+1)(2k+3)} - \frac{1}{(2k+3)(2k+5)}\Big]\]")), ("Sum", p(r"Each piece telescopes: \(\sum \frac{1}{(2k+1)(2k+3)} = \frac12\) and \(\sum \frac{1}{(2k+3)(2k+5)} = \frac16\), so S = ⅓(3/2 − 1/6) = 4/9."))) + fin("D", "4/9"),
 SLIP("1", "2", "3"), q=r"Find the sum of infinitely many terms of the series \[S = \frac{14}{3 \cdot 1 \cdot 3 \cdot 5} + \frac{18}{3 \cdot 3 \cdot 5 \cdot 7}\] \[+ \frac{22}{3 \cdot 5 \cdot 7 \cdot 9} + \frac{26}{3 \cdot 7 \cdot 9 \cdot 11} + \cdots\]",
 opts=["13/27", "10/21", "22/45", "4/9"])
X.q(20, "C", ["Algebra::Progressions"], "Medium", "Harmonic: 2/f(2x) = 1/f(x) + 1/f(4x).", steps(("Solve", p("Clearing denominators leaves x² (4x² − 1) = 0: x = 0, ±½.")), ("Count", p("3."))) + fin("C", "3"),
 SLIP("1", "2", "4"), q="Given f(x) = x² + 1, find the number of real values of x for which f(x), f(2x) and f(4x) are in harmonic progression.")
X.q(21, "C", ["Algebra::Progressions"], "Easy", "GP with ratio 4/5: S = 5.", steps(("Tail", p("S − Sₙ = 5(4/5)ⁿ < 5/2 needs (4/5)ⁿ < ½: n = 4."))) + fin("C", "4"), SLIP("1", "2", "4"),
 q="Let S be the sum to infinity and Sₙ the sum to n terms of the series 1 + 4/5 + 16/25 + …. If S − Sₙ < 5/2, then the least value of n is")
X.q(22, "C", ["Number_System::Sequences"], "Medium", "Block k is k ones then k sevens (2k terms); blocks 1–70 end at term 4970.",
 steps(("Block 71", p("Terms 4971–5041 are 1s, 5042–5112 are 7s.")), ("Sum", p("T₅₀₄₀ + T₅₀₄₂ + T₅₀₄₄ + T₅₀₄₆ = 1 + 7 + 7 + 7 = 22."))) + fin("C", "22"), SLIP("1", "2", "4"),
 q=X.text(22).replace("T5040 + T5042 + T5044 + T5046", "T₅₀₄₀ + T₅₀₄₂ + T₅₀₄₄ + T₅₀₄₆"))
X.q(23, "C", ["Algebra::Functions"], "Hard", r"f(x) = ½[f(x − 1) + 2^{1−x}].", steps(("Pattern", p(r"f(1) = ½, f(2) = ½, f(3) = 3/8, …: f(n) = n/2ⁿ.")), ("Sum", p("Σ n/2ⁿ = 2."))) + fin("C", "2"), SLIP("1", "2", "4"),
 q="Let f be a function such that f(x − 1) = 2f(x) − 2^(1−x) for x ≥ 2, and f(1) = ½. Find f(1) + f(2) + f(3) + … to infinity.")
X.q(24, "B", ["Number_System::Sequences"], "Medium", "Block k is k ones then k sevens.",
 steps(("Blocks", p("Blocks 1–70 fill 4,970 terms and add 8 × (1 + … + 70) = 19,880.")), ("Rest", p("Terms 4971–5001 are 31 ones: 19,911."))) + fin("B", "19911"),
 SLIP("1", "3", "4"))
X.q(25, "B", ["Number_System::Remainders"], "Hard", "Residues mod 9: 0 and 8 occur 21 times, others 20.",
 steps(("Pairs", p("From each pair of complementary residues (1, 8), (2, 7), (3, 6), (4, 5) keep the larger class; at most one multiple of 9.")), ("Count", p("21 + 20 + 20 + 20 + 1 = 82."))) + fin("B", "82"),
 SLIP("1", "3", "4"))
X.q(26, "B", ["Algebra::Functions"], "Medium", "f(x) = x(x + 1)/2 and g(k) − g(4) = f(5) + … + f(k).",
 steps(("Target", p("g(10) − g(8) = f(9) + f(10) = 45 + 55 = 100.")), ("k", p("15 + 21 + 28 + 36 = 100: k = 8."))) + fin("B", "8"), SLIP("1", "3", "4"))
X.q(27, "C", ["Geometry::Triangles"], "Medium", "Take the dots as a 3 × 3 grid.", steps(("Count", p("Counting every triple with a right angle at some vertex gives 44."))) + fin("C", "44"), SLIP("1", "2", "4"))
X.q(28, "B", ["Geometry::Circles"], "Easy", "Two circles meet in at most 2 points; 6 pairs.", steps(("Max", p("12."))) + fin("B", "12"), SLIP("1", "3", "4"))
X.q(29, "B", ["Modern_Maths::Permutations_and_Combinations"], "Easy", "Last two digits divisible by 4: 32, 36, 72, 76.", steps(("Count", p("Each leaves 2 ways for the front: 8."))) + fin("B", "8"), SLIP("1", "3", "4"))
X.q(30, "C", ["Modern_Maths::Permutations_and_Combinations"], "Easy", "Fix the two items.", steps(("Choose", p("C(9, 2) × C(4, 1) = 36 × 4 = 144."))) + fin("C", "144"), SLIP("1", "2", "4"))
X.q(31, "C", ["Modern_Maths::Probability"], "Easy", "Given red, each of the 6 red balls is equally likely.", steps(("P", p("1/6."))) + fin("C", "1/6"), SLIP("1", "2", "4"))
X.q(32, "B", ["Modern_Maths::Permutations_and_Combinations"], "Medium", "Alphabetical: E, I, M, P, R, T.",
 steps(("Before P", p("E, I, M first: 3 × 120 = 360.")), ("PE…", p("PEI…: 6; PEMIRT, PEMITR, then PEMRIT: 360 + 6 + 3 = 369."))) + fin("B", "369"), SLIP("1", "3", "4"))
X.q(33, "C", ["Modern_Maths::Permutations_and_Combinations"], "Medium", "Four-digit numbers above 7000 plus all five-digit numbers.",
 steps(("Four-digit", p("First digit 7, 8 or 9: 3 × 4 × 3 × 2 = 72.")), ("Five-digit", p("5! = 120.")), ("Total", p("192."))) + fin("C", "192"), SLIP("1", "2", "4"))
X.q(34, "A", ["Modern_Maths::Probability"], "Easy", "Complement: nobody answers correctly.", steps(("P", p("1 − (4/5)⁴."))) + fin("A"), SLIP("2", "3", "4"),
 opts=["1 − (4/5)⁴", "1 − (1/5)⁴", "(3/5)⁴", "(4/5)⁷"])

TEAMS = table(["Team", "Players"], [["1", "P3, P9, P7, P1, P12"], ["2", "P12, P11, P13, P6, P9"], ["3", "P6, P3, P5, P11, P7"], ["4", "P2, P10, P7, P6, P1"],
                                     ["5", "P1, P4, P16, P11, P10"], ["6", "P6, P3, P7, P15, P12"], ["7", "P2, P9, P12, P14, P15"], ["8", "P4, P8, P13, P11, P10"]])
X.group("35-38", "Dream teams", context=X.G["35-38"]["text"].split("Team 1 P3")[0].replace("Direction for questions 35 to 38: - ", "").replace("8 such dream teams formed are mentioned on the next page.", "The eight dream teams formed are:") + "\n\n" + TEAMS,
 directions="Answer questions 35 to 38 based on the following information.",
 setsol=steps(("Clubs", table(["Club", "Players"], [["Chelsea", "P7, P10, P11, P12, P14"], ["Liverpool", "P2, P3, P4, P8, P9, P16"], ["United", "P1, P5, P6, P13, P15"]])),
              ("How", p("P7 Chelsea and P2, P9 Liverpool start it; each team needs 2 + 2 + 1, which forces every other player (the assignment is unique)."))),
 concept=p("Every team has exactly 2 C, 2 L, 1 U: use teams with most known players first."))
X.q(35, "A", ["LR::Arrangements"], "Medium", "Team 8: P4, P8, P13, P11, P10.", steps(("Liverpool", p("P4 and P8."))) + fin("A"), SLIP("2", "3", "4"))
X.q(36, "B", ["LR::Arrangements"], "Medium", "Count the Chelsea players.", steps(("Chelsea", p("5."))) + fin("B", "5"), SLIP("1", "3", "4"))
X.q(37, "A", ["LR::Arrangements"], "Easy", "Every team is 2 C + 2 L + 1 U.", steps(("Fee", p("2 × 800 + 2 × 775 + 725 = 3,875."))) + fin("A", "3875"), SLIP("2", "3", "4"))
X.q(38, "B", ["LR::Arrangements"], "Easy", "Check each pair.", steps(("Only Liverpool", p("P3 and P16."))) + fin("B"), SLIP("1", "3", "4"))
X.group("39-40", "Six reviewers, four movies", context=X.G["39-40"]["text"].replace("Direction for questions 39 to 40: - ", ""),
 directions="Answer questions 39 and 40 based on the following information.",
 setsol=steps(("Fixed", p("Bindu: Kahaani. Anil and Chandan together, not Housefull 2. All four movies covered; Farida shares with exactly one person."))), concept=p("List the few valid assignments and test options against them."))
X.q(39, "B", ["LR::Arrangements"], "Medium", "Bindu already reviews Kahaani.", steps(("Impossible", p("Farida with Esha on Kahaani would make three on Kahaani with Bindu."))) + fin("B"), SLIP("1", "3", "4"))
X.q(40, "D", ["LR::Arrangements"], "Medium", "Test each option.",
 steps(("A", p("Anil, Chandan and Bindu on Kahaani leaves Deepak, Esha, Farida for three movies, but Farida must share: impossible.")), ("B", p("Anil can’t review Housefull 2.")),
       ("C", p("Bindu and Deepak on Kahaani leaves Anil–Chandan plus Esha and Farida to cover two movies with Farida sharing: impossible.")),
       ("D", p("Farida and Esha on Paansinghtomar, Anil and Chandan on Agent Vinod, Bindu Kahaani, Deepak Housefull 2: works."))) + fin("D"),
 SLIP("1", "2", "3"))

X.group("41-43", "Why sociology faded", context=X.G["41-43"]["text"].replace("Direction for questions 41 to 43: - Analyze the following passage and provide appropriate answers for the questions. ", ""),
 directions="Read the passage and answer the questions.", concept=RC)
X.q(42, "B", ["VA::Reading_Comprehension"], "Medium", "‘…a turn towards abstract theory in the 1970s and away from observation, description and detailed historical analysis.’",
 steps(("Implies", p("A drift away from historical analysis."))) + fin("B"),
 [("1", "Too vague."), ("3", "That is the separate point about careers."), ("4", "Not the point."), ("5", "Not the point.")])
X.q(43, "C", ["VA::Reading_Comprehension"], "Medium", "‘In some ways he is old fashioned — he offers explanations…’",
 steps(("Implies", p("Offering real explanations has come to seem old-fashioned."))) + fin("C"),
 [("1", "He is against pure theory."), ("2", "Said separately."), ("4", "Not about models."), ("5", "Not implied.")])
X.group("44-45", "Best summaries", directions="Choose the option that best captures the essence of each paragraph.", context="Five alternative summaries follow each paragraph.",
 concept=p("A good summary keeps the main claim and its support and adds nothing new."))
X.q(44, "B", ["VA::Summary"], "Medium", "Quine attacks the analytic–synthetic distinction and says beliefs can be revised in light of experience.",
 steps(("Best", p("B captures both the target (traditional distinctions) and the mechanism (revision through experience)."))) + fin("B"),
 [("1", "Misstates."), ("3", "Misses the distinction."), ("4", "Misses revision."), ("5", "Distorts the basis.")])
X.q(45, "D", ["VA::Summary"], "Medium", "Not speculation: the real view of people whose reality differs from ‘objective’ reality.",
 steps(("Best", p("D keeps both halves."))) + fin("D"),
 [("1", "Too narrow."), ("2", "An effect only."), ("3", "Half."), ("5", "‘Objective’ misused.")])
X.q(46, "E", ["VA::Summary"], "Hard", "Wittgenstein’s conservatism and self-intolerance are far from relativism; crude relativism is self-contradictory.",
 steps(("Best", p("E states both claims."))) + fin("E"),
 [("1", "Not said."), ("2", "Misses the relativism point."), ("3", "Wrong causal link."), ("4", "Reverses it.")])
X.group("47-50", "Arguments", directions="Read the arguments and answer the questions that follow.", context="Each question gives a short argument.", concept=p("Stay inside the argument; pick what follows from it without new assumptions."))
X.q(47, "D", ["LR::Critical_Reasoning"], "Medium", "Tax exemption requires 20 outsourcing units, while outsourcing hurts citizens.", steps(("Supported", p("The tax rule pushes companies to outsource, against citizens’ interests."))) + fin("D"),
 [("1", "Not supported."), ("2", "Contradicted."), ("3", "Not supported."), ("5", "Too broad.")])
X.q(48, "C", ["LR::Critical_Reasoning"], "Medium", "One winged female, one wingless male.", steps(("Inference", p("Some females may have had wings; whether only females did needs more evidence."))) + fin("C"),
 [("1", "Too broad."), ("2", "Not inferable."), ("4", "Overreach."), ("5", "Contradicted.")])
X.q(49, "E", ["LR::Critical_Reasoning"], "Easy", "Same training, different progress.", steps(("Conclusion", p("Progress can vary despite identical training."))) + fin("E"),
 [("1", "Not supported."), ("2", "No adults compared."), ("3", "Not supported."), ("4", "Adds causes.")])
X.q(50, "B", ["LR::Critical_Reasoning"], "Medium", "Claim: people judge by appearances.", steps(("Strengthen", p("If people think judging by looks is natural because approval matters, the claim gains support."))) + fin("B"),
 [("1", "Weakens it."), ("3", "Bias, a different reason."), ("4", "Weakens it."), ("5", "Irrelevant.")])

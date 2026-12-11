# -*- coding: utf-8 -*-
# XAT 2023: General Knowledge (Q77–101). Facts as of the exam (January 2023).
from fmt import final, p
from x2023 import X
from xatlib import match

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

gk(77, "B", "Polity", "Justice D. Y. Chandrachud became the 50th Chief Justice of India on 9 November 2022, succeeding Justice U. U. Lalit. His father Y. V. Chandrachud was the 16th.", diff="Easy")
gk(78, "B", "Economy", "NITI Aayog replaced the Planning Commission on 1 January 2015.", diff="Easy")
gk(79, "D", "Economy", "The RBI’s booklet ‘Raju and the Forty Thieves’ explains the tricks used by financial fraudsters.")
gk(80, "A", "Economy", "For GDP, India’s economy is divided into agriculture (primary), industry/manufacturing (secondary) and services (tertiary).")
gk(81, "D", "Current_Affairs", "Sri Lanka’s 2022 crisis came from falling forex reserves, the sudden switch to organic farming, COVID-19 and the collapse in tourism; fisheries were not a cause.")
gk(82, "C", "Polity", "Article 51A(g) lists the fundamental duty to protect and improve the natural environment.", diff="Easy")
UN = match(["Kurt Waldheim", "Kofi Annan", "António Guterres", "Ban Ki-moon"], ["Austria", "South Korea", "Portugal", "Ghana"], "Secretary-General", "Citizenship", "1", "A")
gk(83, "E", "Current_Affairs", "Waldheim – Austria; Annan – Ghana; Guterres – Portugal; Ban Ki-moon – South Korea.",
   q="Match the United Nations Secretaries-General with their citizenships at the time of appointment." + UN)
gk(84, "A", "Art_and_Culture", "BTS is a South Korean pop group.", diff="Easy")
gk(85, "D", "Science_and_Technology", "Skyroot Aerospace (Hyderabad) built Vikram-S, launched on 18 November 2022 as India’s first privately developed rocket.")
gk(86, "C", "Art_and_Culture", "The State Emblem, from Ashoka’s Lion Capital at Sarnath, shows lions with a bull and a horse on the abacus (the elephant is not visible in the emblem).")
gk(87, "E", "Geography", "The Ganges–Brahmaputra (Sundarbans) delta is the world’s largest.", diff="Easy")
gk(88, "A", "Environment", "COP27 agreed to set up a ‘loss and damage’ fund for vulnerable countries.")
CEO = match(["Indra Nooyi", "Gregory Zuckerman", "Peter Thiel", "Sheryl Sandberg"],
            ["Zero to One", "The Man Who Solved the Market", "My Life in Full: Work, Family and Our Future", "Lean In: Women, Work and the Will to Lead"], "Name", "Book", "1", "A")
gk(89, "B", "Books_and_Awards", "Nooyi – My Life in Full; Zuckerman – The Man Who Solved the Market (his book on Jim Simons); Thiel – Zero to One; Sandberg – Lean In.",
   q="Match the famous names with the titles of their books." + CEO)
gk(90, "A", "Environment", "The World Bank’s 2022 Wildlife Conservation Bond (the ‘Rhino Bond’) funds black rhino protection in South Africa.")
gk(91, "E", "Science_and_Technology", "INS Arihant is India’s first indigenous nuclear-powered ballistic missile submarine.", diff="Easy")
gk(92, "C", "Economy", "Since 2016 the RBI targets CPI (combined) inflation of 4% ± 2%.")
gk(93, "B", "Sports", "Kylian Mbappé won the 2022 Golden Boot with 8 goals; Messi scored 7.",
   opts=["Marcus Rashford", "Kylian Mbappé", "Neymar da Silva Santos Júnior", "Lionel Messi", "Olivier Giroud"])
REN = match(["Google", "Facebook", "Philip Morris", "McAfee"], ["Altria", "Alphabet", "Meta", "Intel Security"], "Old name", "New name", "1", "A")
gk(94, "B", "Business", "Google’s parent became Alphabet (2015); Facebook Inc. became Meta (2021); Philip Morris Companies became Altria (2003); McAfee was rebranded Intel Security (2014).",
   q="Match the new names of the given companies with their respective old names." + REN)
gk(95, "A", "Current_Affairs", "Russia cited NATO’s expansion, protection of Russian speakers in the east, and fears over Crimea. A wheat-export refusal was never a stated reason.")
gk(96, "E", "Business", "In October 2022 the Competition Commission of India fined Google over ₹2,200 crore in two cases (Android and Play Store).")
gk(97, "E", "History", "Bhimbetka (Madhya Pradesh) is a site of prehistoric rock shelters, not Harappan. Mohenjo-daro, Lothal, Harappa and Ropar are Indus sites.")
gk(98, "E", "Books_and_Awards", "Atal Bihari Vajpayee wrote ‘Kaidi Kaviraj ki Kundaliyan’ while jailed during the Emergency.")
WL = match(["Great Indian bustard", "Nicobar megapode", "Jerdon’s courser", "Pygmy hog"],
           ["Manas National Park", "Sri Lankamalleswara Wildlife Sanctuary", "Desert National Park", "Nicobar Island sanctuaries"], "Animal/Bird", "Where found", "1", "A")
gk(99, "A", "Environment", "Great Indian bustard – Desert NP (Rajasthan); Nicobar megapode – Nicobar Islands; Jerdon’s courser – Sri Lankamalleswara WLS (Andhra Pradesh); Pygmy hog – Manas NP (Assam).",
   q="Match the following animals/birds with the wildlife sanctuary, national park or region where they naturally occur." + WL)
gk(100, "D", "Economy", "Gig workers take short tasks through platforms or freelancing; a person running their own salon is a business owner.", diff="Easy")
gk(101, "C", "Sports", "Italy, the European champions, failed to qualify for the 2022 World Cup after losing to North Macedonia.", diff="Easy",
   opts=["Senegal", "Morocco", "Italy", "Switzerland", "Australia"])

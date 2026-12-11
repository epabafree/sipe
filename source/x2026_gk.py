# -*- coding: utf-8 -*-
# XAT 2026: General Knowledge (Q76–95). Facts as of the exam (January 2026).
from fmt import steps, final, p, table
from x2026 import X
from xatlib import match

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

TEMPLE = match(["Garbhagriha", "Gopuram", "Mandapa", "Amalaka"], ["Main gateway of a Dravidian temple", "Inner sanctum where the deity resides",
               "Stone disk at the top of a Nagara shikhara", "Pillared assembly hall for devotees"])
gk(76, "A", "Art_and_Culture", "The garbhagriha is the sanctum (b), the gopuram the towering gateway of South Indian temples (a), the mandapa the pillared hall (d), and the amalaka the ribbed stone disc crowning a north Indian (Nagara) shikhara (c).",
   q="Match the temple architectural terms in Column A with their descriptions in Column B." + TEMPLE)
gk(77, "D", "Science_and_Technology", "LVM3-M6 (24 December 2025) carried AST SpaceMobile’s BlueBird Block-2, about 6100 kg: the heaviest payload ever launched from India, into low Earth orbit.",
   q=X.text(77).replace("L VM3", "LVM3"), opts=[o.replace("RISAT -", "RISAT-").replace("GSAT -", "GSAT-").replace("XAT -", "XAT-") for o in X.opts(77)])
gk(78, "A", "Science_and_Technology", "Octopuses have blue, copper-based blood (haemocyanin), three hearts, ink for escape, short lives of about 1–5 years, and can regrow lost arms. Their blood does not glow.")
gk(79, "C", "Books_and_Awards", "Percival Everett won the 2025 Pulitzer Prize for Fiction for ‘James’, which retells ‘Huckleberry Finn’ from Jim’s point of view.")
gk(80, "C", "Science_and_Technology", "3I/ATLAS, only the third known interstellar object, made its closest approach to Earth on 19 December 2025, at a safe distance of about 1.8 AU.")
gk(81, "E", "Sports", "Kuala Lumpur, Malaysia, hosted the 1998 Commonwealth Games, the first held in Asia. India hosted in 2010 (Delhi).")
gk(82, "E", "Sports", "Jannik Sinner won Wimbledon 2025, beating Carlos Alcaraz in the final; Alcaraz was runner-up.")
gk(83, "D", "History", "Thomas Edison promoted ‘Hello’ as the telephone greeting; Alexander Graham Bell preferred ‘Ahoy’.")
gk(84, "E", "Business", "Piyush Pandey of Ogilvy wrote these campaigns, among India’s best known. He died in October 2025.")
gk(85, "B", "Sports", "Deepti Sharma was Player of the Tournament as India won the 2025 ICC Women’s World Cup, its first.")
gk(86, "C", "Current_Affairs", "Val Kilmer (April), B. Saroja Devi (July), Robert Redford (September), Diane Keaton (October) and Dharmendra (November) all died in 2025.")
gk(87, "D", "Science_and_Technology", "T-Chip opened India’s first Semiconductor Innovation Museum in Hyderabad on 12 October 2025.")
gk(88, "A", "Science_and_Technology", "DHRUV64, developed by C-DAC under the Microprocessor Development Programme, is India’s first indigenous 64-bit dual-core microprocessor.")
MUSIC = match(["Pandit Shiv Kumar Sharma", "Ustad Amjad Ali Khan", "Pandit Hariprasad Chaurasia", "Ustad Bismillah Khan", "U. Srinivas"],
              ["Sarod", "Flute", "Santoor", "Shehnai", "Mandolin"])
gk(89, "D", "Art_and_Culture", "Shiv Kumar Sharma – santoor; Amjad Ali Khan – sarod; Hariprasad Chaurasia – flute; Bismillah Khan – shehnai; U. Srinivas – mandolin.",
   q="Match the legendary Indian musicians in Column A with the musical instruments they are famously associated with in Column B." + MUSIC)
gk(90, "B", "Economy", "GST 2.0 (from 22 September 2025) dropped the 12% and 28% slabs, leaving 5% and 18% plus a 40% rate for luxury and sin goods.")
gk(91, "B", "Current_Affairs", "Oxford University Press chose ‘rage bait’ as its 2025 Word of the Year. ‘Brain rot’ was 2024’s and ‘rizz’ 2023’s.")
gk(92, "E", "Current_Affairs", "Silent Generation (born c. 1928–45), Baby Boomers (1946–64), Generation X (1965–80), Millennials (1981–96), Generation Alpha (2010s onward).",
   q="Arrange the following generations from the oldest to the youngest:\n\n1. Generation X\n\n2. Silent Generation\n\n3. Generation Alpha\n\n4. Baby Boomers\n\n5. Millennials")
gk(93, "E", "Business", "A ‘cockroach’ start-up is built to survive hard times through frugality, unlike a ‘unicorn’ valued at over $1 billion.")
gk(94, "B", "Science_and_Technology", "Google’s Project Suncatcher studies solar-powered satellite constellations carrying AI chips to run AI computing in space.")
gk(95, "E", "Current_Affairs", "The Udhampur–Srinagar–Baramulla Rail Link, with the Chenab bridge (the world’s highest railway arch bridge), was completed and opened in June 2025, linking the Kashmir valley to the national rail network.")

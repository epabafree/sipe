# -*- coding: utf-8 -*-
# XAT 2019: General Knowledge (Q75–99). Facts as of the exam (January 2019).
from fmt import final, p
from x2019 import X

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

gk(75, "A", "Geography", "Portugal faces only the Atlantic. Greece, Spain, Italy and France border the Mediterranean.", diff="Easy")
gk(76, "E", "Economy", "MIBID/MIBOR are benchmarks for overnight interbank borrowing: the call money market.")
gk(77, "E", "History", "Shillong was the capital of undivided Assam until Meghalaya was formed in 1972.")
gk(78, "A", "Environment", "India and France signed an environment cooperation pact during President Macron’s visit in March 2018.")
gk(79, "C", "Science_and_Technology", "ISRO signed agreements with France (CNES) and Russia (Glavkosmos) to support Gaganyaan.")
gk(80, "A", "Environment", "The Kyoto Protocol (1997) set binding greenhouse-gas cuts for developed countries.", diff="Easy")
gk(81, "E", "History", "Mikhail Gorbachev launched glasnost (openness) and perestroika (restructuring).", diff="Easy")
gk(82, "D", "Books_and_Awards", "Paramahansa Yogananda wrote ‘Autobiography of a Yogi’ (1946).", diff="Easy")
gk(83, "B", "Geography", "From north to south along the east coast: Mahanadi (Odisha), Godavari, Krishna (Andhra Pradesh), Cauvery (Tamil Nadu).")
gk(84, "D", "Economy", "India is the world’s largest recipient of remittances (about $79 bn in 2018, per the World Bank).")
gk(85, "E", "Art_and_Culture", "Raja Ravi Varma, of the Kilimanoor royal family, is honoured by Kerala’s Raja Ravi Varma Puraskaram.", diff="Easy")
gk(86, "A", "Economy", "Rajnish Kumar was SBI chairman in October 2018; the others were managing directors.")
gk(87, "E", "Business", "Hindustan Unilever agreed in December 2018 to buy GSK Consumer Healthcare India, including Horlicks.")
gk(88, "E", "Sports", "Uzbekistan plays in the Asian Football Confederation. Georgia, Kazakhstan, Azerbaijan and Turkey are UEFA members.")
gk(89, "D", "Business", "Reliance Jio announced JioGigaFiber broadband in 2018.", diff="Easy")
gk(90, "B", "Science_and_Technology", "Aqua regia (nitric acid + hydrochloric acid, 1 : 3) dissolves gold and platinum.", diff="Easy")
gk(91, "E", "Business", "Colors, Rishtey, MTV and Nickelodeon are Viacom18 channels; Disney is a separate network.")
gk(92, "D", "Current_Affairs", "Pakistan does not recognise Armenia, in solidarity with Azerbaijan.")
gk(93, "B", "Art_and_Culture", "Kalbelia is both the snake-charmer community of Rajasthan and its serpentine dance.")
gk(94, "C", "Economy", "China was India’s largest source of imports in 2017–18.", diff="Easy")
gk(95, "B", "Sports", "Bandy, played on ice with a ball and curved sticks, is often called Russia’s national winter sport.")
gk(96, "E", "Science_and_Technology", "Mercury forms a convex meniscus in glass because its cohesion exceeds adhesion to glass.", diff="Easy")
gk(97, "A", "History", "Permanent Settlement (1793), Ryotwari (1820), Vernacular Press Act (1878), Rowlatt Act (1919).",
   q="Arrange these historical events in the order of their occurrence:\n\ni. Introduction of the Ryotwari System in India\n\nii. Vernacular Press Act\n\niii. Permanent Settlement of Bengal\n\niv. Introduction of the Rowlatt Act")
gk(98, "E", "Polity", "Article 356 provides for President’s Rule when a state’s constitutional machinery fails.", diff="Easy")
gk(99, "C", "Polity", "Parliament usually meets in three sessions: Budget, Monsoon and Winter.", diff="Easy")

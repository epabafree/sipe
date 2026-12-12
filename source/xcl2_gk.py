# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 2: General Knowledge (Q86–115). Facts as of late 2012, when the mock was set.
from fmt import final, p
from xcl2 import X

def gk(qno, ans, topic, fact, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact + " (As of 2012.)") + final(f"Option {'ABCDE'.index(ans) + 1}"), None, **kw)

gk(86, "A", "Business", "State Bank of Bikaner & Jaipur opened the country’s first ‘financial supermarket’ branch, selling insurance, mutual funds and cards, in Jaipur in August 2012.")
gk(87, "E", "Economy", "Switzerland topped the Global Competitiveness Report 2012–13, ahead of Singapore and Finland.", "Easy")
gk(88, "D", "Business", "Project Big Green was IBM’s energy-efficiency initiative for data centres.")
gk(89, "D", "Business", "Som Mittal was president of Nasscom from 2008 to 2013.")
gk(90, "A", "Current_Affairs", "Mamata Banerjee was named in Bloomberg Markets’ 2012 list of the 50 most influential people in finance.")
gk(91, "B", "Business", "Wipro BPO opened its first rural centre at Manjakkudi village in Tamil Nadu in August 2011.")
gk(92, "B", "Environment", "Leptocybe invasa, a gall wasp, was reported attacking eucalyptus trees in Punjab in 2012.")
gk(93, "B", "Business", "Douglas Peterson became president of Standard & Poor’s in 2011.")
gk(94, "A", "Economy", "Australia issued the first polymer banknotes in 1988.", "Easy")
gk(95, "D", "Economy", "SBI Commercial and International Bank was set up in 1994.")
gk(96, "C", "Business", "American Airlines (US) placed what was then the largest aircraft order in aviation history in 2011, for 460 planes.")
gk(97, "D", "Current_Affairs", "Russia joined the World Trade Organization on 22 August 2012 after 18 years of talks.", "Easy")
gk(98, "A", "Current_Affairs", "India and China set a target of US$100 billion in bilateral trade by 2015.")
gk(99, "D", "Science_and_Technology", "Japanese researchers reported rare-earth-rich mud on the Pacific Ocean floor in 2011–12.")
gk(100, "C", "Geography", "The Belo Monte dam is on the Xingu river in Brazil.", "Easy")
gk(101, "A", "Polity", "Poonam Kishore Saxena became chairperson of the Central Board of Direct Taxes in 2012.")
gk(102, "D", "Current_Affairs", "Maoists threatened the Bhilai plant over the proposed Rowghat iron ore mine, meant to replace the depleting Dalli-Rajhara mines.")
gk(103, "D", "Economy", "Ramesh Abhishek chaired the Forward Markets Commission from 2011.")
gk(104, "D", "Business", "Apple and HTC settled their patent disputes in November 2012 with a ten-year licensing agreement.")
gk(105, "B", "Geography", "Wular Lake in Jammu and Kashmir, one of the largest freshwater lakes in Asia, has shrunk sharply through encroachment.")
gk(106, "A", "Current_Affairs", "The World Energy Forum 2012 was held in Dubai.")
gk(107, "D", "Economy", "The HDI combines health (life expectancy), education and income; the share of senior citizens is not part of it.", "Easy")
gk(108, "A", "Business", "Walmart’s Indian joint venture partner was the Bharti group (Bharti Walmart).", "Easy")
gk(109, "C", "Economy", "The Thirteenth Finance Commission covered 2010–15.")
gk(110, "B", "Economy", "The Twelfth Plan’s approach paper targeted 9% annual growth (later revised to 8.2%).")
gk(111, "D", "Books_and_Awards", "Alvin Roth and Lloyd Shapley, both American, won the 2012 economics Nobel for stable matching.")
gk(112, "B", "Current_Affairs", "India ranked 65th of 79 countries in the Global Hunger Index 2012.")
gk(113, "D", "Current_Affairs", "The 2012 G-20 summit was held at Los Cabos, Mexico.", "Easy",
   opts=["Rome", "Moscow", "Cannes", "Los Cabos", "None of the above"])
gk(114, "A", "Environment", "The Ecomark logo is an earthen pot (a pitcher of clay).")
gk(115, "C", "Economy", "From April 2012 the RBI cut the validity of cheques from six months to three months.")

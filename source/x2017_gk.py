# -*- coding: utf-8 -*-
# XAT 2017: General Knowledge (Q73–97). Facts as of the exam (January 2017).
from fmt import final, p
from x2017 import X

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

gk(73, "E", "Current_Affairs", "Tamil is an official language of Sri Lanka and of Singapore.")
gk(74, "B", "Current_Affairs", "The International Court of Justice sits in the Peace Palace, The Hague.", diff="Easy")
gk(75, "B", "Current_Affairs", "SAARC: Afghanistan, Bangladesh, Bhutan, India, the Maldives, Nepal, Pakistan, Sri Lanka. Myanmar is not a member.", diff="Easy")
gk(76, "E", "Economy", "The 1944 Bretton Woods conference created the IMF and the World Bank (IBRD).", diff="Easy")
gk(77, "D", "Science_and_Technology", "National Science Day, 28 February, marks C. V. Raman’s discovery of the Raman effect (1928).", diff="Easy")
gk(78, "B", "Science_and_Technology", "Barak 8 is a surface-to-air missile developed jointly by India (DRDO) and Israel (IAI).")
gk(79, "E", "Geography", "The Aravallis are among the oldest fold mountains in the world.", diff="Easy")
gk(80, "B", "Polity", "‘Satyameva Jayate’ comes from the Mundaka Upanishad.")
gk(81, "B", "Art_and_Culture", "Richard Attenborough directed ‘Gandhi’ (1982); Ben Kingsley played the lead.", diff="Easy")
gk(82, "E", "Business", "Each pair is old name :: new name (Andersen Consulting became Accenture, and so on). KPMG Consulting became BearingPoint, so option 5 is reversed.")
gk(83, "D", "Business", "Rajesh Exports entered the Fortune Global 500 in 2016 on revenue from gold trading.")
gk(84, "B", "Business", "Dettol is owned by Reckitt Benckiser (UK). Allen Solly (Aditya Birla), La Opala, Monte Carlo and Royal Enfield (Eicher) are Indian-owned.")
gk(85, "C", "History", "Cajamarca (1532), Plassey (1757), Yorktown (1781), Waterloo (1815), Stalingrad (1942–43), Huai-Hai (1948–49).", q=__import__("xatlib").nlst(X.text(85)))
gk(86, "A", "Geography", "The Maldives uses the rufiyaa, not a ‘Maldivian rupee’. East Timor uses the US dollar.")
gk(87, "A", "Science_and_Technology", "Willis Carrier invented modern air conditioning, not a tiffin carrier. (Nobel invented dynamite.)")
gk(88, "D", "Business", "In 2016 Wells Fargo was fined for opening millions of accounts without customers’ consent.")
gk(89, "C", "Science_and_Technology", "The Oort Cloud is the outermost reach of the Solar System. Orion Nebula and Andromeda lie far beyond it.")
gk(90, "D", "Art_and_Culture", "Star Trek first aired in September 1966.", diff="Easy")
gk(91, "A", "Geography", "Bogotá – Colombia, Lima – Peru, Quito – Ecuador.", diff="Easy")
gk(92, "C", "Current_Affairs", "The Yazidis are an ethnic and religious minority of northern Iraq, persecuted by ISIS in 2014.")
gk(93, "D", "History", "Hadrian’s Wall was built across northern England by the Romans (from AD 122).", diff="Easy")
gk(94, "A", "Environment", "In 2016 the giant panda was moved from ‘endangered’ to ‘vulnerable’ on the IUCN Red List.")
gk(95, "A", "Geography", "Brazil is crossed by both the Equator and the Tropic of Capricorn.")
gk(96, "E", "Books_and_Awards", "Kiran Desai won the 2006 Booker for ‘The Inheritance of Loss’; Anita Desai was shortlisted three times.")
gk(97, "C", "Current_Affairs", "Rodrigo Duterte became President of the Philippines in 2016.", diff="Easy")

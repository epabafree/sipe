# -*- coding: utf-8 -*-
# XAT 2020: General Knowledge (Q76–100). Facts as of the exam (January 2020).
from fmt import final, p
from x2020 import X
from xatlib import match

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

def mp(a, b, ha, hb):
    """Column A lettered A–E, column B lettered P–T (as in the paper)."""
    h = match(a, b, ha, hb, "A", "A")
    i = h.rfind('<ol type="A">')
    return h[:i] + '<ol type="A" start="16">' + h[i + len('<ol type="A">'):]

gk(76, "B", "Books_and_Awards", "Margaret Atwood (The Testaments) and Bernardine Evaristo (Girl, Woman, Other) jointly won the 2019 Booker Prize.")
gk(77, "B", "Polity", "Ram Nath Kovind was Governor of Bihar (2015–17) before becoming President.", diff="Easy")
gk(78, "C", "Science_and_Technology", "Vertigo most often comes from inner-ear (vestibular) problems.", diff="Easy")
gk(79, "D", "Business", "Walmart bought a controlling 77% stake in Flipkart in 2018.", diff="Easy")
gk(80, "D", "Economy", "Yes Bank issued India’s first green bond in 2015 to fund renewable energy.")
gk(81, "A", "Business", "R. K. Laxman’s Common Man was the mascot of Air Deccan.")
gk(82, "A", "Environment", "The Sangai, the brow-antlered deer of Keibul Lamjao, is called the ‘dancing deer’ of Manipur.", diff="Easy")
gk(83, "C", "Geography", "Sambhar Lake in Rajasthan is India’s largest inland salt lake. Chilika and Pulicat are coastal lagoons.")
gk(84, "C", "Environment", "India’s INDC pledged to cut the emissions intensity of GDP by 33–35% by 2030 from 2005 levels.")
gk(85, "A", "Environment", "Earth Overshoot Day marks when humanity’s yearly demand on ecological resources and services exceeds what Earth can regenerate that year.")
gk(86, "E", "Environment", "In 2013 the gram sabhas of Niyamgiri, Odisha, voted against bauxite mining: India’s first environmental referendum.")
FOLK = mp(["Therukoothu", "Koodiyattam", "Bhavai", "Tamasha", "Jatra"], ["Odisha", "Maharashtra", "Kerala", "Tamil Nadu", "Gujarat"], "Folk theatre", "State")
gk(87, "D", "Art_and_Culture", "Therukoothu – Tamil Nadu; Koodiyattam – Kerala; Bhavai – Gujarat; Tamasha – Maharashtra; Jatra – Odisha.",
   q="Match the following folk theatre forms with their associated states:" + FOLK)
gk(88, "A", "Science_and_Technology", "‘Oumuamua, found in 2017, was the first known interstellar object to pass through the Solar System.", diff="Easy")
gk(89, "A", "Geography", "Sriharikota is in Andhra Pradesh’s Tirupati (then Nellore) district.", diff="Easy")
gk(90, "C", "Environment", "Rachel Carson’s Silent Spring (1962) exposed the environmental harm of indiscriminate pesticide use, especially DDT.", diff="Easy")
gk(91, "B", "History", "Rakhigarhi in Haryana is one of the largest Indus Valley (Harappan) sites.", diff="Easy")
gk(92, "D", "Business", "After Coca-Cola left in 1977, the government launched ‘Double Seven’ (77, for the year).")
gk(93, "D", "Geography", "The Tapi flows entirely within India (MP, Maharashtra, Gujarat). The Ganga, Brahmaputra, Ravi and Teesta cross borders.")
gk(94, "B", "Current_Affairs", "Greta Thunberg said ‘How dare you?’ at the UN Climate Action Summit in September 2019.", diff="Easy")
gk(95, "D", "Polity", "Article 371D gives special provisions for Andhra Pradesh (and Telangana) on public employment and education.")
gk(96, "E", "Current_Affairs", "Journalist Ravish Kumar won the 2019 Ramon Magsaysay Award.")
gk(97, "A", "Sports", "The Indian Cricket League (2007–09) was funded by Zee Entertainment Enterprises.")
TRAV = mp(["Fa-Hien", "Huien Tsang", "Megasthenes", "Thomas Roe", "Ibn Battuta"], ["Mohammed bin Tughlaq", "Chandragupta II", "Harshavardhana", "Jahangir", "Chandragupta Maurya"], "Traveller", "Ruler")
gk(98, "D", "History", "Fa-Hien – Chandragupta II; Xuanzang (Huien Tsang) – Harshavardhana; Megasthenes – Chandragupta Maurya; Thomas Roe – Jahangir; Ibn Battuta – Muhammad bin Tughlaq.",
   q="Match the following foreign travellers with the rulers of that period:" + TRAV)
AUTH = mp(["Shashi Tharoor", "Salman Rushdie", "Vikram Seth", "Arundhati Roy", "Amitav Ghosh"],
          ["A Suitable Boy", "Sea of Poppies", "Inglorious Empire", "Shalimar the Clown", "The Ministry of Utmost Happiness"], "Author", "Work")
gk(99, "B", "Books_and_Awards", "Tharoor – Inglorious Empire; Rushdie – Shalimar the Clown; Seth – A Suitable Boy; Roy – The Ministry of Utmost Happiness; Ghosh – Sea of Poppies.",
   q="Match the following authors with their works:" + AUTH)
gk(100, "C", "Polity", "Maharashtra’s capital is Mumbai, and Nagpur, its second capital, hosts the winter session of the legislature. Jammu and Kashmir, with summer and winter capitals, had become a union territory in 2019.")

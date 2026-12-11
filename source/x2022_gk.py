# -*- coding: utf-8 -*-
# XAT 2022: General Knowledge (Q76–100). Facts as of the exam (January 2022).
from fmt import final, p
from x2022 import X
from xatlib import match

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

def m5(a, b, ha, hb): return match(a, b, ha, hb, "I", "A").replace('<ol type="A">', '<ol type="A" start="16">')

gk(76, "A", "Sports", "Shooter Shreyasi Singh (2018 CWG gold, double trap) won the Jamui seat in the 2020 Bihar election.")
gk(77, "C", "Science_and_Technology", "OSIRIS-REx is NASA’s mission that sampled the asteroid Bennu.", diff="Easy")
gk(78, "B", "Art_and_Culture", "Khajuraho – Madhya Pradesh; Kakatiya Rudreshwara (Ramappa) Temple – Telangana; Dholavira – Gujarat; Hampi – Karnataka; Khangchendzonga NP – Sikkim.",
   q="Match the following UNESCO World Heritage Sites with the states to which they belong." + m5(
       ["Khajuraho Group of Monuments", "Kakatiya Rudreshwara Temple", "Dholavira", "Group of Monuments at Hampi", "Khangchendzonga National Park"],
       ["Telangana", "Gujarat", "Karnataka", "Sikkim", "Madhya Pradesh"], "UNESCO World Heritage Sites", "States"))
gk(79, "D", "Polity", "Pawan Kumar Chamling was Sikkim’s chief minister for over 24 years (1994–2019), the longest at the time.")
gk(80, "A", "History", "Sam Manekshaw was made India’s first Field Marshal in January 1973; K. M. Cariappa was the second (1986).", diff="Easy")
gk(81, "A", "Business", "Talace, a Tata Sons subsidiary, won Air India in October 2021; the deal completed in January 2022.", diff="Easy")
gk(82, "D", "Science_and_Technology", "NASA’s Parker Solar Probe became the first spacecraft to fly through the Sun’s corona in 2021.", diff="Easy")
gk(83, "A", "Sports", "Paolo Maldini never won the Ballon d’Or; Nedvěd (2003), Shevchenko (2004), Kaká (2007) and Modrić (2018) did.",
   q="Which of the following footballing legends had never won the prestigious Ballon d’Or award?",
   opts=["Paolo Maldini", "Pavel Nedvěd", "Andriy Shevchenko", "Ricardo Kaká", "Luka Modrić"])
gk(84, "B", "Environment", "The Asian elephant’s subspecies include the Sri Lankan, Indian, Sumatran and Bornean elephants.")
gk(85, "D", "Business", "A unicorn is a privately held start-up valued at $1 billion or more.", diff="Easy")
gk(86, "D", "Current_Affairs", "Haryana has no IIT. Assam (Guwahati), Chhattisgarh (Bhilai), Karnataka (Dharwad) and Punjab (Ropar) do.")
gk(87, "D", "Books_and_Awards", "Mṛcchakaṭika – Shudraka; Mudrarakshasa – Vishakhadatta; Abhijnanashakuntalam – Kalidasa; Rasamanjari – attributed to Krishnadevaraya in this question; Harshacharita – Banabhatta.",
   q="Match the following literary works with their authors." + m5(["Mrcchakatika", "Mudrarakshasa", "Abhijnanashakuntalam", "Rasamanjari", "Harshacharita"],
       ["Kalidasa", "Shudraka", "Banabhatta", "Vishakhadatta", "Krishnadevaraya"], "Literary works", "Authors"))
gk(88, "B", "Science_and_Technology", "NFT stands for non-fungible token: a unique digital asset recorded on a blockchain.", diff="Easy")
gk(89, "B", "History", "Razia Sultana (1236), Rudrama Devi (c. 1263), Rani Durgavati (1550), Ahilyabai Holkar (1767), Rani Lakshmi Bai (1853).",
   q="From the following options, choose the one which arranges the given queens’ ascension to the throne in chronological order.")
gk(90, "B", "Environment", "Eagles – convocation; apes – shrewdness; giraffes – tower; butterflies – kaleidoscope; cobras – quiver.",
   q="Match the animals listed below with the most common collective noun used for a group of them (e.g. wolves – pack)." + m5(["Eagles", "Apes", "Giraffes", "Butterflies", "Cobras"],
       ["Tower", "Quiver", "Kaleidoscope", "Shrewdness", "Convocation"], "Animals", "Collective nouns"))
gk(91, "B", "Art_and_Culture", "Agantuk – Satyajit Ray; Thaneer Thaneer – K. Balachander; Drohkaal – Govind Nihalani; Elippathayam – Adoor Gopalakrishnan; Bhumika – Shyam Benegal.",
   q="Match the following classic movies with their directors." + m5(["Agantuk", "Thaneer Thaneer", "Drohkaal", "Elippathayam", "Bhumika"],
       ["Adoor Gopalakrishnan", "Shyam Benegal", "Satyajit Ray", "K. Balachander", "Govind Nihalani"], "Movies", "Directors"))
gk(92, "C", "Geography", "Muktsar – Punjab; Rohtas – Bihar; Nanded – Maharashtra; Kamrup – Assam; Salem – Tamil Nadu.",
   q="Match the following districts with the states to which they belong." + m5(["Muktsar", "Rohtas", "Nanded", "Kamrup", "Salem"],
       ["Bihar", "Assam", "Tamil Nadu", "Punjab", "Maharashtra"], "Districts", "States"))
gk(93, "A", "Science_and_Technology", "A zoonosis is a disease that passes from animals to humans (e.g. rabies).", diff="Easy")
gk(94, "E", "Science_and_Technology", "Maitri and Bharati are India’s research stations in Antarctica (Dakshin Gangotri was the first).", diff="Easy")
gk(95, "D", "Science_and_Technology", "Agni Prime was test-fired from Dr APJ Abdul Kalam Island off Odisha in 2021.")
gk(96, "E", "Current_Affairs", "Vikram Misri, a former ambassador to China, became Deputy National Security Adviser in December 2021.",
   q="Identify the XLRI alumnus who has recently been appointed as the Deputy National Security Advisor.")
gk(97, "C", "Science_and_Technology", "Glutamate occurs naturally in tomatoes (and cheese, mushrooms); MSG is its sodium salt.")
gk(98, "D", "Books_and_Awards", "The Fractured Himalaya – Nirupama Menon Rao; False Allies – Manu S. Pillai; V. P. Menon – Narayani Basu; Pandemonium – Tamal Bandyopadhyay; Naoroji – Dinyar Patel.",
   q="Match the following books with their authors." + m5(["The Fractured Himalaya: India Tibet China 1949–1962", "False Allies: India’s Maharajahs in the Age of Ravi Varma",
       "V. P. Menon: The Unsung Architect of Modern India", "Pandemonium: The Great Indian Banking Tragedy", "Naoroji: Pioneer of Indian Nationalism"],
       ["Dinyar Patel", "Tamal Bandyopadhyay", "Manu S. Pillai", "Nirupama Menon Rao", "Narayani Basu"], "Books", "Authors"))
gk(99, "E", "Economy", "A grey market sells genuine goods through channels the manufacturer has not authorised.")
gk(100, "A", "Science_and_Technology", "CERN’s Large Hadron Collider is the world’s largest and most powerful particle accelerator.", diff="Easy")

# -*- coding: utf-8 -*-
# XAT 2024: General Knowledge (Q76–100). Facts as of the exam (January 2024).
from fmt import final, p
from x2024 import X
from xatlib import match

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

gk(76, "A", "Science_and_Technology", "Century years are leap years only if divisible by 400: 2000 is, 1900 is not. 1896, 1924 and 2024 are divisible by 4.", diff="Easy")
gk(77, "A", "Sports", "Mumbai Indians beat Delhi Capitals by seven wickets in the first WPL final at the Brabourne Stadium, Mumbai.")
gk(78, "B", "Sports", "The 19th Asian Games (‘2022’) were held in Hangzhou, China, in September–October 2023 after a year’s delay.", diff="Easy")
gk(79, "E", "Current_Affairs", "In August 2023 BRICS invited Argentina, Egypt, Ethiopia, Iran, Saudi Arabia and the UAE to join from January 2024. Pakistan was not invited.")
gk(80, "A", "Science_and_Technology", "Dr. Akshata Krishnamurthy, a NASA JPL engineer, became the first Indian citizen to operate a rover on Mars (Perseverance).")
gk(81, "C", "Current_Affairs", "Narges Mohammadi, jailed in Iran, won the 2023 Nobel Peace Prize for her fight against the oppression of women.", diff="Easy")
gk(82, "A", "Art_and_Culture", "Christopher Nolan wrote and directed ‘Oppenheimer’ (2023).", diff="Easy")
gk(83, "B", "Art_and_Culture", "Matthew Perry played Chandler Bing in ‘Friends’.", diff="Easy")
gk(84, "A", "Economy", "Claudia Goldin won the 2023 economics prize ‘for having advanced our understanding of women’s labour market outcomes’.")
gk(85, "B", "Current_Affairs", "Russia formally withdrew from the Treaty on Conventional Armed Forces in Europe in November 2023.")
gk(86, "D", "Business", "Air India’s generative-AI virtual agent ‘Maharaja’, built on Azure OpenAI, was piloted from March 2023 and announced in November 2023.")
gk(87, "C", "Environment", "Gujarat declared the Ghol (black-spotted croaker) its state fish in November 2023.")
gk(88, "A", "Art_and_Culture", "Ayodhya lit 22.23 lakh diyas on the banks of the Saryu for Deepotsav 2023, a world record.", q=X.text(88), diff="Easy")
gk(89, "A", "Science_and_Technology", "Aditya-L1, India’s first solar mission, was launched on PSLV-C57 on 2 September 2023.",
   opts=["PSLV-C57", "LVM3-M4", "NGLV", "GSLV-F12", "TERLS"])
gk(90, "A", "Business", "Amazon launched Amazon Air, a dedicated air cargo service in India, in January 2023.", opts=["Amazon", "Flipkart", "JioMart", "Tata Cliq", "Snapdeal"])
gk(91, "D", "Science_and_Technology", "The X-37B is an uncrewed, reusable US military spaceplane run by the Space Force.")
gk(92, "A", "Geography", "The 7.5-magnitude Noto Peninsula earthquake of 1 January 2024 struck Ishikawa prefecture.")
gk(93, "D", "Geography", "The Ganga flows through Uttarakhand, Uttar Pradesh, Bihar, Jharkhand and West Bengal, not Haryana.", diff="Easy")
gk(94, "B", "History", "Kannauj (UP, ~27°N), Pataliputra (Bihar, ~25.6°N), Rajahmundry (Andhra, ~17°N), Karur (Tamil Nadu, ~11°N).",
   q="Arrange the following historic capital cities of Indian kingdoms in the order of their geographic locations, from north to south.\n\n(a) Kannauj\n\n(b) Karur\n\n(c) Pataliputra\n\n(d) Rajahmundry")
BOOKS = match(["Adventures of Tom Sawyer", "Around the World in Eighty Days", "Gulliver’s Travels", "Adventures of Sherlock Holmes", "David Copperfield"],
              ["Charles Dickens", "Arthur Conan Doyle", "Jules Verne", "Mark Twain", "Jonathan Swift"], "Books", "Authors", "i", "a")
gk(95, "A", "Books_and_Awards", "Mark Twain – Tom Sawyer; Jules Verne – Around the World in Eighty Days; Jonathan Swift – Gulliver’s Travels; Conan Doyle – Sherlock Holmes; Dickens – David Copperfield.",
   q="Match the following books with their authors." + BOOKS)
gk(96, "A", "Science_and_Technology", "ChatGPT, Google Bard and Chatsonic generate text from prompts: generative AI tools.", diff="Easy")
gk(97, "D", "History", "Lord Dalhousie (1848–56) used the doctrine of lapse to annex states such as Satara, Jhansi and Nagpur.", diff="Easy")
gk(98, "B", "Art_and_Culture", "Nabanna is the harvest festival of Bengal and Bangladesh, celebrating the new rice.")
gk(99, "C", "History", "Hydaspes (326 BCE), First Tarain (1191), Khanwa (1527), Talikota (1565), Buxar (1764).",
   q="Arrange the following famous battles in the order of their occurrence:\n\n(a) Battle of the Hydaspes\n\n(b) First Battle of Tarain\n\n(c) Battle of Khanwa\n\n(d) Battle of Talikota\n\n(e) Battle of Buxar")
CAPS = match(["Kenya", "Paraguay", "Guinea", "Liechtenstein"], ["Vaduz", "Nairobi", "Asunción", "Conakry"], "Country/Territory", "National Capital", "i", "a")
gk(100, "A", "Geography", "Kenya – Nairobi; Paraguay – Asunción; Guinea – Conakry; Liechtenstein – Vaduz.",
   q="Match the following national capitals with their respective countries/territories." + CAPS)

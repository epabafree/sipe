# -*- coding: utf-8 -*-
# XAT 2025: General Knowledge (Q76–95). Facts as of the exam (January 2025).
from fmt import steps, final, p
from x2025 import X
from xatlib import match

def gk(qno, ans, topic, fact, rows=None, diff="Medium", **kw):
    X.q(qno, ans, [topic], diff, "", p(fact) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

gk(76, "B", "Sports", "The Dronacharya Award honours coaches. The Arjuna Award is for sportspersons, the Dhyan Chand Award for lifetime achievement, and the Khel Ratna (now the Major Dhyan Chand Khel Ratna) is the top award for athletes.", diff="Easy")
AWARD = match(["Ratan Naval Tata", "Manmohan Singh", "Zakir Hussain", "Shyam Benegal"],
              ["Dadasaheb Phalke Award", "Grammy Awards", "Carnegie Medal of Philanthropy", "World Statesman Award"], "Names", "Award", "A")
gk(77, "A", "Books_and_Awards", "Ratan Tata received the Carnegie Medal of Philanthropy (2007); Manmohan Singh the World Statesman Award (2010); tabla maestro Zakir Hussain won Grammys, including three in 2024; filmmaker Shyam Benegal the Dadasaheb Phalke Award (2005).",
   q="Match the following renowned Indian personalities with their respective awards." + AWARD)
gk(78, "C", "Economy", "Shrinkflation: a smaller pack or lower quality at the same price, a hidden price rise. Skimpflation is cutting service or quality, not size.",
   opts=["Reduflation", "Skimpflation", "Shrinkflation", "Inflation", "Deflation"], diff="Easy")
gk(79, "A", "Books_and_Awards", "Samantha Harvey’s ‘Orbital’, set over one day aboard the International Space Station, won the 2024 Booker Prize.",
   q="Samantha Harvey won the 2024 Booker Prize for her space novel, based on the events of a single day in the lives of six astronauts on the International Space Station as they revolve around the Earth, wondering about what is happening on Earth. Name the novel.")
gk(80, "E", "Art_and_Culture", "Dhimsa is a tribal dance of the Araku Valley region of Andhra Pradesh (also performed in neighbouring Odisha), danced in a circle by women at festivals.")
gk(81, "E", "History", "Sirimavo Bandaranaike became Prime Minister of Ceylon (Sri Lanka) in 1960, the world’s first woman to head a government. Indira Gandhi followed in 1966, Golda Meir in 1969.")
gk(82, "A", "Sports", "D. Gukesh beat Ding Liren 7.5–6.5 in Singapore in December 2024 to become the youngest undisputed world chess champion.",
   q="Who did Gukesh Dommaraju defeat in the final of the World Chess Championship 2024?",
   opts=["Ding Liren", "Hikaru Nakamura", "Deep Blue Supercomputer", "Ian Nepomniachtchi", "Fabiano Caruana"], diff="Easy")
BOOKS = match(["Andy Weir", "Cixin Liu", "Stephen Hawking", "H. G. Wells", "Frank Herbert"],
              ["Dune", "The Time Machine", "A Brief History of Time", "The Martian", "The Three-Body Problem"], "Authors", "Books", "A")
gk(83, "B", "Books_and_Awards", "Andy Weir – The Martian; Cixin Liu – The Three-Body Problem; Stephen Hawking – A Brief History of Time; H. G. Wells – The Time Machine; Frank Herbert – Dune.",
   q="Match the following authors with their respective works." + BOOKS)
gk(84, "D", "Science_and_Technology", "Anuvadini, an AI translation tool from AICTE under the Ministry of Education, translates study material and textbooks into Indian languages.")
gk(85, "C", "Environment", "Keibul Lamjao National Park on Loktak Lake, Manipur, floats on ‘phumdis’ (mats of vegetation). It is the last home of the sangai deer.", diff="Easy")
gk(86, "E", "Sports", "Ayhika and Sutirtha Mukherjee won bronze in women’s doubles at the 2024 Asian Table Tennis Championships in Astana: India’s first ever women’s doubles medal at the event.",
   q="Which two players made history by winning India’s first ever women’s doubles medal at the Asian Table Tennis Championships?",
   opts=["Manika Batra & Sathiyan Gnanasekaran", "Sreeja Akula & Mouma Das", "Neha Aggarwal & Ankita Das", "Madhurika Patkar & Archana Kamath", "Ayhika Mukherjee & Sutirtha Mukherjee"])
gk(87, "C", "Current_Affairs", "Under the ‘Chalo India’ initiative, members of the Indian diaspora (PIO/OCI card holders) can nominate up to five foreign friends for a free e-visa.")
gk(88, "D", "Geography", "Mount Marapi, one of the most active volcanoes in West Sumatra, Indonesia, erupted in December 2023 and again in 2024.", diff="Easy")
gk(89, "D", "Polity", "Article 53(2) vests the supreme command of the Defence Forces in the President of India.", diff="Easy")
gk(90, "A", "Economy", "Daron Acemoglu, Simon Johnson and James A. Robinson won the 2024 economics prize ‘for studies of how institutions are formed and affect prosperity’. Claudia Goldin won in 2023; Bernanke, Diamond and Dybvig in 2022.")
gk(91, "B", "Current_Affairs", "Ukraine has applied to join NATO but was not a member as of December 2024. Poland, Lithuania, Italy and Turkey are members.", diff="Easy")
gk(92, "E", "Current_Affairs", "Nihon Hidankyo, the Japanese organisation of atomic-bomb survivors (hibakusha), won the 2024 Nobel Peace Prize. Narges Mohammadi won in 2023.", diff="Easy")
AIR = match(["AirAsia", "AZAL", "Jeju Air", "IndiGo", "Tigerair"], ["Singapore", "South Korea", "Azerbaijan", "India", "Malaysia"], "Airlines", "Countries", "A")
gk(93, "D", "Business", "AirAsia – Malaysia; AZAL (Azerbaijan Airlines) – Azerbaijan; Jeju Air – South Korea; IndiGo – India; Tigerair – Singapore.",
   q="Match the following airlines with the countries where they are headquartered." + AIR)
gk(94, "B", "Business", "Amazon completed its $8.5 billion purchase of MGM in March 2022 to strengthen Prime Video.", diff="Easy")
gk(95, "C", "Science_and_Technology", "INS Tushil, a Krivak-class (Project 1135.6) stealth frigate, was built at the Yantar Shipyard in Kaliningrad, Russia, and commissioned there on 9 December 2024.",
   opts=["Hong Kong United Dockyards, Hong Kong", "Guangzhou Shipyard International, China", "Yantar Shipyard, Russia", "Naval Group Shipyard, France", "Navantia Shipyard, Spain"])

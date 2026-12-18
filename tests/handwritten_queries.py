"""Held-out, hand-written queries (phrased differently from the synthetic templates).
Used for an honest accuracy estimate. Add more of your own to make the evaluation stronger."""

HANDWRITTEN = [
    # consumer
    ("The mixer grinder I ordered from Flipkart stopped working in a week and they will not replace it", "consumer"),
    ("mera naya fridge kharab hai dukaandaar warranty ke baad bhi repair nahi kar raha", "consumer"),
    ("मेरी ऑनलाइन खरीदी हुई घड़ी नकली निकली और पैसे लौटाने से इनकार किया", "consumer"),
    # cheque
    ("A customer handed me a cheque for 2 lakh and the bank sent it back with a return memo", "cheque_bounce"),
    ("cheque return ho gaya hai account mein balance nahi tha notice kab bhejna hai", "cheque_bounce"),
    ("जिस व्यक्ति ने मुझे चेक दिया था उसका चेक बैंक से वापस आ गया", "cheque_bounce"),
    # tenant
    ("After 3 years of renting, the owner says he will not give back my 50000 advance", "tenant_landlord"),
    ("ghar ka malik hume raat ko ghar se nikalne ki dhamki de raha hai", "tenant_landlord"),
    ("किरायेदार दो साल से मेरे मकान में है और किराया भी नहीं देता", "tenant_landlord"),
    # property
    ("My uncle forged my grandfather's will and is trying to take our farmland", "property_dispute"),
    ("zameen ke papers mein naam galat chadha hai aur dusra aadmi kabza kar raha hai", "property_dispute"),
    ("मेरे दादा की जायदाद में हिस्सेदारी को लेकर परिवार में झगड़ा चल रहा है", "property_dispute"),
    # domestic violence
    ("My in-laws keep hitting me and demanding a car from my parents", "domestic_violence"),
    ("pati roz sharab pee kar marta hai aur bachon ke saamne gaali deta hai", "domestic_violence"),
    ("ससुराल में मुझे रोज़ मारा-पीटा जाता है और दहेज माँगा जाता है", "domestic_violence"),
    # fir
    ("I went to the thana to report a theft but the inspector said come back later and wrote nothing", "fir_police"),
    ("police wale complaint register hi nahi kar rahe hain", "fir_police"),
    ("थाने में रिपोर्ट लिखवाने गया तो दरोगा ने भगा दिया", "fir_police"),
    # family
    ("My husband and I are living separately and want to end the marriage peacefully", "family_divorce"),
    ("talaq ke baad bachche ki parvarish ka kharcha kaun dega", "family_divorce"),
    ("शादी टूट चुकी है और पत्नी भरण-पोषण की मांग कर रही है", "family_divorce"),
    # labour
    ("My boss has not credited wages for the last four months and keeps making excuses", "labour_wages"),
    ("mill owner ne bina bataye kaam se nikaal diya aur hisaab nahi kiya", "labour_wages"),
    ("मज़दूरी माँगने पर ठेकेदार धमकी देता है और भुगतान नहीं करता", "labour_wages"),
    # cyber
    ("A stranger called pretending to be from my bank and 40000 rupees disappeared from my account", "cyber_fraud"),
    ("whatsapp pe link aaya click karte hi account se paise nikal gaye", "cyber_fraud"),
    ("ऑनलाइन ठगों ने मेरे यूपीआई से पैसे उड़ा लिए", "cyber_fraud"),
    # rti
    ("I need copies of the sanction order from the municipal office, how do I request them under the transparency law", "rti"),
    ("RTI daali thi 40 din ho gaye koi reply nahi aaya", "rti"),
    ("सरकारी विभाग ने मेरी आरटीआई का उत्तर नहीं दिया अपील कहाँ करूँ", "rti"),
    # accident
    ("A bus ran over my brother on the highway and he is in ICU, how can the family get compensation", "motor_accident"),
    ("accident mein meri gaadi ko truck ne thoka aur driver bhaag gaya", "motor_accident"),
    ("सड़क हादसे में घायल हुआ हूँ इलाज का खर्च कौन देगा", "motor_accident"),
    # theft/cheating
    ("A man collected 1.5 lakh from me for a government job and now his phone is switched off", "theft_cheating"),
    ("mere shop se laptop chori ho gaya CCTV mein dikh raha hai", "theft_cheating"),
    ("दोस्त ने कारोबार के नाम पर पैसे लिए और अब मुकर गया", "theft_cheating"),
]

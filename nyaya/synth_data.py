"""
Synthetic data generators.

IMPORTANT: Both datasets here are SYNTHETIC, created so the whole project runs offline and
demos end-to-end. Replace them with real data for your final results:
  * queries.csv  -> real citizen legal queries (e.g. labelled from legal-aid helpline logs)
  * cases.csv    -> real case records from NJDG / eCourts (see README, 'Using real data').
"""
import random
import numpy as np
import pandas as pd

QUERY_TEMPLATES = {
    "consumer": {
        "en": [
            "I bought a phone online and it is defective, the seller refuses to give a refund",
            "the company is not refunding my money for a faulty washing machine",
            "my online order never arrived but money was deducted",
            "insurance company rejected my claim without a valid reason",
            "airline cancelled my flight and is not returning the ticket amount",
            "shop sold me a product with a fake warranty and overcharged me",
        ],
        "hinglish": [
            "maine online phone mangaya tha kharab nikla seller refund nahi de raha",
            "company ne defective product diya aur paise wapas nahi kar rahi",
            "order aaya hi nahi lekin paise kat gaye",
            "insurance company ne meri claim bina wajah reject kar di",
        ],
        "hi": [
            "मैंने ऑनलाइन मोबाइल मंगाया था खराब निकला विक्रेता पैसे वापस नहीं कर रहा",
            "कंपनी ने खराब सामान दिया और रिफंड देने से मना कर दिया",
            "ऑर्डर नहीं आया लेकिन पैसे कट गए",
            "बीमा कंपनी ने मेरा क्लेम गलत तरीके से खारिज कर दिया",
        ],
    },
    "cheque_bounce": {
        "en": [
            "my cheque bounced and the person owes me money",
            "I received a dishonoured cheque from a client, bank returned it for insufficient funds",
            "friend gave me a cheque for loan repayment but it was returned unpaid",
            "cheque returned due to insufficient funds, what legal notice should I send",
            "payment cheque dishonoured by bank, how to file a case under section 138",
        ],
        "hinglish": [
            "mera cheque bounce ho gaya paise nahi mile",
            "usne udhaar ke badle cheque diya tha jo bank ne wapas kar diya",
            "cheque dishonour ho gaya insufficient funds ki wajah se kya karun",
            "cheque bounce case kaise file karte hain",
        ],
        "hi": [
            "मेरा चेक बाउंस हो गया और पैसे नहीं मिले",
            "उधार के बदले दिया गया चेक बैंक ने वापस कर दिया",
            "चेक डिसऑनर हो गया अब नोटिस कैसे भेजूं",
            "चेक बाउंस का केस कैसे दर्ज करें",
        ],
    },
    "tenant_landlord": {
        "en": [
            "my landlord is not returning my security deposit",
            "landlord is threatening to evict me without notice",
            "tenant is not paying rent and refusing to vacate my house",
            "landlord increased the rent suddenly and cut the electricity",
            "I vacated the flat but the owner is deducting a heavy amount from the deposit",
        ],
        "hinglish": [
            "makan malik security deposit wapas nahi kar raha",
            "malik bina notice ke ghar khali karne ko bol raha hai",
            "kirayedaar kiraya nahi de raha aur ghar khali nahi kar raha",
            "owner ne achanak kiraya badha diya aur bijli kaat di",
        ],
        "hi": [
            "मकान मालिक सिक्योरिटी डिपॉजिट वापस नहीं कर रहा",
            "मालिक बिना नोटिस के घर खाली करने को कह रहा है",
            "किरायेदार किराया नहीं दे रहा और घर खाली नहीं कर रहा",
            "मकान मालिक ने अचानक किराया बढ़ा दिया और बिजली काट दी",
        ],
    },
    "property_dispute": {
        "en": [
            "my relatives have illegally occupied my land",
            "dispute with my brothers over division of ancestral property",
            "someone is claiming ownership of my plot with fake documents",
            "my neighbour built a wall on my land boundary",
            "I want to know my daughter's share in the father's property",
        ],
        "hinglish": [
            "meri zameen par rishtedaaron ne kabza kar liya hai",
            "pushtaini jaydad ke batware ko lekar bhaiyon se vivad hai",
            "koi mere plot par jhoothe kagaz se malikana haq bata raha hai",
            "padosi ne meri zameen ki seema par deewar bana di",
        ],
        "hi": [
            "मेरी ज़मीन पर रिश्तेदारों ने कब्ज़ा कर लिया है",
            "पुश्तैनी संपत्ति के बँटवारे को लेकर भाइयों से विवाद है",
            "कोई फर्जी कागज़ों से मेरे प्लॉट पर मालिकाना हक़ जता रहा है",
            "पिता की संपत्ति में बेटी का हिस्सा कितना होता है",
        ],
    },
    "domestic_violence": {
        "en": [
            "my husband beats me and his family harasses me for dowry",
            "I am facing physical and mental abuse at home",
            "in-laws are torturing me and demanding more dowry",
            "my husband threw me out of the house and I have nowhere to go",
            "my partner abuses me and I need protection",
        ],
        "hinglish": [
            "mera pati mujhe maarta hai aur sasural wale dahej ke liye pareshan karte hain",
            "ghar mein mere saath marpeet aur gaali galoch hoti hai",
            "sasural wale dahej ke liye torture kar rahe hain",
            "pati ne mujhe ghar se nikaal diya meri madad karo",
        ],
        "hi": [
            "मेरा पति मुझे मारता है और ससुराल वाले दहेज के लिए परेशान करते हैं",
            "घर में मेरे साथ मारपीट और गाली-गलौज होती है",
            "ससुराल वाले दहेज के लिए प्रताड़ित कर रहे हैं",
            "पति ने मुझे घर से निकाल दिया है मदद चाहिए",
        ],
    },
    "fir_police": {
        "en": [
            "police are refusing to register my FIR",
            "the police station is not taking my complaint",
            "how to file a zero FIR",
            "the police demanded money to file my complaint",
            "I want to complain against a police officer who misbehaved with me",
        ],
        "hinglish": [
            "police meri FIR likhne se mana kar rahi hai",
            "thana meri shikayat nahi le raha",
            "zero FIR kaise darj karte hain",
            "police ne complaint likhne ke liye paise maange",
        ],
        "hi": [
            "पुलिस मेरी एफआईआर दर्ज करने से मना कर रही है",
            "थाना मेरी शिकायत नहीं ले रहा",
            "ज़ीरो एफआईआर कैसे दर्ज कराएं",
            "पुलिस ने शिकायत लिखने के लिए पैसे माँगे",
        ],
    },
    "family_divorce": {
        "en": [
            "I want a divorce by mutual consent",
            "my wife left home and I want to know about the divorce procedure",
            "how to claim maintenance and child custody after separation",
            "my spouse is not paying alimony",
            "what is the divorce procedure in India",
        ],
        "hinglish": [
            "mujhe aapsi sahmati se talaq chahiye",
            "patni ghar chhod kar chali gayi mujhe divorce lena hai",
            "alag hone ke baad bachche ki custody aur gujara bhatta kaise milega",
            "pati gujara bhatta nahi de raha",
        ],
        "hi": [
            "मुझे आपसी सहमति से तलाक चाहिए",
            "पत्नी घर छोड़कर चली गई मुझे तलाक लेना है",
            "अलग होने के बाद बच्चे की कस्टडी और गुज़ारा भत्ता कैसे मिलेगा",
            "पति गुज़ारा भत्ता नहीं दे रहा",
        ],
    },
    "labour_wages": {
        "en": [
            "my employer has not paid my salary for three months",
            "the company terminated me without notice and did not clear my dues",
            "contractor is not paying my daily wages",
            "my provident fund is not deposited by the employer",
            "factory owner refuses to pay overtime and bonus",
        ],
        "hinglish": [
            "malik ne teen mahine se meri tankhwah nahi di",
            "company ne bina notice ke nikal diya aur bakaya nahi diya",
            "thekedar mazdoori ke paise nahi de raha",
            "employer ne mera PF jama nahi kiya",
        ],
        "hi": [
            "मालिक ने तीन महीने से मेरी तनख्वाह नहीं दी",
            "कंपनी ने बिना नोटिस के निकाल दिया और बकाया नहीं दिया",
            "ठेकेदार मजदूरी के पैसे नहीं दे रहा",
            "नियोक्ता ने मेरा पीएफ जमा नहीं किया",
        ],
    },
    "cyber_fraud": {
        "en": [
            "someone cheated me online and withdrew money from my bank account",
            "I got a fake KYC call and lost money through UPI",
            "my social media account was hacked and they are blackmailing me",
            "an online investment scam took my savings",
            "a fraudster sent a link and my account was emptied",
        ],
        "hinglish": [
            "kisi ne online fraud karke mere bank account se paise nikaal liye",
            "fake KYC call aaya aur UPI se paise kat gaye",
            "mera instagram account hack ho gaya aur blackmail kar rahe hain",
            "online investment scam mein meri saari bachat chali gayi",
        ],
        "hi": [
            "किसी ने ऑनलाइन धोखाधड़ी करके मेरे बैंक खाते से पैसे निकाल लिए",
            "फर्जी केवाईसी कॉल आया और यूपीआई से पैसे कट गए",
            "मेरा सोशल मीडिया अकाउंट हैक हो गया और ब्लैकमेल कर रहे हैं",
            "ऑनलाइन निवेश घोटाले में मेरी सारी बचत चली गई",
        ],
    },
    "rti": {
        "en": [
            "I want to file an RTI to get information from a government office",
            "how to ask a government department for documents under right to information",
            "the PIO did not reply to my RTI application",
            "RTI first appeal procedure",
            "I want to know the status of my pension file using RTI",
        ],
        "hinglish": [
            "mujhe sarkari office se jaankari ke liye RTI daalni hai",
            "RTI application ka jawab nahi aaya kya karun",
            "RTI ki pehli appeal kaise karte hain",
            "sarkari vibhag se documents ki copy kaise maangein",
        ],
        "hi": [
            "मुझे सरकारी कार्यालय से जानकारी के लिए आरटीआई डालनी है",
            "आरटीआई आवेदन का जवाब नहीं आया क्या करूं",
            "आरटीआई की पहली अपील कैसे करते हैं",
            "सूचना के अधिकार के तहत दस्तावेज़ कैसे माँगें",
        ],
    },
    "motor_accident": {
        "en": [
            "my father died in a road accident, how do I claim compensation",
            "I was hit by a speeding truck and injured, who pays for treatment",
            "a car driver hit my bike, how to make an insurance claim",
            "hit and run accident compensation",
            "motor accident claims tribunal procedure",
        ],
        "hinglish": [
            "sadak hadse mein mere pita ki maut ho gayi muavza kaise milega",
            "tez raftar truck ne takkar maar di aur main ghayal hu",
            "car ne meri bike ko takkar maari insurance claim kaise karun",
            "hit and run accident ka muavza",
        ],
        "hi": [
            "सड़क दुर्घटना में मेरे पिता की मृत्यु हो गई मुआवज़ा कैसे मिलेगा",
            "तेज़ रफ़्तार ट्रक ने टक्कर मार दी और मैं घायल हूँ",
            "कार ने मेरी बाइक को टक्कर मारी बीमा क्लेम कैसे करूं",
            "हिट एंड रन दुर्घटना का मुआवज़ा",
        ],
    },
    "theft_cheating": {
        "en": [
            "someone took money from me promising a job and disappeared",
            "my business partner cheated me and took my investment",
            "my bike was stolen",
            "someone stole gold ornaments from my house",
            "a person took money from me and ran away without returning it",
        ],
        "hinglish": [
            "naukri ka vaada karke kisi ne paise le liye aur gayab ho gaya",
            "business partner ne dhokha dekar mera paisa hadap liya",
            "meri bike chori ho gayi",
            "ghar se sone ke gehne chori ho gaye",
        ],
        "hi": [
            "नौकरी का वादा करके किसी ने पैसे ले लिए और गायब हो गया",
            "बिज़नेस पार्टनर ने धोखा देकर मेरा पैसा हड़प लिया",
            "मेरी बाइक चोरी हो गई",
            "घर से सोने के गहने चोरी हो गए",
        ],
    },
}

PREFIX = {
    "en": ["", "", "sir ", "please help: ", "hello, ", "I need advice. ", "urgent: "],
    "hinglish": ["", "", "sir ", "please help ", "mujhe batao ", "bhai ", "urgent "],
    "hi": ["", "", "सर ", "कृपया मदद करें ", "मुझे बताइए ", "जल्दी मदद चाहिए "],
}
SUFFIX = {
    "en": ["", "", " what should I do?", " please guide me", " is there any legal remedy", " what are my options"],
    "hinglish": ["", "", " kya karun", " koi kanooni raasta hai?", " please guide karo", " ab aage kya karna hai"],
    "hi": ["", "", " मुझे क्या करना चाहिए?", " कोई कानूनी रास्ता है?", " कृपया मार्गदर्शन करें"],
}


def _noise(text: str, rng: random.Random, p=0.02) -> str:
    """Randomly drop characters in Latin-script text to mimic typos."""
    out = []
    for ch in text:
        if ch.isascii() and ch.isalpha() and rng.random() < p:
            continue
        out.append(ch)
    return "".join(out)


def generate_queries(n_per_template=12, seed=7) -> pd.DataFrame:
    rng = random.Random(seed)
    rows = []
    for cat, langs in QUERY_TEMPLATES.items():
        for lang, templates in langs.items():
            for t in templates:
                for _ in range(n_per_template):
                    s = rng.choice(PREFIX[lang]) + t + rng.choice(SUFFIX[lang])
                    if lang != "hi":
                        s = _noise(s, rng)
                    rows.append({"text": s.strip(), "category": cat, "lang": lang})
    return pd.DataFrame(rows).sample(frac=1, random_state=seed).reset_index(drop=True)


# ---------------------------------------------------------------- court case data
CATEGORIES = list(QUERY_TEMPLATES.keys())
STATES = ["Bihar", "Uttar Pradesh", "Maharashtra", "Tamil Nadu", "West Bengal", "Rajasthan",
          "Madhya Pradesh", "Karnataka", "Gujarat", "Delhi", "Odisha", "Kerala"]
TIERS = ["Trial / first forum", "Appeal / higher court"]
VALUE_BANDS = ["Low", "Medium", "High"]

# (median months to resolution, Weibull shape). Illustrative placeholders, NOT real statistics.
CASE_PARAMS = {
    "consumer": (14, 1.4), "cheque_bounce": (24, 1.3), "tenant_landlord": (30, 1.2),
    "property_dispute": (60, 1.1), "domestic_violence": (26, 1.2), "fir_police": (8, 1.5),
    "family_divorce": (28, 1.2), "labour_wages": (18, 1.3), "cyber_fraud": (12, 1.4),
    "rti": (3, 1.8), "motor_accident": (36, 1.2), "theft_cheating": (20, 1.3),
}


def state_multipliers(seed=11):
    """Seeded random state effects. SYNTHETIC placeholders; replace with NJDG-derived effects."""
    rng = np.random.default_rng(seed)
    return {s: float(np.exp(rng.normal(0, 0.25))) for s in STATES}


def generate_cases(n=9000, seed=3) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    sm = state_multipliers()
    cats = rng.choice(CATEGORIES, size=n)
    states = rng.choice(STATES, size=n)
    tiers = rng.choice(TIERS, size=n, p=[0.8, 0.2])
    bands = rng.choice(VALUE_BANDS, size=n, p=[0.45, 0.4, 0.15])
    band_mult = {"Low": 0.85, "Medium": 1.0, "High": 1.3}
    tier_mult = {TIERS[0]: 1.0, TIERS[1]: 1.8}
    med = np.array([CASE_PARAMS[c][0] for c in cats], float)
    k = np.array([CASE_PARAMS[c][1] for c in cats], float)
    mult = np.array([sm[s] * band_mult[b] * tier_mult[t] for s, b, t in zip(states, bands, tiers)])
    lam = med * mult / (np.log(2) ** (1 / k))
    u = rng.random(n)
    t_true = lam * (-np.log(u)) ** (1 / k)
    follow_up = rng.uniform(2, 96, size=n)  # months since filing (cases still pending are censored)
    duration = np.minimum(t_true, follow_up)
    event = (t_true <= follow_up).astype(int)
    return pd.DataFrame({
        "case_type": cats, "state": states, "forum_tier": tiers, "claim_value": bands,
        "duration_months": np.round(duration, 2), "resolved": event,
    })

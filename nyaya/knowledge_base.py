"""
Knowledge base for Nyaya Triage.

Each entry is a curated, plain-language summary of the Indian legal route for a
common problem. This is LEGAL INFORMATION, not legal advice. Before submission or
real use, have each entry reviewed by a law student / lawyer and update statutory
references (India moved from IPC/CrPC to BNS/BNSS in July 2024).
"""

LEGAL_AID = {
    "title": "Free legal aid and low-cost routes",
    "text": (
        "Under the Legal Services Authorities Act, 1987, free legal aid is available to women, "
        "children, SC/ST members, persons in custody, persons with disabilities, industrial workmen, "
        "victims of trafficking or disasters, and people whose income is below the limit set by their "
        "state. Apply at the District Legal Services Authority (DLSA) or Taluk Legal Services "
        "Committee, or call the NALSA helpline 15100. Lok Adalats settle many civil and "
        "compoundable disputes with no court fee, and their awards are final. Tele-Law is available "
        "through Common Service Centres."
    ),
    "helplines": ["NALSA legal aid: 15100", "Emergency: 112"],
}

CATEGORIES = {
    "consumer": {
        "label": "Consumer dispute",
        "label_hi": "उपभोक्ता विवाद",
        "forum": "District / State / National Consumer Disputes Redressal Commission",
        "laws": ["Consumer Protection Act, 2019"],
        "overview": (
            "Defective goods, deficient services, unfair trade practices, refunds refused, insurance "
            "claims wrongly rejected and e-commerce problems are consumer disputes. A cheap, "
            "relatively quick forum exists for them, and you usually do not need a lawyer."
        ),
        "steps": [
            "Complain in writing (email or letter) to the seller or company and keep proof of delivery.",
            "Send a legal notice if they ignore you (optional but useful evidence).",
            "File a complaint on the e-Daakhil portal or at the District Consumer Commission.",
            "Choose the forum by claim value: District up to Rs 50 lakh, State Rs 50 lakh to Rs 2 crore, National above Rs 2 crore.",
            "Ask for refund, replacement, compensation and costs in the complaint.",
        ],
        "documents": ["Bill or invoice", "Order and payment proof", "Photos of the defect", "Emails or chats with the seller", "Warranty card"],
        "time_limit": "Complaint must generally be filed within 2 years of the cause of action.",
        "cheaper_routes": ["National Consumer Helpline 1915 (pre-litigation mediation)", "Consumer Commission mediation cell"],
        "helplines": ["National Consumer Helpline: 1915 / 1800-11-4000"],
    },
    "cheque_bounce": {
        "label": "Cheque bounce",
        "label_hi": "चेक बाउंस",
        "forum": "Judicial Magistrate First Class (criminal complaint)",
        "laws": ["Negotiable Instruments Act, 1881, Section 138 and 142"],
        "overview": (
            "If a cheque given for a legally enforceable debt is returned unpaid (insufficient funds, "
            "account closed, etc.), the drawer can be prosecuted. The law is strict about timelines."
        ),
        "steps": [
            "Collect the cheque return memo from your bank.",
            "Within 30 days of receiving the return memo, send a written demand notice to the drawer.",
            "The drawer has 15 days from receiving the notice to pay.",
            "If unpaid, file a complaint before the Magistrate within 1 month after those 15 days end.",
            "The court may order interim compensation, and settlement or compounding is possible at any stage.",
        ],
        "documents": ["Original cheque", "Bank return memo", "Demand notice and postal receipt", "Proof of the underlying debt (agreement, messages, bank records)"],
        "time_limit": "Cheque must be presented within its validity (3 months). Notice within 30 days of the return memo. Complaint within 1 month after the 15-day payment window.",
        "cheaper_routes": ["Settlement after notice", "Lok Adalat / mediation for compounding"],
        "helplines": [],
    },
    "tenant_landlord": {
        "label": "Tenant and landlord dispute",
        "label_hi": "किरायेदार और मकान मालिक विवाद",
        "forum": "Rent Authority / Rent Court (where state law provides) or Civil Court",
        "laws": ["State Rent Control Acts", "Model Tenancy Act, 2021 (where adopted)", "Transfer of Property Act, 1882", "Limitation Act, 1963"],
        "overview": (
            "Rules depend heavily on your state and on your rent agreement. In general, a landlord cannot "
            "evict a tenant by force or cut essential services such as water and electricity; "
            "eviction and recovery of deposits must follow legal process."
        ),
        "steps": [
            "Read your rent agreement for notice period, deposit and deduction clauses.",
            "Send a written demand (email plus registered post) stating the amount and a deadline.",
            "If ignored, send a lawyer's legal notice.",
            "File a money recovery suit or approach the Rent Authority/Court where your state has one.",
            "If you are being illegally evicted or services are cut, complain to the police and seek an injunction from the civil court.",
        ],
        "documents": ["Rent agreement", "Rent and deposit payment proof", "Messages with the landlord", "Handover or vacating proof (photos, keys receipt)"],
        "time_limit": "Money recovery is generally within 3 years from when the amount became due.",
        "cheaper_routes": ["Mediation / Lok Adalat", "Negotiation through a resident welfare association"],
        "helplines": [],
    },
    "property_dispute": {
        "label": "Property or land dispute",
        "label_hi": "संपत्ति या ज़मीन विवाद",
        "forum": "Civil Court (and Revenue Court for mutation/land records)",
        "laws": ["Transfer of Property Act, 1882", "Registration Act, 1908", "Specific Relief Act, 1963", "Hindu Succession Act, 1956 (as amended in 2005)"],
        "overview": (
            "Encroachment, fake documents, boundary issues and partition of ancestral property are decided "
            "by civil courts and can take years, so early evidence and interim orders matter. "
            "Under the Hindu Succession Act, daughters have equal rights as sons in ancestral property."
        ),
        "steps": [
            "Collect title papers, registered sale deed, mutation/khatauni records and an encumbrance certificate.",
            "Get a survey or demarcation done by the revenue department.",
            "Send a legal notice to the other party.",
            "File a civil suit for declaration, possession, partition or injunction; seek an interim injunction to stop the dispute worsening.",
            "If someone has forged documents or threatened you, also file a criminal complaint with the police.",
        ],
        "documents": ["Title deed / sale deed", "Mutation and land revenue records", "Encumbrance certificate", "Survey map", "Family tree (for inheritance)"],
        "time_limit": "Limitation varies by claim (for example, suits for possession based on title are commonly 12 years). Act early; ask a lawyer to check.",
        "cheaper_routes": ["Family settlement deed", "Mediation / Lok Adalat"],
        "helplines": [],
    },
    "domestic_violence": {
        "label": "Domestic violence or dowry harassment",
        "label_hi": "घरेलू हिंसा या दहेज उत्पीड़न",
        "forum": "Magistrate (Protection of Women from Domestic Violence Act) and Police",
        "laws": ["Protection of Women from Domestic Violence Act, 2005", "Bharatiya Nyaya Sanhita, Section 85 (cruelty by husband or relatives; earlier IPC 498A)", "Dowry Prohibition Act, 1961"],
        "overview": (
            "Your safety comes first. The law gives protection orders, the right to stay in the shared home, "
            "monetary relief and custody orders, and also criminalises cruelty and dowry demands."
        ),
        "steps": [
            "If you are in danger right now, call 112 or Women Helpline 181 and move to a safe place.",
            "Contact a Protection Officer, a one-stop centre (Sakhi) or an NGO; they can help file an application to the Magistrate.",
            "File a police complaint or FIR for cruelty or dowry harassment if you wish to pursue criminal action.",
            "Keep medical reports, photos, messages and call records as evidence.",
            "Request free legal aid; women are eligible regardless of income.",
        ],
        "documents": ["Medical reports", "Photos and messages", "Marriage proof", "Records of dowry demands", "Police complaint copy"],
        "time_limit": "You can apply for protection at any time; do not wait for the abuse to escalate.",
        "cheaper_routes": ["One-Stop Centres (Sakhi)", "Counselling through DLSA"],
        "helplines": ["Women Helpline: 181", "Emergency: 112"],
        "urgent": True,
    },
    "fir_police": {
        "label": "Police not registering a complaint / FIR",
        "label_hi": "पुलिस द्वारा एफआईआर दर्ज न करना",
        "forum": "Police, Superintendent of Police, then Magistrate",
        "laws": ["Bharatiya Nagarik Suraksha Sanhita, Sections 173 and 175(3) (earlier CrPC 154 and 156(3))", "Lalita Kumari v. Govt. of U.P. (2014), Supreme Court"],
        "overview": (
            "For a cognizable offence, the police must register an FIR. You may file a Zero FIR at any police "
            "station regardless of jurisdiction, and you are entitled to a free copy."
        ),
        "steps": [
            "Submit a written complaint and ask for a receipt (keep a copy).",
            "If refused, send the complaint by post or email to the Superintendent of Police.",
            "If still no action, apply to the Judicial Magistrate to direct registration of the FIR.",
            "Use state police online portals for e-FIR where available.",
            "If an officer demanded a bribe, complain to the vigilance or anti-corruption bureau.",
        ],
        "documents": ["Written complaint", "ID proof", "Evidence of the offence", "Proof that the police refused (receipt, postal slip, email)"],
        "time_limit": "Report promptly; delay weakens evidence.",
        "cheaper_routes": ["State Police Complaints Authority for police misconduct", "Human rights commission for serious misconduct"],
        "helplines": ["Emergency: 112"],
    },
    "family_divorce": {
        "label": "Divorce, maintenance or child custody",
        "label_hi": "तलाक, गुज़ारा भत्ता या बच्चे की कस्टडी",
        "forum": "Family Court",
        "laws": ["Hindu Marriage Act, 1955", "Special Marriage Act, 1954", "Dissolution of Muslim Marriages Act, 1939", "Bharatiya Nagarik Suraksha Sanhita, Section 144 (maintenance; earlier CrPC 125)", "Guardians and Wards Act, 1890"],
        "overview": (
            "Divorce can be by mutual consent (faster) or contested on legal grounds. Maintenance for wife, "
            "children or parents and child custody are decided separately and can be claimed alongside."
        ),
        "steps": [
            "Identify which personal law applies to you.",
            "For mutual consent, both spouses file a joint petition; courts normally require a waiting period, which can sometimes be waived.",
            "For a contested divorce, file a petition on a legal ground in the Family Court.",
            "Apply for interim maintenance and custody or visitation orders.",
            "Try family court mediation first; it often ends cases sooner.",
        ],
        "documents": ["Marriage certificate", "Address and ID proof", "Income proof", "Children's birth certificates", "Records of separation"],
        "time_limit": "No fixed outer limit for most claims; maintenance can be sought at any time.",
        "cheaper_routes": ["Family Court mediation", "Lok Adalat / DLSA counselling"],
        "helplines": ["Women Helpline: 181"],
    },
    "labour_wages": {
        "label": "Unpaid wages or employment dispute",
        "label_hi": "वेतन या रोज़गार विवाद",
        "forum": "Labour Commissioner / Labour Court",
        "laws": ["Payment of Wages Act, 1936 / Code on Wages, 2019 (check which applies in your state)", "Industrial Disputes Act, 1947 / Industrial Relations Code, 2020", "Employees' Provident Funds Act, 1952"],
        "overview": (
            "Employers must pay wages on time, and unlawful termination or unpaid dues can be taken to "
            "labour authorities. Provident fund defaults can be reported directly to EPFO."
        ),
        "steps": [
            "Send a written demand for the unpaid amount to your employer (email or registered post).",
            "Complain to the Labour Inspector or Labour Commissioner in your district.",
            "For PF defaults, use the EPFO grievance portal.",
            "For wrongful termination, raise an industrial dispute before the Labour Court after conciliation.",
            "For MGNREGA wages, complain to the Gram Panchayat and the programme officer; delayed wages carry compensation.",
        ],
        "documents": ["Appointment letter or any proof of employment", "Salary slips / bank statements", "Attendance records", "Termination letter, if any", "Messages with the employer"],
        "time_limit": "Act within a few months where possible; limits differ by law and state.",
        "cheaper_routes": ["Conciliation by the Labour Department", "Trade union support"],
        "helplines": [],
    },
    "cyber_fraud": {
        "label": "Cyber fraud or online crime",
        "label_hi": "साइबर धोखाधड़ी",
        "forum": "Cyber Crime Police / Cyber Crime Portal, Bank, RBI Ombudsman",
        "laws": ["Information Technology Act, 2000 (Sections 66C, 66D)", "Bharatiya Nyaya Sanhita, Section 318 (cheating)"],
        "overview": (
            "Speed matters: reporting within the first hours can help freeze the money. "
            "Report to your bank and to the cyber crime helpline immediately."
        ),
        "steps": [
            "Call 1930 immediately and report on cybercrime.gov.in.",
            "Inform your bank at once, block cards/UPI, and ask for a written acknowledgement.",
            "Do not share OTPs or install remote-access apps; preserve screenshots, numbers and transaction IDs.",
            "File a complaint at the cyber crime police station or get an FIR registered.",
            "If the bank does not resolve it, escalate to the RBI Integrated Ombudsman. Prompt reporting of unauthorised transactions limits your liability.",
        ],
        "documents": ["Transaction IDs and bank statement", "Screenshots of chats/calls/links", "Phone numbers or accounts of the fraudster", "Bank complaint acknowledgement"],
        "time_limit": "Report as soon as possible, ideally within hours; banks have shorter windows for zero-liability claims.",
        "cheaper_routes": ["Bank grievance redressal", "RBI Integrated Ombudsman Scheme (free)"],
        "helplines": ["Cyber crime helpline: 1930", "Portal: cybercrime.gov.in"],
        "urgent": True,
    },
    "rti": {
        "label": "Right to Information (RTI)",
        "label_hi": "सूचना का अधिकार (आरटीआई)",
        "forum": "Public Information Officer, First Appellate Authority, Information Commission",
        "laws": ["Right to Information Act, 2005"],
        "overview": (
            "Any citizen can ask a public authority for records and information. There is a fixed "
            "reply deadline and a two-stage appeal if the authority does not respond."
        ),
        "steps": [
            "Write a clear application to the Public Information Officer (PIO) of the department; central ministries accept it on rtionline.gov.in.",
            "Pay the prescribed fee (Rs 10 for central bodies; below-poverty-line applicants are exempt).",
            "The PIO should reply within 30 days (48 hours if life or liberty is involved).",
            "If there is no reply or an unsatisfactory one, file a first appeal to the First Appellate Authority within 30 days.",
            "Then file a second appeal or complaint to the Information Commission within 90 days.",
        ],
        "documents": ["RTI application", "Fee receipt", "Proof of postal delivery", "Copies of replies"],
        "time_limit": "First appeal within 30 days of the reply (or deemed refusal); second appeal within 90 days.",
        "cheaper_routes": ["Departmental grievance portal (CPGRAMS / state portal) before RTI"],
        "helplines": [],
    },
    "motor_accident": {
        "label": "Road accident compensation",
        "label_hi": "सड़क दुर्घटना मुआवज़ा",
        "forum": "Motor Accident Claims Tribunal (MACT)",
        "laws": ["Motor Vehicles Act, 1988 (Sections 164 and 166)"],
        "overview": (
            "Victims or families can claim compensation from the driver, owner and insurer. Fixed no-fault "
            "compensation is available even before fault is proved, and hit-and-run victims have a "
            "government compensation scheme."
        ),
        "steps": [
            "Make sure an FIR is registered and get a copy.",
            "Collect hospital records, bills, the post-mortem report (in case of death) and the insurance details of the vehicle.",
            "File a claim petition before the MACT in the district where the accident happened or where you live.",
            "Claim medical costs, loss of income, pain and suffering, and (for death) loss of dependency.",
            "Ask the Tribunal for interim relief if urgent.",
        ],
        "documents": ["FIR copy", "Medical records and bills", "Post-mortem report (if death)", "Income proof", "Vehicle and insurance details"],
        "time_limit": "The strict 6-month limit was removed in 2019; still file promptly.",
        "cheaper_routes": ["Lok Adalat for settlement with the insurer"],
        "helplines": ["Emergency: 112", "Ambulance: 108"],
    },
    "theft_cheating": {
        "label": "Theft, cheating or breach of trust",
        "label_hi": "चोरी, धोखाधड़ी या विश्वासघात",
        "forum": "Police (FIR) and Magistrate; Civil Court for recovery of money",
        "laws": ["Bharatiya Nyaya Sanhita, Sections 303 (theft), 316 (criminal breach of trust), 318 (cheating)"],
        "overview": (
            "These are criminal offences that you can report to the police. Money recovery can also be "
            "claimed in a civil court, and both routes can run together."
        ),
        "steps": [
            "Report to the nearest police station and insist on a written FIR or complaint receipt.",
            "For fraud or large sums, also approach the Economic Offences Wing of your district police.",
            "Collect evidence: messages, bank transfers, agreements, CCTV, witnesses.",
            "If the police do not act, follow the FIR-refusal route (SP, then Magistrate).",
            "For recovery of money, send a legal notice and file a civil suit.",
        ],
        "documents": ["Written complaint", "Proof of payment", "Chats, emails, call recordings", "Photos or IDs of the accused (if known)"],
        "time_limit": "Report immediately for theft; for cheating, as soon as you find out.",
        "cheaper_routes": ["Compounding or settlement where the law allows", "Mediation"],
        "helplines": ["Emergency: 112"],
    },
}

DISCLAIMER = (
    "This tool gives general legal information to help you understand your options. It is not legal "
    "advice and may be out of date or inaccurate for your state. Please confirm with a lawyer or your "
    "District Legal Services Authority (free for eligible persons) before acting."
)


def build_chunks():
    """Split the knowledge base into small retrievable passages with citations."""
    chunks = []
    for cid, c in CATEGORIES.items():
        cite = "; ".join(c["laws"])
        chunks.append({"category": cid, "kind": "overview", "text": f"{c['label']}. {c['overview']}", "cite": cite})
        chunks.append({"category": cid, "kind": "steps", "text": f"{c['label']} steps: " + " ".join(c["steps"]), "cite": cite})
        chunks.append({"category": cid, "kind": "documents", "text": f"{c['label']} documents needed: " + ", ".join(c["documents"]), "cite": cite})
        chunks.append({"category": cid, "kind": "time_limit", "text": f"{c['label']} time limit: {c['time_limit']}", "cite": cite})
        chunks.append({"category": cid, "kind": "forum", "text": f"{c['label']} forum: {c['forum']}. Cheaper routes: " + "; ".join(c["cheaper_routes"]), "cite": cite})
    chunks.append({"category": "legal_aid", "kind": "legal_aid", "text": LEGAL_AID["text"], "cite": "Legal Services Authorities Act, 1987"})
    return chunks

"""
LinguaLevel Pro — IELTS & CEFR Darajangizni Aniqlang
Professional til baholash platformasi. Interfeys o'zbek tilida, savollar ingliz tilida.
"""
import streamlit as st
import math

st.set_page_config(page_title="LinguaLevel Pro — IELTS & CEFR", page_icon="🌐", layout="wide")

# ═══════════════════════════════════════════════
# PREMIUM CSS — Glassmorphism + Animations
# ═══════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
:root{
  --p:#6366F1;--p2:#818CF8;--acc:#A78BFA;--s:#10B981;--w:#F59E0B;--d:#EF4444;
  --g1:linear-gradient(135deg,#6366F1,#8B5CF6,#A78BFA);
  --g2:linear-gradient(135deg,#0F172A 0%,#1E1B4B 50%,#0F172A 100%);
  --g3:linear-gradient(135deg,#10B981,#3B82F6);
  --glass:rgba(255,255,255,0.04);--glass2:rgba(255,255,255,0.07);
  --border:rgba(255,255,255,0.08);--t1:#F1F5F9;--t2:#94A3B8;--t3:#64748B;
}
*{font-family:'Inter',sans-serif!important;box-sizing:border-box;}
.stApp{background:var(--g2)!important;}

@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes glow{0%,100%{box-shadow:0 0 20px rgba(99,102,241,0.3)}50%{box-shadow:0 0 40px rgba(99,102,241,0.6)}}
@keyframes slideUp{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:translateY(0)}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:0.7}}
@keyframes gradientShift{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
@keyframes borderGlow{0%,100%{border-color:rgba(99,102,241,0.3)}50%{border-color:rgba(167,139,250,0.6)}}

.hero-title{
  text-align:center;padding:1rem 0;font-size:3.2rem;font-weight:900;letter-spacing:-1px;
  background:linear-gradient(135deg,#818CF8,#A78BFA,#C4B5FD,#818CF8);
  background-size:300% 300%;animation:gradientShift 4s ease infinite;
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.hero-sub{text-align:center;color:var(--t2);font-size:1.15rem;margin-bottom:2rem;font-weight:300;letter-spacing:0.5px;}

.glass-card{
  background:var(--glass);border:1px solid var(--border);border-radius:20px;
  padding:2rem;margin:1rem 0;backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);
  transition:all 0.4s cubic-bezier(0.4,0,0.2,1);animation:slideUp 0.6s ease;
}
.glass-card:hover{
  border-color:var(--p2);transform:translateY(-4px);
  box-shadow:0 20px 60px rgba(99,102,241,0.15),0 0 0 1px rgba(129,140,248,0.1);
}

.q-card{
  background:linear-gradient(135deg,rgba(30,27,75,0.8),rgba(15,23,42,0.9));
  border:1px solid var(--border);border-radius:20px;padding:2rem;margin:1.5rem 0;
  animation:slideUp 0.5s ease,borderGlow 3s ease infinite;
}
.q-num{
  display:inline-block;background:var(--g1);color:white;padding:5px 16px;
  border-radius:25px;font-size:0.8rem;font-weight:700;letter-spacing:0.5px;margin-bottom:1rem;
}
.level-badge{
  display:inline-block;background:linear-gradient(135deg,#A78BFA,#6366F1);color:white;
  padding:3px 12px;border-radius:15px;font-size:0.75rem;font-weight:600;margin-left:8px;
}

.sec-header{
  background:var(--g1);color:white;padding:1.2rem 2rem;border-radius:16px;
  margin-bottom:1.5rem;font-size:1.3rem;font-weight:700;letter-spacing:0.3px;
  box-shadow:0 8px 30px rgba(99,102,241,0.3);
}

.result-hero{
  background:linear-gradient(135deg,rgba(99,102,241,0.15),rgba(167,139,250,0.15));
  border:1px solid rgba(167,139,250,0.25);border-radius:24px;
  padding:3rem;text-align:center;margin:2rem 0;animation:slideUp 0.6s ease,glow 3s ease infinite;
}
.big-score{
  font-size:5rem;font-weight:900;letter-spacing:-2px;
  background:linear-gradient(135deg,#818CF8,#A78BFA,#C4B5FD);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1.2;
}

.score-row{
  background:rgba(30,27,75,0.5);border-radius:14px;padding:1rem 1.5rem;margin:0.6rem 0;
  border:1px solid var(--border);transition:all 0.3s ease;
}
.score-row:hover{border-color:var(--p2);background:rgba(30,27,75,0.7);}

.passage-box{
  background:rgba(15,23,42,0.7);border-left:4px solid var(--p);
  padding:1.5rem;border-radius:0 16px 16px 0;margin:1rem 0;
  color:var(--t2);line-height:1.9;font-size:0.95rem;
}

.review-item{padding:1rem 1.2rem;margin:0.5rem 0;border-radius:0 12px 12px 0;}

.footer-pro{
  text-align:center;padding:2.5rem 1rem;margin-top:3rem;
  border-top:1px solid var(--border);color:var(--t3);font-size:0.85rem;
}

.prog-label{color:var(--t2);font-size:0.9rem;margin-bottom:0.3rem;}

.feat-icon{font-size:2.5rem;animation:float 3s ease-in-out infinite;}

div.stButton>button{
  background:var(--g1)!important;color:white!important;border:none!important;
  border-radius:12px!important;padding:0.7rem 2rem!important;font-weight:700!important;
  letter-spacing:0.3px!important;transition:all 0.3s cubic-bezier(0.4,0,0.2,1)!important;
  box-shadow:0 4px 15px rgba(99,102,241,0.3)!important;
}
div.stButton>button:hover{
  transform:translateY(-3px)!important;
  box-shadow:0 8px 30px rgba(99,102,241,0.5)!important;
}
div[data-testid="stRadio"] label{
  background:rgba(30,27,75,0.4);border:1px solid var(--border);
  border-radius:12px;padding:0.8rem 1.2rem;margin:0.3rem 0;transition:all 0.3s ease;
}
div[data-testid="stRadio"] label:hover{border-color:var(--p2);background:rgba(30,27,75,0.6);}
.stProgress>div>div{background:var(--g1)!important;border-radius:10px!important;}
div[data-testid="stExpander"]{
  background:var(--glass)!important;border:1px solid var(--border)!important;border-radius:16px!important;
}
textarea,input[type="text"]{
  background:rgba(30,27,75,0.5)!important;border:1px solid var(--border)!important;
  border-radius:12px!important;color:var(--t1)!important;
}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════
# SESSION STATE
# ═══════════════════════════════════════════════
for k, v in {"page":"welcome","test_type":None,"cs":0,"cq":0,"ans":{},"done":False}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ═══════════════════════════════════════════════
# IELTS SAVOLLARI
# ═══════════════════════════════════════════════
IELTS = [
  {"name":"🎧 Listening","desc":"Matnni o'qing va tinglab tushunish savollariga javob bering.",
   "passage":"Transcript — University Orientation Talk:\n\nGood morning, everyone. Welcome to Greenfield University. My name is Dr. Sarah Mitchell, and I'm the Dean of Student Affairs. Today's orientation will cover several important topics. First, registration for courses closes on September 15th — that's next Friday. You must register online through the student portal. Your student ID number is required. The library is open from 8 AM to 10 PM on weekdays, and 9 AM to 6 PM on weekends. Tutoring services are available free of charge at the Learning Center, located in Building 7, Room 203. If you need accommodation assistance, please contact the Housing Office before September 10th. The campus shuttle runs every 20 minutes between 7 AM and 11 PM. Finally, the student health center offers free consultations every Wednesday afternoon.",
   "questions":[
    {"q":"What is the speaker's name?","t":"mcq","o":["Dr. Sarah Mitchell","Dr. Susan Marshall","Dr. Sandra Moore","Dr. Samantha Martin"],"a":"Dr. Sarah Mitchell"},
    {"q":"When does course registration close?","t":"mcq","o":["September 10th","September 12th","September 15th","September 20th"],"a":"September 15th"},
    {"q":"How do students register for courses?","t":"mcq","o":["In person at the office","Online through the student portal","By phone","By email"],"a":"Online through the student portal"},
    {"q":"What are the library's weekend hours?","t":"mcq","o":["8 AM to 10 PM","9 AM to 6 PM","10 AM to 5 PM","8 AM to 8 PM"],"a":"9 AM to 6 PM"},
    {"q":"Where is the Learning Center located?","t":"mcq","o":["Building 5, Room 101","Building 7, Room 203","Building 3, Room 305","Building 9, Room 102"],"a":"Building 7, Room 203"},
    {"q":"What is the cost of tutoring services?","t":"mcq","o":["$10 per session","$25 per month","Free of charge","$5 per hour"],"a":"Free of charge"},
    {"q":"By when should students contact Housing Office?","t":"mcq","o":["September 5th","September 10th","September 15th","September 20th"],"a":"September 10th"},
    {"q":"How often does the campus shuttle run?","t":"mcq","o":["Every 10 minutes","Every 15 minutes","Every 20 minutes","Every 30 minutes"],"a":"Every 20 minutes"},
    {"q":"What time does the shuttle stop running?","t":"mcq","o":["9 PM","10 PM","11 PM","Midnight"],"a":"11 PM"},
    {"q":"When are free health consultations available?","t":"mcq","o":["Monday morning","Tuesday evening","Wednesday afternoon","Friday morning"],"a":"Wednesday afternoon"},
    {"q":"What is the speaker's role at the university?","t":"mcq","o":["Professor of English","Dean of Student Affairs","Head of Admissions","Campus Director"],"a":"Dean of Student Affairs"},
    {"q":"What is required to register online?","t":"fill","a":"student ID number"},
   ]},
  {"name":"📖 Reading","desc":"Matnni diqqat bilan o'qing va tushunish savollariga javob bering.",
   "passage":"The Rise of Urban Vertical Farming\n\nAs the global population continues to grow, traditional agriculture faces mounting pressure to produce more food with fewer resources. Urban vertical farming has emerged as a revolutionary solution. These indoor farms stack crops in vertical layers, often within repurposed warehouses or purpose-built structures in city centres.\n\nVertical farms use hydroponic or aeroponic systems, eliminating the need for soil. LED lighting provides the precise spectrum of light that plants need, while climate control systems maintain optimal temperature and humidity year-round. This means crops can be grown 365 days a year, regardless of weather conditions.\n\nWater usage in vertical farms is remarkably efficient — up to 95% less water than conventional farming. The closed-loop systems recycle water continuously, and because the environment is sealed, there is virtually no need for pesticides. The proximity to urban consumers also drastically reduces transportation costs and carbon emissions.\n\nCritics argue that vertical farming is energy-intensive, particularly due to artificial lighting. Initial setup costs can exceed $10 million for a large-scale facility. However, proponents counter that advances in LED technology and renewable energy sources are rapidly reducing operational expenses. Companies like AeroFarms, Plenty, and Bowery Farming have attracted billions in investment.\n\nDespite challenges, experts predict that vertical farming could supply up to 10% of global food production by 2050.",
   "questions":[
    {"q":"What is the main topic of the passage?","t":"mcq","o":["Traditional agriculture methods","Urban vertical farming","Water conservation techniques","LED technology advances"],"a":"Urban vertical farming"},
    {"q":"Vertical farms typically use which growing method instead of soil?","t":"mcq","o":["Aquaculture","Hydroponic or aeroponic systems","Organic compost","Sand-based growing"],"a":"Hydroponic or aeroponic systems"},
    {"q":"How much less water do vertical farms use compared to conventional farming?","t":"mcq","o":["Up to 50%","Up to 70%","Up to 85%","Up to 95%"],"a":"Up to 95%"},
    {"q":"Why is there virtually no need for pesticides?","t":"mcq","o":["Plants are genetically modified","The environment is sealed","Special soil is used","Crops grow too fast for pests"],"a":"The environment is sealed"},
    {"q":"What is cited as the main criticism of vertical farming?","t":"mcq","o":["Low crop yield","Energy-intensive operations","Limited crop variety","Requirement for fertile soil"],"a":"Energy-intensive operations"},
    {"q":"What is the estimated setup cost for a large-scale facility?","t":"mcq","o":["$1 million","$5 million","$10 million","$50 million"],"a":"$10 million"},
    {"q":"How much of global food production could vertical farming supply by 2050?","t":"mcq","o":["Up to 5%","Up to 10%","Up to 25%","Up to 40%"],"a":"Up to 10%"},
    {"q":"Which company is NOT mentioned as a vertical farming company?","t":"mcq","o":["AeroFarms","Plenty","FreshDirect","Bowery Farming"],"a":"FreshDirect"},
    {"q":"What provides light in vertical farms?","t":"mcq","o":["Natural sunlight","Fluorescent tubes","LED lighting","Halogen lamps"],"a":"LED lighting"},
    {"q":"Vertical farms can grow crops how many days a year?","t":"fill","a":"365"},
    {"q":"The proximity to urban consumers reduces what two things?","t":"mcq","o":["Labour and taxes","Transportation costs and carbon emissions","Water and electricity","Rent and insurance"],"a":"Transportation costs and carbon emissions"},
    {"q":"The word 'mounting' in paragraph 1 is closest in meaning to:","t":"mcq","o":["Decreasing","Increasing","Stable","Uncertain"],"a":"Increasing"},
   ]},
  {"name":"✍️ Writing","desc":"Yozma topshiriqlarni bajaring. Javoblaringiz grammatika, lug'at va mantiqiy izchillik bo'yicha baholanadi.",
   "questions":[
    {"q":"Task 1: The chart below shows the percentage of households with internet access in three countries (USA, UK, Japan) from 2000 to 2020. Summarise the information by selecting the main features and making comparisons.\n\nData: USA — 2000: 43%, 2010: 72%, 2020: 90%. UK — 2000: 25%, 2010: 77%, 2020: 94%. Japan — 2000: 30%, 2010: 78%, 2020: 92%.\n\nWrite at least 150 words.","t":"essay","mw":100,"a":""},
    {"q":"Task 2: Some people believe that universities should focus on providing academic knowledge, while others think they should also teach practical skills for employment. Discuss both views and give your own opinion.\n\nWrite at least 250 words.","t":"essay","mw":180,"a":""},
   ]},
  {"name":"🗣️ Speaking","desc":"Gapirish simulyatsiyasi — javoblaringizni yozing. Ravonlik, lug'at va batafsil javobga e'tibor bering.",
   "questions":[
    {"q":"Part 1: Tell me about your hometown. What do you like most about living there?","t":"essay","mw":40,"a":""},
    {"q":"Part 1: Do you prefer reading books or watching movies? Why?","t":"essay","mw":40,"a":""},
    {"q":"Part 1: How do you usually spend your weekends?","t":"essay","mw":40,"a":""},
    {"q":"Part 2 — Cue Card: Describe a memorable journey you have taken. You should say:\n- Where you went\n- Who you went with\n- What you did there\n- And explain why it was memorable\n\nWrite at least 100 words.","t":"essay","mw":80,"a":""},
    {"q":"Part 3: How has technology changed the way people travel? Give specific examples.","t":"essay","mw":60,"a":""},
    {"q":"Part 3: Do you think international travel helps people understand different cultures? Why or why not?","t":"essay","mw":60,"a":""},
   ]},
]

# ═══════════════════════════════════════════════
# CEFR SAVOLLARI (A1 dan C2 gacha)
# ═══════════════════════════════════════════════
CEFR = [
  {"name":"📖 Reading","desc":"Savollar qiyinlik darajasi bo'yicha A1 dan C2 gacha oshib boradi.",
   "questions":[
    {"q":"Read: 'My name is Anna. I am 10 years old. I have a cat. Its name is Milo.'\n\nHow old is Anna?","t":"mcq","lv":"A1","o":["8","9","10","11"],"a":"10"},
    {"q":"Read: 'Tom likes apples. He eats two apples every day.'\n\nWhat does Tom like?","t":"mcq","lv":"A1","o":["Oranges","Bananas","Apples","Grapes"],"a":"Apples"},
    {"q":"Read: 'Maria went to the supermarket yesterday. She bought milk, bread, and eggs. The total cost was $12.50.'\n\nWhere did Maria go?","t":"mcq","lv":"A2","o":["The park","The supermarket","The library","The school"],"a":"The supermarket"},
    {"q":"Read: 'The train to London departs at 9:15 AM from Platform 3. Passengers should arrive 10 minutes early.'\n\nWhat time should passengers arrive?","t":"mcq","lv":"A2","o":["9:00 AM","9:05 AM","9:10 AM","9:15 AM"],"a":"9:05 AM"},
    {"q":"Read: 'Despite the heavy rain, the outdoor concert went ahead as planned. The organisers had prepared a tent large enough for the audience.'\n\nWhy was the concert not cancelled?","t":"mcq","lv":"B1","o":["The rain stopped","A tent was prepared","It moved indoors","The audience refused to leave"],"a":"A tent was prepared"},
    {"q":"Read: 'Renewable energy sources such as solar and wind power are becoming increasingly affordable. Many governments now offer incentives to encourage adoption.'\n\nWhat makes adoption easier?","t":"mcq","lv":"B1","o":["Higher prices","Government incentives","Less sunlight","Fewer wind farms"],"a":"Government incentives"},
    {"q":"Read: 'The phenomenon of confirmation bias refers to the tendency of individuals to seek out information that supports their pre-existing beliefs while ignoring contradictory evidence.'\n\nConfirmation bias involves:","t":"mcq","lv":"B2","o":["Accepting all evidence equally","Seeking information that confirms existing beliefs","Changing beliefs based on new data","Ignoring all information"],"a":"Seeking information that confirms existing beliefs"},
    {"q":"Read: 'Inflation erodes purchasing power, meaning consumers can buy fewer goods with the same amount of money over time.'\n\nWhat does inflation erode?","t":"mcq","lv":"B2","o":["Tax rates","Employment rates","Purchasing power","Interest rates"],"a":"Purchasing power"},
    {"q":"Read: 'The juxtaposition of classical architecture with contemporary glass facades in urban landscapes has generated considerable debate among urban planners.'\n\nThe debate centres on:","t":"mcq","lv":"C1","o":["Building costs","Whether mixing styles helps or hinders visual harmony","Glass quality","Classical preservation"],"a":"Whether mixing styles helps or hinders visual harmony"},
    {"q":"Read: 'Notwithstanding the ostensible benefits of globalisation, critics contend that it has exacerbated socioeconomic disparities within developing nations.'\n\n'Exacerbated' most closely means:","t":"mcq","lv":"C1","o":["Reduced","Worsened","Maintained","Balanced"],"a":"Worsened"},
    {"q":"Read: 'The epistemological implications of quantum mechanics challenge the deterministic paradigm that underpinned Newtonian physics, suggesting that at subatomic levels, reality is fundamentally probabilistic rather than fixed.'\n\nThe passage argues that quantum mechanics:","t":"mcq","lv":"C2","o":["Confirms Newtonian physics","Suggests reality is probabilistic at subatomic levels","Has no philosophical implications","Supports determinism"],"a":"Suggests reality is probabilistic at subatomic levels"},
    {"q":"Read: 'The author's sardonic prose belies a profound empathy for the marginalised characters, creating a literary dissonance that compels readers to interrogate their own assumptions.'\n\n'Belies' in this context means:","t":"mcq","lv":"C2","o":["Confirms","Disguises or contradicts","Emphasises","Eliminates"],"a":"Disguises or contradicts"},
   ]},
  {"name":"🎧 Listening","desc":"Transkriptlarni o'qing va har xil darajadagi tushunish savollariga javob bering.",
   "questions":[
    {"q":"Transcript: 'Hello, I would like a coffee, please. — Sure, that will be two dollars.'\n\nHow much is the coffee?","t":"mcq","lv":"A1","o":["$1","$2","$3","$5"],"a":"$2"},
    {"q":"Transcript: 'Excuse me, where is the bus stop? — Go straight and turn left at the bank.'\n\nWhere should the person turn?","t":"mcq","lv":"A1","o":["At the school","At the hospital","At the bank","At the park"],"a":"At the bank"},
    {"q":"Transcript: 'The flight to Paris has been delayed by two hours due to fog. Passengers should wait at Gate 14.'\n\nWhy is the flight delayed?","t":"mcq","lv":"A2","o":["Snow","Fog","Rain","Wind"],"a":"Fog"},
    {"q":"Transcript: 'I've been working at this company for three years. Before that, I was a teacher for five years at a local school.'\n\nHow long was the speaker a teacher?","t":"mcq","lv":"A2","o":["2 years","3 years","4 years","5 years"],"a":"5 years"},
    {"q":"Transcript: 'The museum has introduced a new policy. Photography is now allowed in all galleries except the Renaissance wing, where flash photography remains prohibited.'\n\nWhere is photography restricted?","t":"mcq","lv":"B1","o":["All galleries","The modern wing","The Renaissance wing","The entrance hall"],"a":"The Renaissance wing"},
    {"q":"Transcript: 'According to the survey, 68% of respondents preferred remote work. However, 42% reported feelings of isolation.'\n\nWhat percentage felt isolated?","t":"mcq","lv":"B1","o":["32%","42%","58%","68%"],"a":"42%"},
    {"q":"Transcript: 'The symposium addressed the interplay between AI and ethical governance. Dr. Huang emphasised the need for regulatory frameworks that are adaptive rather than prescriptive.'\n\nDr. Huang advocates for regulations that are:","t":"mcq","lv":"B2","o":["Strict and unchanging","Adaptive rather than prescriptive","Voluntary","Eliminated entirely"],"a":"Adaptive rather than prescriptive"},
    {"q":"Transcript: 'The lecturer argued that misinformation is not merely a technological problem but a failure of critical literacy across educational systems.'\n\nThe main cause of misinformation is:","t":"mcq","lv":"C1","o":["Social media algorithms","Government censorship","A failure of critical literacy","Lack of internet access"],"a":"A failure of critical literacy"},
    {"q":"Transcript: 'The commodification of higher education has engendered a paradigm in which knowledge is valued instrumentally rather than intrinsically.'\n\n'Engendered' most closely means:","t":"mcq","lv":"C1","o":["Destroyed","Produced or caused","Prevented","Simplified"],"a":"Produced or caused"},
    {"q":"Transcript: 'The dialectical tension between state sovereignty and supranational governance constitutes one of the most intractable challenges in contemporary geopolitics.'\n\n'Intractable' means:","t":"mcq","lv":"C2","o":["Simple","Moderate","Very difficult to resolve","Irrelevant"],"a":"Very difficult to resolve"},
   ]},
  {"name":"📝 Grammatika","desc":"Grammatika va lug'at bilimingizni turli darajalarda tekshiring.",
   "questions":[
    {"q":"She ___ a student.","t":"mcq","lv":"A1","o":["am","is","are","be"],"a":"is"},
    {"q":"I ___ to school every day.","t":"mcq","lv":"A1","o":["go","goes","going","gone"],"a":"go"},
    {"q":"They ___ football when it started raining.","t":"mcq","lv":"A2","o":["play","played","were playing","have played"],"a":"were playing"},
    {"q":"If I ___ enough money, I would buy a new car.","t":"mcq","lv":"B1","o":["have","had","will have","having"],"a":"had"},
    {"q":"She asked me where I ___.","t":"mcq","lv":"B1","o":["live","lived","living","am live"],"a":"lived"},
    {"q":"By the time we arrived, the film ___.","t":"mcq","lv":"B2","o":["started","has started","had started","was starting"],"a":"had started"},
    {"q":"The report ___ by the committee before the deadline.","t":"mcq","lv":"B2","o":["was completed","completed","has completing","is complete"],"a":"was completed"},
    {"q":"He spoke ___ eloquently that the audience was moved to tears.","t":"mcq","lv":"C1","o":["such","so","very","too"],"a":"so"},
    {"q":"Had I known about the consequences, I ___ differently.","t":"mcq","lv":"C1","o":["would act","would have acted","will act","acted"],"a":"would have acted"},
    {"q":"___ it not been for her intervention, the project would have failed.","t":"mcq","lv":"C2","o":["Had","Have","Has","If"],"a":"Had"},
    {"q":"The government's ___ to address climate change has drawn widespread criticism.","t":"mcq","lv":"C2","o":["failure","failing","fail","failedness"],"a":"failure"},
   ]},
  {"name":"✍️ Writing","desc":"Yozma topshiriqlarni bajaring. Lug'at, grammatika va mantiqiy izchillik baholanadi.",
   "questions":[
    {"q":"Write a short message (30-50 words) to a friend inviting them to your birthday party. Include the date, time, and place.","t":"essay","lv":"A1-A2","mw":20,"a":""},
    {"q":"Write a paragraph (80-120 words) describing the advantages and disadvantages of living in a big city.","t":"essay","lv":"B1-B2","mw":60,"a":""},
    {"q":"Write an essay (150-200 words) discussing whether social media has a positive or negative effect on society. Provide arguments for both sides and state your opinion.","t":"essay","lv":"C1-C2","mw":120,"a":""},
   ]},
]

# ═══════════════════════════════════════════════
# YORDAMCHI FUNKSIYALAR
# ═══════════════════════════════════════════════
def secs():
    return IELTS if st.session_state.test_type=="ielts" else CEFR

def total_q():
    return sum(len(s["questions"]) for s in secs())

def global_idx():
    ss=secs(); idx=0
    for i in range(st.session_state.cs): idx+=len(ss[i]["questions"])
    return idx+st.session_state.cq

def eval_essay(text,mw):
    if not text or not text.strip(): return 0.0
    w=text.split(); wc=len(w); u=len(set(x.lower() for x in w))
    ls=min(wc/max(mw,1),1.0)
    vs=min(u/max(wc*0.5,1),1.0) if wc>0 else 0
    sn=max(text.count('.')+text.count('!')+text.count('?'),1)
    cs=min((wc/sn)/15,1.0)
    return min(ls*0.4+vs*0.3+cs*0.3,1.0)

def calc_ielts():
    scores=[]
    for si,sec in enumerate(IELTS):
        c=0; t=len(sec["questions"])
        for qi,q in enumerate(sec["questions"]):
            ua=st.session_state.ans.get(f"i_{si}_{qi}","")
            if q["t"]=="essay": c+=eval_essay(ua,q.get("mw",50))
            elif q["t"]=="fill": c+=1 if ua and q["a"].lower() in ua.lower() else 0
            else: c+=1 if ua==q["a"] else 0
        p=c/t if t>0 else 0
        b=max(1.0,min(9.0,round(p*9*2)/2))
        scores.append({"n":sec["name"],"b":b,"p":p})
    ov=round(sum(s["b"] for s in scores)/len(scores)*2)/2
    return scores,ov

def calc_cefr():
    wm={"A1":1,"A2":2,"B1":3,"B2":4,"C1":5,"C2":6,"A1-A2":1.5,"B1-B2":3.5,"C1-C2":5.5}
    scores=[]; tw=0; twt=0
    for si,sec in enumerate(CEFR):
        c=0; t=len(sec["questions"])
        for qi,q in enumerate(sec["questions"]):
            ua=st.session_state.ans.get(f"c_{si}_{qi}","")
            w=wm.get(q.get("lv","B1"),3)
            ok=False
            if q["t"]=="essay":
                s=eval_essay(ua,q.get("mw",50)); ok=s>0.3; tw+=s*w
            elif q["t"]=="fill":
                ok=bool(ua and q["a"].lower() in ua.lower())
                if ok: tw+=w
            else:
                ok=(ua==q["a"])
                if ok: tw+=w
            twt+=w
            if ok: c+=1
        p=c/t if t>0 else 0
        scores.append({"n":sec["name"],"p":p,"c":c,"t":t})
    r=tw/twt if twt>0 else 0
    if r>=0.85: lv="C2"
    elif r>=0.70: lv="C1"
    elif r>=0.55: lv="B2"
    elif r>=0.40: lv="B1"
    elif r>=0.25: lv="A2"
    else: lv="A1"
    return scores,lv,r

BAND_DESC={
    9.0:("Ekspert","Tilni to'liq mukammal bilish."),
    8.5:("Juda yaxshi","Tilni deyarli mukammal bilish."),
    8.0:("Juda yaxshi","Tilni yuqori darajada bilish."),
    7.5:("Yaxshi","Tilni yaxshi egallagan, ba'zi noaniqliklar mavjud."),
    7.0:("Yaxshi","Tilni yaxshi bilish, vaqti-vaqti bilan xatoliklar."),
    6.5:("Malakali","Tilni umumiy samarali bilish."),
    6.0:("Malakali","Tilni yetarli darajada bilish."),
    5.5:("O'rtacha","Tilni qisman bilish, ko'p vaziyatlarda tushunish."),
    5.0:("O'rtacha","Tilni qisman bilish."),
    4.5:("Cheklangan","Asosiy vaziyatlarda cheklangan bilim."),
    4.0:("Cheklangan","Tanish vaziyatlardagina tushunish."),
    3.5:("Juda cheklangan","Faqat tanish vaziyatlarda umumiy ma'noni tushunish."),
    3.0:("Juda cheklangan","Faqat umumiy ma'noni tushunish."),
}

CEFR_DESC={
    "C2":("Mukammallik","Siz deyarli hamma narsani osongina tushuna olasiz. Ajoyib natija! 🏆"),
    "C1":("Yuqori operatsion malaka","Siz murakkab va uzun matnlarni tushunasiz, yashirin ma'nolarni sezasiz."),
    "B2":("Yuqori o'rta daraja","Siz murakkab matnlarning asosiy g'oyalarini tushuna olasiz."),
    "B1":("O'rta daraja","Siz sayohat va kundalik vaziyatlarda o'zingizni tuta olasiz."),
    "A2":("Boshlang'ich","Siz eng zarur mavzularga oid jumla va iboralarni tushunasiz."),
    "A1":("Yangi boshlagan","Siz oddiy kundalik iboralarni tushunasiz va ishlatasiz."),
}

def motivation(tt,sc):
    if tt=="ielts":
        if sc>=7.0: return "🏆 Zo'r natija! Siz ingliz tilini a'lo darajada bilasiz!"
        if sc>=5.5: return "💪 Yaxshi ish! Mustahkam poydevor bor. Lug'at va murakkab tuzilmalarga e'tibor bering."
        return "📚 Yaxshi boshlang'ich! Muntazam mashq bilan ballingiz sezilarli oshadi."
    else:
        if sc in ("C1","C2"): return "🏆 Ajoyib! Siz yuqori darajada ingliz tilini bilasiz!"
        if sc in ("B1","B2"): return "💪 Barakalla! O'rta darjadasiz. Muntazam mashq bilan yanada olg'a boresiz."
        return "📚 Poydevor quryapsiz! Kundalik lug'at va oddiy grammatikaga e'tibor bering."

def footer():
    st.markdown("""
    <div class="footer-pro">
        <p>🌐 <strong>LinguaLevel Pro</strong> — Professional Til Baholash Platformasi</p>
        <p>Streamlit yordamida yaratildi ❤️ | © 2026 LinguaLevel Pro. Barcha huquqlar himoyalangan.</p>
    </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════
# SAHIFA: BOSH SAHIFA
# ═══════════════════════════════════════════════
def page_welcome():
    st.markdown('<h1 class="hero-title">🌐 IELTS & CEFR Darajangizni Aniqlang</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-sub">Professional til baholash platformasi — Ingliz tili bilim darajangizni aniqlang</p>', unsafe_allow_html=True)

    _,cc,_=st.columns([1,2,1])
    with cc:
        st.markdown("""
        <div class="glass-card" style="text-align:center;">
            <h3 style="color:var(--t1);margin-bottom:0.5rem;">LinguaLevel Pro ga xush kelibsiz! 🎓</h3>
            <p style="color:var(--t2);line-height:1.8;">
                Bizning professional baholash vositalarimiz yordamida ingliz tili bilimingizni sinab ko'ring.
                <strong style="color:var(--p2);">IELTS amaliy test</strong> yoki
                <strong style="color:var(--acc);">CEFR darajasini baholash</strong> ni tanlang.
            </p>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    c1,c2=st.columns(2)
    with c1:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color:var(--t1);">📝 IELTS Amaliy Test</h3>
            <p style="color:var(--t2);">Listening, Reading, Writing va Speaking bo'limlarini qamrab oluvchi to'liq amaliy test. 1.0 dan 9.0 gacha band ball oling.</p>
            <p style="color:var(--p2);font-size:0.85rem;font-weight:600;">⏱ ~30 daqiqa • 32 ta savol • 4 bo'lim</p>
        </div>""", unsafe_allow_html=True)
        if st.button("🚀 IELTS Testni Boshlash", key="bi", use_container_width=True):
            st.session_state.update(test_type="ielts",page="test",cs=0,cq=0,ans={},done=False)
            st.rerun()
    with c2:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color:var(--t1);">🌍 CEFR Darajasini Baholash</h3>
            <p style="color:var(--t2);">A1 (Boshlang'ich) dan C2 (Mukammallik) gacha bo'lgan darajangizni aniqlash uchun progressiv qiyinlikdagi test.</p>
            <p style="color:var(--acc);font-size:0.85rem;font-weight:600;">⏱ ~20 daqiqa • 36 ta savol • 4 bo'lim</p>
        </div>""", unsafe_allow_html=True)
        if st.button("🚀 CEFR Baholashni Boshlash", key="bc", use_container_width=True):
            st.session_state.update(test_type="cefr",page="test",cs=0,cq=0,ans={},done=False)
            st.rerun()

    st.markdown("---")
    f1,f2,f3,f4=st.columns(4)
    feats=[
        ("📊","Batafsil natijalar","Har bir bo'lim bo'yicha batafsil tahlil va tavsiyalar."),
        ("🎯","Haqiqiy savollar","Rasmiy test formatlariga asoslangan savollar."),
        ("⚡","Tezkor natija","Natijangizni bir zumda oling."),
        ("🔒","Xavfsiz","Ma'lumotlaringiz himoyalangan."),
    ]
    for col,f in zip([f1,f2,f3,f4],feats):
        with col:
            st.markdown(f"""<div class="glass-card" style="text-align:center;">
                <p class="feat-icon">{f[0]}</p>
                <h4 style="color:var(--t1);font-size:1rem;">{f[1]}</h4>
                <p style="color:var(--t2);font-size:0.85rem;">{f[2]}</p>
            </div>""", unsafe_allow_html=True)
    footer()


# ═══════════════════════════════════════════════
# SAHIFA: TEST
# ═══════════════════════════════════════════════
def page_test():
    ss=secs(); si=st.session_state.cs; qi=st.session_state.cq
    sec=ss[si]; q=sec["questions"][qi]
    pf="i" if st.session_state.test_type=="ielts" else "c"
    ak=f"{pf}_{si}_{qi}"; tq=total_q(); gi=global_idx()

    lbl="IELTS Amaliy Test" if pf=="i" else "CEFR Darajasini Baholash"
    st.markdown(f'<h2 class="hero-title" style="font-size:1.8rem;">🌐 {lbl}</h2>', unsafe_allow_html=True)

    prog=(gi+1)/tq
    st.markdown(f'<p class="prog-label">📍 Bo\'lim {si+1}/{len(ss)} — Savol {qi+1}/{len(sec["questions"])} — Umumiy: {gi+1}/{tq}</p>', unsafe_allow_html=True)
    st.progress(prog)

    st.markdown(f'<div class="sec-header">{sec["name"]} — {sec["desc"]}</div>', unsafe_allow_html=True)

    if "passage" in sec:
        exp = qi==0
        with st.expander("📄 Matnni o'qish uchun bosing" if exp else "📄 Matnni qayta o'qish", expanded=exp):
            st.markdown(f'<div class="passage-box">{sec["passage"]}</div>', unsafe_allow_html=True)

    lb=""
    if "lv" in q:
        lb=f'<span class="level-badge">{q["lv"]}</span>'

    st.markdown(f"""
    <div class="q-card">
        <div class="q-num">Savol {qi+1} / {len(sec["questions"])}{lb}</div>
        <p style="color:var(--t1);font-size:1.1rem;line-height:1.8;">{q["q"]}</p>
    </div>""", unsafe_allow_html=True)

    ex=st.session_state.ans.get(ak,"")
    if q["t"]=="mcq":
        o=q["o"]; ix=o.index(ex) if ex in o else None
        ch=st.radio("Javobingizni tanlang:",o,index=ix,key=f"r_{ak}")
        st.session_state.ans[ak]=ch
    elif q["t"]=="fill":
        v=st.text_input("Javobingizni yozing:",value=ex or "",key=f"f_{ak}")
        st.session_state.ans[ak]=v
    elif q["t"]=="essay":
        mw=q.get("mw",50)
        v=st.text_area(f"Javobingizni yozing (kamida ~{mw} so'z):",value=ex or "",height=200,key=f"e_{ak}")
        st.session_state.ans[ak]=v
        wc=len(v.split()) if v else 0
        cl="#10B981" if wc>=mw else "#F59E0B"
        st.markdown(f'<p style="color:{cl};font-size:0.85rem;">📝 So\'z soni: {wc} / {mw} minimum</p>', unsafe_allow_html=True)

    st.markdown("---")
    n1,n2,n3=st.columns(3)
    with n1:
        if si>0 or qi>0:
            if st.button("⬅️ Oldingi",key="bp",use_container_width=True):
                if qi>0: st.session_state.cq=qi-1
                else: st.session_state.cs=si-1; st.session_state.cq=len(ss[si-1]["questions"])-1
                st.rerun()
    with n2:
        if st.button("🏠 Bosh sahifa",key="bh",use_container_width=True):
            st.session_state.page="welcome"; st.rerun()
    with n3:
        lq=qi==len(sec["questions"])-1; ls=si==len(ss)-1
        if lq and ls:
            if st.button("✅ Testni topshirish",key="bs",use_container_width=True):
                st.session_state.update(done=True,page="results"); st.rerun()
        else:
            if st.button("Keyingi ➡️",key="bn",use_container_width=True):
                if lq: st.session_state.cs=si+1; st.session_state.cq=0
                else: st.session_state.cq=qi+1
                st.rerun()
    footer()


# ═══════════════════════════════════════════════
# SAHIFA: NATIJALAR
# ═══════════════════════════════════════════════
def page_results():
    st.markdown('<h1 class="hero-title">📊 Natijalaringiz</h1>', unsafe_allow_html=True)
    st.balloons()

    if st.session_state.test_type=="ielts":
        scores,ov=calc_ielts()
        d=BAND_DESC.get(ov,("",""))
        st.markdown(f"""
        <div class="result-hero">
            <p style="color:var(--t2);font-size:1.1rem;">Sizning taxminiy IELTS Band Balingiz</p>
            <div class="big-score">{ov}</div>
            <p style="color:var(--t1);font-size:1.4rem;font-weight:700;margin-top:0.5rem;">{d[0]}</p>
            <p style="color:var(--t2);margin-top:0.5rem;">{d[1]}</p>
        </div>""", unsafe_allow_html=True)
        st.markdown(f'<p style="color:var(--t1);font-size:1.1rem;text-align:center;">{motivation("ielts",ov)}</p>', unsafe_allow_html=True)
        st.markdown("### 📋 Bo'limlar bo'yicha natijalar")
        for s in scores:
            st.markdown(f"""
            <div class="score-row">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span style="color:var(--t1);font-weight:600;">{s["n"]}</span>
                    <span style="color:var(--p2);font-weight:800;font-size:1.3rem;">Band {s["b"]}</span>
                </div>
            </div>""", unsafe_allow_html=True)
            st.progress(s["p"])
    else:
        scores,lv,r=calc_cefr()
        d=CEFR_DESC.get(lv,("",""))
        st.markdown(f"""
        <div class="result-hero">
            <p style="color:var(--t2);font-size:1.1rem;">Sizning taxminiy CEFR Darajangiz</p>
            <div class="big-score">{lv}</div>
            <p style="color:var(--t1);font-size:1.4rem;font-weight:700;margin-top:0.5rem;">{d[0]}</p>
            <p style="color:var(--t2);margin-top:0.5rem;">{d[1]}</p>
        </div>""", unsafe_allow_html=True)
        st.markdown(f'<p style="color:var(--t1);font-size:1.1rem;text-align:center;">{motivation("cefr",lv)}</p>', unsafe_allow_html=True)
        st.markdown("### 📋 Bo'limlar bo'yicha natijalar")
        for s in scores:
            st.markdown(f"""
            <div class="score-row">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span style="color:var(--t1);font-weight:600;">{s["n"]}</span>
                    <span style="color:var(--acc);font-weight:800;">{s["c"]}/{s["t"]} to'g'ri ({int(s["p"]*100)}%)</span>
                </div>
            </div>""", unsafe_allow_html=True)
            st.progress(s["p"])

    st.markdown("---")
    st.markdown("### 💡 Yaxshilanish uchun maslahatlar")
    st.markdown("""
    <div class="glass-card">
        <ul style="color:var(--t2);line-height:2.2;font-size:1rem;">
            <li>📖 <strong>O'qish</strong>: Har kuni ingliz tilidagi gazeta, jurnal va ilmiy maqolalar o'qing.</li>
            <li>🎧 <strong>Tinglash</strong>: Ingliz tilidagi podkastlar, TED ma'ruzalar va yangiliklarni tinglang.</li>
            <li>✍️ <strong>Yozish</strong>: Esse yozing va grammatika hamda izchillik bo'yicha fikr oling.</li>
            <li>🗣️ <strong>Gapirish</strong>: Ona tilida so'zlashuvchilar bilan suhbatlashing.</li>
            <li>📝 <strong>Grammatika</strong>: Conditional, passive voice va reported speech kabi murakkab tuzilmalarni takrorlang.</li>
            <li>📚 <strong>Lug'at</strong>: Har kuni 10 ta yangi so'z o'rganing va ularni jumla ichida ishlating.</li>
        </ul>
    </div>""", unsafe_allow_html=True)

    st.markdown("---")
    c1,c2=st.columns(2)
    with c1:
        if st.button("🔄 Boshqa test topshirish",key="br",use_container_width=True):
            st.session_state.update(page="welcome",test_type=None,ans={},done=False,cs=0,cq=0)
            st.rerun()
    with c2:
        if st.button("📝 Javoblarni ko'rish",key="bv",use_container_width=True):
            st.session_state.page="review"; st.rerun()
    footer()


# ═══════════════════════════════════════════════
# SAHIFA: JAVOBLARNI KO'RISH
# ═══════════════════════════════════════════════
def page_review():
    st.markdown('<h1 class="hero-title">📝 Javoblarni Ko\'rish</h1>', unsafe_allow_html=True)
    ss=secs(); pf="i" if st.session_state.test_type=="ielts" else "c"
    for si,sec in enumerate(ss):
        st.markdown(f'<div class="sec-header">{sec["name"]}</div>', unsafe_allow_html=True)
        for qi,q in enumerate(sec["questions"]):
            k=f"{pf}_{si}_{qi}"; ua=st.session_state.ans.get(k,"—")
            if q["t"]=="essay": cl="✍️ Esse (avtomatik baholandi)"; ok=None
            elif q["t"]=="fill": cl=f"✅ {q['a']}"; ok=bool(ua and q["a"].lower() in str(ua).lower())
            else: cl=f"✅ {q['a']}"; ok=(ua==q["a"])
            if ok is True: ic="✅"; bc="#10B981"
            elif ok is False: ic="❌"; bc="#EF4444"
            else: ic="✍️"; bc="#F59E0B"
            qt=q["q"][:120]+("..." if len(q["q"])>120 else "")
            uat=str(ua)[:200] if ua else "—"
            st.markdown(f"""
            <div class="review-item" style="background:rgba(30,27,75,0.5);border-left:4px solid {bc};">
                <p style="color:var(--t3);font-size:0.85rem;margin:0;">S{qi+1}: {qt}</p>
                <p style="color:var(--t1);margin:0.3rem 0 0;">{ic} Sizning javobingiz: <strong>{uat}</strong></p>
                <p style="color:#10B981;font-size:0.85rem;margin:0;">To'g'ri javob: {cl}</p>
            </div>""", unsafe_allow_html=True)
    st.markdown("---")
    if st.button("⬅️ Natijalarga qaytish",key="bbr",use_container_width=True):
        st.session_state.page="results"; st.rerun()
    footer()


# ═══════════════════════════════════════════════
# ASOSIY YO'NALTIRISH
# ═══════════════════════════════════════════════
p=st.session_state.page
if p=="welcome": page_welcome()
elif p=="test": page_test()
elif p=="results": page_results()
elif p=="review": page_review()
else: page_welcome()

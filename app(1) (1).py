import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO
from datetime import datetime

# ============================================================
# ADVANCE CAREER GUIDER AI | Class 12 Capstone Project
# Single-file Streamlit application
# ============================================================

st.set_page_config(
    page_title="Advance Career Guider AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------- DATA --------------------------
# Salary figures are illustrative monthly estimates, not guarantees.
CAREERS = [
    {"name":"Doctor (MBBS)","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Helping people","Healthcare","Research"],"qualification":"10+2 PCB; MBBS; internship; registration","entrance":"NEET-UG","duration":"5.5 years","skills":"Biology, communication, decision-making, empathy","importance":"Diagnoses illness, treats patients and supports public health.","pros":"Meaningful work; many specialisations; broad career options.","cons":"Long training; demanding hours; high responsibility.","growth":"Specialisation, super-specialisation, teaching, research and leadership.","difficulty":"High","opportunities":"Hospitals, clinics, public health, research and teaching.","salary":{"India":[50000,150000,300000],"USA":[7000,18000,30000],"UK":[3000,6500,11000],"Canada":[5000,12000,20000]}},
    {"name":"Dentist (BDS)","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Helping people","Healthcare","Business"],"qualification":"10+2 PCB; BDS; registration","entrance":"NEET-UG (admission rules vary)","duration":"5 years","skills":"Clinical precision, communication, hand skills","importance":"Prevents and treats oral and dental diseases.","pros":"Clinical practice; specialisation; scope for a clinic.","cons":"Equipment costs; building a patient base takes time.","growth":"MDS, private practice, hospitals, academics and research.","difficulty":"High","opportunities":"Dental hospitals, clinics, public health and academics.","salary":{"India":[25000,80000,180000],"USA":[8000,15000,25000],"UK":[2500,5000,8500],"Canada":[4500,9000,15000]}},
    {"name":"Nurse (BSc Nursing)","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Helping people","Healthcare","Teamwork"],"qualification":"10+2 with required subjects; BSc Nursing; registration","entrance":"Institution/state-specific nursing entrance tests","duration":"4 years","skills":"Patient care, observation, teamwork, communication","importance":"Provides essential patient care and coordinates treatment.","pros":"Wide healthcare demand; varied specialisations.","cons":"Shift duties; emotionally and physically demanding work.","growth":"Specialist nursing, administration, education and advanced practice.","difficulty":"Medium","opportunities":"Hospitals, clinics, community health and education.","salary":{"India":[18000,45000,90000],"USA":[5000,8500,12000],"UK":[2300,3500,5500],"Canada":[3500,6000,9000]}},
    {"name":"Pharmacist","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Healthcare","Research","Business"],"qualification":"10+2; DPharm or BPharm; registration where required","entrance":"Institution/state-specific admission tests","duration":"2–4 years","skills":"Chemistry, accuracy, medicine knowledge, communication","importance":"Supports safe and effective use of medicines.","pros":"Community, hospital and industry roles.","cons":"Regulatory responsibility; routine work in some roles.","growth":"Clinical pharmacy, regulatory affairs, industry and research.","difficulty":"Medium","opportunities":"Pharmacies, hospitals, pharma companies and regulators.","salary":{"India":[18000,45000,100000],"USA":[7000,11000,15000],"UK":[2500,4000,6500],"Canada":[4500,7500,11000]}},
    {"name":"Physiotherapist","category":"Medical","subjects":["Biology","Physics"],"interest":["Helping people","Healthcare","Sports"],"qualification":"10+2; BPT; registration as applicable","entrance":"University/state-specific admission","duration":"4–4.5 years","skills":"Anatomy, movement science, patience, communication","importance":"Helps people restore movement and function.","pros":"Work in hospitals, sports and rehabilitation.","cons":"Patient progress can be gradual; practical workload.","growth":"MPT, sports rehab, clinic ownership and teaching.","difficulty":"Medium","opportunities":"Hospitals, rehabilitation centres, sports and private clinics.","salary":{"India":[20000,50000,110000],"USA":[5000,8000,11000],"UK":[2300,3500,5000],"Canada":[3500,5500,8000]}},
    {"name":"Veterinarian","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Animals","Healthcare","Research"],"qualification":"10+2 PCB; BVSc & AH; registration","entrance":"NEET-UG or applicable institutional/state process","duration":"5–5.5 years","skills":"Animal biology, diagnosis, compassion, practical skills","importance":"Protects animal health, food safety and public health.","pros":"Diverse animal-care and public-sector roles.","cons":"Field work; challenging cases; variable work settings.","growth":"Specialisation, government services, research and practice.","difficulty":"High","opportunities":"Clinics, farms, government, labs and wildlife care.","salary":{"India":[25000,65000,130000],"USA":[6000,10000,16000],"UK":[2500,4500,7000],"Canada":[4000,7000,11000]}},
    {"name":"Biotechnologist","category":"Research","subjects":["Biology","Chemistry"],"interest":["Research","Technology","Healthcare"],"qualification":"10+2 science; BSc/BS or BTech; MSc often useful","entrance":"University-specific admission; exams vary","duration":"3–4 years undergraduate; further study optional","skills":"Molecular biology, lab methods, data analysis","importance":"Applies biology to medicine, agriculture and industry.","pros":"Research and industry pathways; interdisciplinary work.","cons":"Some research roles require postgraduate study.","growth":"R&D, bioinformatics, quality, regulatory and leadership.","difficulty":"High","opportunities":"Biotech, pharma, diagnostics, agriculture and research labs.","salary":{"India":[20000,60000,140000],"USA":[4500,8000,13000],"UK":[2200,4000,6500],"Canada":[3500,6000,9500]}},
    {"name":"Microbiologist","category":"Research","subjects":["Biology","Chemistry"],"interest":["Research","Healthcare","Science"],"qualification":"10+2 science; BSc/MSc Microbiology or related field","entrance":"University-specific","duration":"3 years undergraduate; postgraduate study often useful","skills":"Microbiology, lab safety, analysis, documentation","importance":"Studies microorganisms relevant to health, food and environment.","pros":"Healthcare, food, pharma and environmental applications.","cons":"Lab work can be repetitive; advanced roles may need MSc/PhD.","growth":"Research, quality assurance, diagnostics and teaching.","difficulty":"High","opportunities":"Diagnostic labs, food industry, pharma and research.","salary":{"India":[18000,50000,110000],"USA":[4000,7500,12000],"UK":[2000,3500,5500],"Canada":[3200,5500,8500]}},
    {"name":"Medical Lab Technologist","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Healthcare","Research","Technology"],"qualification":"10+2 science; BSc MLT or equivalent","entrance":"Institution-specific","duration":"3–4 years","skills":"Lab techniques, accuracy, quality control","importance":"Produces reliable test results used in diagnosis.","pros":"Essential healthcare role; multiple lab settings.","cons":"Accuracy pressure; shifts in some laboratories.","growth":"Specialised diagnostics, lab management and research.","difficulty":"Medium","opportunities":"Hospitals, diagnostic centres, blood banks and labs.","salary":{"India":[16000,40000,85000],"USA":[3500,5500,8000],"UK":[2000,3000,4500],"Canada":[3000,4500,6500]}},
    {"name":"Nutritionist / Dietitian","category":"Medical","subjects":["Biology","Chemistry"],"interest":["Helping people","Healthcare","Fitness"],"qualification":"Relevant bachelor's degree; professional credentials as applicable","entrance":"University-specific","duration":"3–4 years plus supervised practice where required","skills":"Nutrition science, communication, planning","importance":"Supports healthy eating and nutrition-related care.","pros":"Hospitals, community, sports and education options.","cons":"Requires evidence-based practice and client trust.","growth":"Clinical specialisation, sports nutrition, research and consulting.","difficulty":"Medium","opportunities":"Hospitals, wellness services, sports and public health.","salary":{"India":[20000,50000,100000],"USA":[3500,6000,9000],"UK":[2000,3300,5000],"Canada":[3000,5000,7500]}},
    {"name":"Biomedical Engineer","category":"Engineering","subjects":["Physics","Chemistry","Mathematics","Biology"],"interest":["Technology","Healthcare","Problem solving"],"qualification":"10+2 PCM; BTech Biomedical Engineering or related","entrance":"JEE Main, state or university exams (where applicable)","duration":"4 years","skills":"Physics, electronics, programming, design","importance":"Develops devices and systems used in healthcare.","pros":"Combines engineering and medicine; innovation opportunities.","cons":"Specialised openings may be concentrated in certain regions.","growth":"Medical devices, clinical engineering, R&D and management.","difficulty":"High","opportunities":"Medical-device firms, hospitals, labs and research.","salary":{"India":[25000,75000,160000],"USA":[5000,8500,14000],"UK":[2300,4000,6500],"Canada":[3500,6500,10000]}},
    {"name":"Mechanical Engineer","category":"Engineering","subjects":["Physics","Chemistry","Mathematics"],"interest":["Technology","Building things","Problem solving"],"qualification":"10+2 PCM; BTech/BE Mechanical Engineering","entrance":"JEE Main, state or university exams","duration":"4 years","skills":"Mechanics, CAD, mathematics, problem solving","importance":"Designs and improves machines, products and industrial systems.","pros":"Broad industrial applications; many specialisations.","cons":"Some roles involve plant or site work.","growth":"Design, manufacturing, automation, energy and management.","difficulty":"High","opportunities":"Manufacturing, automotive, energy, aerospace and consulting.","salary":{"India":[25000,70000,150000],"USA":[5000,8500,13000],"UK":[2300,3800,6000],"Canada":[3500,6000,9000]}},
    {"name":"Civil Engineer","category":"Engineering","subjects":["Physics","Chemistry","Mathematics"],"interest":["Building things","Problem solving","Public service"],"qualification":"10+2 PCM; BTech/BE Civil Engineering","entrance":"JEE Main, state or university exams","duration":"4 years","skills":"Structural concepts, surveying, CAD, project planning","importance":"Plans and maintains infrastructure such as buildings and roads.","pros":"Infrastructure projects; public and private sector options.","cons":"Site conditions and project deadlines can be demanding.","growth":"Structural, transport, water, project management and consulting.","difficulty":"High","opportunities":"Construction, infrastructure, government and consulting.","salary":{"India":[22000,65000,140000],"USA":[4500,7500,12000],"UK":[2200,3700,6000],"Canada":[3500,6000,9500]}},
    {"name":"Electrical Engineer","category":"Engineering","subjects":["Physics","Chemistry","Mathematics"],"interest":["Technology","Problem solving","Energy"],"qualification":"10+2 PCM; BTech/BE Electrical Engineering","entrance":"JEE Main, state or university exams","duration":"4 years","skills":"Circuit analysis, mathematics, electronics, safety","importance":"Designs electrical systems used in homes, industry and infrastructure.","pros":"Energy, electronics and automation sectors.","cons":"Safety-critical work; technical updates are continuous.","growth":"Power systems, renewables, control and leadership.","difficulty":"High","opportunities":"Power, manufacturing, renewables and infrastructure.","salary":{"India":[25000,75000,160000],"USA":[5000,8500,14000],"UK":[2300,4000,6500],"Canada":[3500,6500,10000]}},
    {"name":"Architect","category":"Design","subjects":["Mathematics","Physics","Fine Arts"],"interest":["Creativity","Building things","Design"],"qualification":"10+2; BArch; eligibility rules apply","entrance":"NATA or JEE Main Paper 2 (check current rules)","duration":"5 years","skills":"Design, drawing, spatial reasoning, communication","importance":"Shapes safe, functional and sustainable built environments.","pros":"Creative and technical work; varied projects.","cons":"Long projects; client and regulatory constraints.","growth":"Urban design, sustainability, project leadership and practice.","difficulty":"High","opportunities":"Architecture firms, planning, construction and self-employment.","salary":{"India":[25000,70000,150000],"USA":[4500,7500,12000],"UK":[2200,3800,6000],"Canada":[3500,6000,9500]}},
    {"name":"Data Scientist","category":"Technology","subjects":["Mathematics","Computer Science","Physics"],"interest":["Technology","Research","Problem solving"],"qualification":"Bachelor's in CS, statistics, mathematics or related field","entrance":"College admission requirements vary","duration":"3–4 years plus skill development","skills":"Python, statistics, SQL, machine learning, communication","importance":"Uses data to support decisions and build predictive systems.","pros":"Cross-industry demand; analytical and creative work.","cons":"Continuous learning; data quality challenges.","growth":"Senior data science, ML engineering, analytics leadership.","difficulty":"High","opportunities":"Technology, finance, healthcare, retail and research.","salary":{"India":[35000,110000,250000],"USA":[7000,12000,20000],"UK":[3000,5500,9000],"Canada":[4500,8000,13000]}},
    {"name":"Software Developer","category":"Technology","subjects":["Mathematics","Computer Science","Physics"],"interest":["Technology","Building things","Problem solving"],"qualification":"BTech/BCA/BSc CS or demonstrable equivalent skills","entrance":"College-specific; JEE for some engineering colleges","duration":"3–4 years commonly","skills":"Programming, algorithms, debugging, teamwork","importance":"Builds software used by people and organisations.","pros":"Many sectors; portfolio can demonstrate skills.","cons":"Deadlines; frequent technology changes.","growth":"Senior engineering, architecture, product and management.","difficulty":"Medium","opportunities":"IT firms, startups, government and freelance work.","salary":{"India":[25000,90000,220000],"USA":[6000,11000,18000],"UK":[2800,5000,8500],"Canada":[4000,7500,12000]}},
    {"name":"AI / Machine Learning Engineer","category":"Technology","subjects":["Mathematics","Computer Science","Physics"],"interest":["Technology","Research","Problem solving"],"qualification":"Computer science, mathematics or engineering degree; strong portfolio","entrance":"College-specific","duration":"3–4 years plus specialist learning","skills":"Python, linear algebra, statistics, ML, software engineering","importance":"Builds systems that learn patterns and assist decisions.","pros":"Emerging applications across industries.","cons":"Fast-changing field; strong maths and computing needed.","growth":"ML systems, research engineering, AI product and leadership.","difficulty":"Very High","opportunities":"Technology, healthcare, finance, manufacturing and research.","salary":{"India":[40000,130000,300000],"USA":[8000,15000,25000],"UK":[3500,6500,11000],"Canada":[5000,9500,16000]}},
    {"name":"Cybersecurity Analyst","category":"Technology","subjects":["Mathematics","Computer Science"],"interest":["Technology","Problem solving","Investigation"],"qualification":"Computer science, IT or cybersecurity degree/certifications","entrance":"College-specific","duration":"3–4 years; certifications vary","skills":"Networking, security fundamentals, scripting, analysis","importance":"Helps protect systems, networks and information.","pros":"Important across sectors; varied specialisations.","cons":"Continuous learning; incident response can be stressful.","growth":"Security engineering, penetration testing (authorised), architecture.","difficulty":"High","opportunities":"IT, banks, government, consulting and telecom.","salary":{"India":[30000,90000,200000],"USA":[5500,9500,15000],"UK":[2800,4800,7500],"Canada":[4000,7000,11000]}},
    {"name":"Web Developer","category":"Technology","subjects":["Computer Science","Mathematics","Fine Arts"],"interest":["Technology","Creativity","Building things"],"qualification":"Degree, diploma or portfolio-based skills","entrance":"Varies by institution","duration":"3–4 years degree; shorter learning routes exist","skills":"HTML, CSS, JavaScript, Python, UX and debugging","importance":"Creates websites and browser-based services.","pros":"Portfolio-friendly; freelance and company roles.","cons":"Competitive entry-level market; frequent updates.","growth":"Full-stack, cloud, UX engineering and technical leadership.","difficulty":"Medium","opportunities":"Agencies, startups, IT firms and independent work.","salary":{"India":[20000,65000,150000],"USA":[4500,8000,13000],"UK":[2200,4000,6500],"Canada":[3300,6000,9500]}},
    {"name":"Chartered Accountant","category":"Commerce","subjects":["Mathematics","Commerce"],"interest":["Business","Numbers","Problem solving"],"qualification":"CA course through ICAI route; eligibility and stages apply","entrance":"CA Foundation or applicable entry route","duration":"Varies; commonly several years","skills":"Accounting, taxation, audit, analysis, ethics","importance":"Supports reliable financial reporting and compliance.","pros":"Respected professional qualification; varied sectors.","cons":"Challenging examinations; demanding work periods.","growth":"Finance leadership, audit partner, consulting and practice.","difficulty":"Very High","opportunities":"Audit firms, companies, banks and own practice.","salary":{"India":[35000,100000,250000],"USA":[5000,9000,15000],"UK":[3000,5500,9000],"Canada":[4000,7500,12000]}},
    {"name":"Company Secretary","category":"Commerce","subjects":["Commerce","English"],"interest":["Business","Law","Leadership"],"qualification":"ICSI CS course and required training","entrance":"CSEET or applicable entry route; check current ICSI rules","duration":"Varies by entry route and completion","skills":"Corporate law, governance, drafting, communication","importance":"Supports corporate governance and legal compliance.","pros":"Specialist corporate role; leadership exposure.","cons":"Regulatory updates and deadlines are demanding.","growth":"Compliance head, governance, legal operations and consulting.","difficulty":"High","opportunities":"Companies, law firms, consulting and practice.","salary":{"India":[25000,75000,180000],"USA":[4500,8000,13000],"UK":[2500,4500,7500],"Canada":[3500,6000,9500]}},
    {"name":"Business Analyst","category":"Commerce","subjects":["Mathematics","Commerce","Computer Science"],"interest":["Business","Problem solving","Communication"],"qualification":"Bachelor's in business, economics, IT or related field","entrance":"College-specific","duration":"3–4 years","skills":"Data interpretation, Excel, SQL, communication","importance":"Connects business needs with practical solutions.","pros":"Cross-industry roles; combines people and data skills.","cons":"Ambiguous requirements; stakeholder coordination.","growth":"Product management, strategy and analytics leadership.","difficulty":"Medium","opportunities":"IT, banking, consulting, retail and operations.","salary":{"India":[30000,85000,180000],"USA":[5000,9000,14000],"UK":[2500,4500,7500],"Canada":[3500,6500,10000]}},
    {"name":"Economist","category":"Commerce","subjects":["Mathematics","Commerce","Humanities"],"interest":["Research","Numbers","Public service"],"qualification":"BA/BSc Economics; master's often needed for specialist roles","entrance":"University-specific","duration":"3 years undergraduate; postgraduate study optional/valuable","skills":"Econometrics, statistics, research, writing","importance":"Studies markets, policy and resource allocation.","pros":"Research, policy and finance opportunities.","cons":"Advanced roles often require postgraduate qualifications.","growth":"Policy research, consulting, academia and leadership.","difficulty":"High","opportunities":"Government, banks, think tanks and universities.","salary":{"India":[25000,80000,180000],"USA":[5000,9000,15000],"UK":[2500,4500,7500],"Canada":[3500,6500,10500]}},
    {"name":"Lawyer","category":"Humanities","subjects":["Humanities","English","Commerce"],"interest":["Law","Helping people","Communication"],"qualification":"3-year LLB after graduation or 5-year integrated law degree","entrance":"CLAT for participating NLUs; other university exams","duration":"3 or 5 years depending on route","skills":"Research, reasoning, writing, advocacy, ethics","importance":"Helps uphold rights, resolve disputes and interpret law.","pros":"Many specialisations; public service and private practice.","cons":"Early career can involve long hours and gradual progression.","growth":"Advocacy, judiciary (through exams), corporate law and academia.","difficulty":"High","opportunities":"Courts, firms, companies, government and NGOs.","salary":{"India":[20000,80000,250000],"USA":[6000,12000,22000],"UK":[3000,6500,12000],"Canada":[4500,8500,15000]}},
    {"name":"Psychologist","category":"Humanities","subjects":["Biology","Humanities"],"interest":["Helping people","Research","Healthcare"],"qualification":"Psychology degree; advanced qualifications and licensing depend on role","entrance":"University-specific","duration":"3 years undergraduate; postgraduate study often required","skills":"Listening, research methods, assessment, ethics","importance":"Studies behaviour and supports psychological wellbeing.","pros":"Healthcare, education, research and organisational roles.","cons":"Specialist practice requires further training and regulation checks.","growth":"Clinical, counselling, educational, research and organisational paths.","difficulty":"High","opportunities":"Hospitals, schools, organisations and research.","salary":{"India":[20000,60000,140000],"USA":[4500,8000,14000],"UK":[2200,4000,7000],"Canada":[3500,6000,10000]}},
    {"name":"Teacher / Lecturer","category":"Education","subjects":["Biology","Physics","Chemistry","Mathematics","English","Humanities"],"interest":["Teaching","Helping people","Communication"],"qualification":"Subject degree; BEd/NET or other requirements depend on level","entrance":"CTET/state TET for relevant school posts; UGC-NET for eligible college roles","duration":"3–4 years degree plus required qualification","skills":"Subject knowledge, explanation, planning, patience","importance":"Builds knowledge and skills in future generations.","pros":"Social impact; multiple subjects and institutions.","cons":"Preparation and assessment workload; hiring varies.","growth":"Senior teacher, academic leadership, research and administration.","difficulty":"Medium","opportunities":"Schools, colleges, coaching, online education and training.","salary":{"India":[20000,55000,110000],"USA":[3000,5500,8500],"UK":[2200,3500,5500],"Canada":[3500,5500,8000]}},
    {"name":"Journalist","category":"Humanities","subjects":["English","Humanities"],"interest":["Writing","Communication","Investigation"],"qualification":"Journalism/mass communication degree or strong portfolio","entrance":"University-specific","duration":"3 years commonly","skills":"Writing, verification, interviewing, media literacy","importance":"Reports information and helps public understanding.","pros":"Varied beats; digital and broadcast options.","cons":"Deadlines; accuracy and safety pressures.","growth":"Editor, investigative reporting, media production and communication.","difficulty":"Medium","opportunities":"Newsrooms, digital media, broadcasting and communications.","salary":{"India":[18000,50000,120000],"USA":[3000,5500,9000],"UK":[2000,3500,5500],"Canada":[2800,4500,7000]}},
    {"name":"Graphic Designer","category":"Design","subjects":["Fine Arts","Computer Science","English"],"interest":["Creativity","Design","Technology"],"qualification":"Design degree/diploma or portfolio-based skills","entrance":"Institute-specific design tests where applicable","duration":"3–4 years degree; other routes vary","skills":"Visual design, typography, layout, design software","importance":"Communicates ideas visually across print and digital media.","pros":"Creative portfolio; freelance and industry options.","cons":"Client revisions; competitive market.","growth":"Art direction, brand design, UX/UI and creative leadership.","difficulty":"Medium","opportunities":"Agencies, media, brands, publishing and freelance.","salary":{"India":[18000,50000,120000],"USA":[3500,6000,9500],"UK":[2000,3500,5500],"Canada":[2800,4500,7000]}},
    {"name":"Animator","category":"Design","subjects":["Fine Arts","Computer Science"],"interest":["Creativity","Technology","Storytelling"],"qualification":"Animation, design or media degree/diploma; portfolio","entrance":"Institute-specific","duration":"3–4 years commonly","skills":"Drawing, storytelling, 2D/3D tools, teamwork","importance":"Creates motion-based stories, explainers and visual experiences.","pros":"Film, games, advertising and education applications.","cons":"Project deadlines; portfolio quality matters.","growth":"Character, VFX, game animation and direction.","difficulty":"High","opportunities":"Studios, gaming, advertising and independent projects.","salary":{"India":[18000,55000,140000],"USA":[3500,6500,11000],"UK":[2000,3800,6500],"Canada":[2800,5000,8500]}},
    {"name":"Fashion Designer","category":"Design","subjects":["Fine Arts","Humanities"],"interest":["Creativity","Design","Business"],"qualification":"Fashion design degree/diploma; portfolio","entrance":"NIFT and institute-specific tests","duration":"3–4 years commonly","skills":"Textiles, sketching, trend research, presentation","importance":"Designs clothing and products that combine function and expression.","pros":"Creative industry; entrepreneurship options.","cons":"Competitive market; production and client constraints.","growth":"Design director, merchandising, labels and entrepreneurship.","difficulty":"High","opportunities":"Fashion houses, retail, costume and own label.","salary":{"India":[18000,55000,150000],"USA":[3500,6500,11000],"UK":[2000,3800,6500],"Canada":[2800,5000,8500]}},
    {"name":"Civil Services Officer","category":"Government","subjects":["Humanities","English","Biology","Physics","Chemistry","Mathematics"],"interest":["Public service","Leadership","Problem solving"],"qualification":"Recognised bachelor's degree; UPSC eligibility conditions apply","entrance":"UPSC Civil Services Examination; state PSC exams for state services","duration":"Graduation plus exam preparation","skills":"Analysis, writing, administration, integrity","importance":"Implements public policy and delivers public services.","pros":"Public impact; varied administrative responsibilities.","cons":"Highly competitive examination; transfers and pressure.","growth":"Progression through service rules and senior assignments.","difficulty":"Very High","opportunities":"Central and state government services.","salary":{"India":[56000,90000,180000],"USA":[0,0,0],"UK":[0,0,0],"Canada":[0,0,0]}},
    {"name":"Police Officer","category":"Government","subjects":["Humanities","Physical Education"],"interest":["Public service","Fitness","Leadership"],"qualification":"Education and physical standards depend on post","entrance":"UPSC, SSC, state police recruitment or other notified exams","duration":"Varies by post and training","skills":"Discipline, law awareness, communication, teamwork","importance":"Maintains public safety and supports law enforcement.","pros":"Public service; varied specialist units.","cons":"Shift work; demanding and sometimes risky duties.","growth":"Promotion through service rules and examinations.","difficulty":"High","opportunities":"Central forces, state police and specialist services.","salary":{"India":[25000,65000,130000],"USA":[3500,6000,9000],"UK":[2200,3500,5000],"Canada":[3500,5500,8000]}},
    {"name":"Sports Coach","category":"Sports","subjects":["Physical Education","Biology"],"interest":["Sports","Teaching","Leadership"],"qualification":"Sports science/physical education qualification; sport-specific credentials","entrance":"Institution and federation-specific","duration":"1–4 years depending on qualification","skills":"Coaching, sport knowledge, communication, planning","importance":"Develops athletic skills, teamwork and safe training habits.","pros":"Schools, clubs, academies and performance sport.","cons":"Evening/weekend work; results can be uncertain.","growth":"Head coach, performance director and sports administration.","difficulty":"Medium","opportunities":"Schools, academies, clubs and sports organisations.","salary":{"India":[18000,50000,120000],"USA":[2500,5000,9000],"UK":[1800,3500,6000],"Canada":[2500,4500,7500]}},
    {"name":"Sports Physiologist","category":"Sports","subjects":["Physical Education","Biology","Chemistry"],"interest":["Sports","Research","Healthcare"],"qualification":"Sports science/exercise physiology degree; postgraduate study useful","entrance":"University-specific","duration":"3–4 years plus specialisation","skills":"Exercise science, physiology, testing, data interpretation","importance":"Studies physical performance and supports evidence-based training.","pros":"Sports, health and research applications.","cons":"Specialist roles may require postgraduate training.","growth":"Performance science, research and programme leadership.","difficulty":"High","opportunities":"Sports teams, labs, fitness and research.","salary":{"India":[22000,60000,130000],"USA":[3500,6500,10500],"UK":[2000,3800,6000],"Canada":[3000,5200,8500]}},
    {"name":"Mathematician","category":"Research","subjects":["Mathematics","Physics"],"interest":["Research","Numbers","Problem solving"],"qualification":"BSc/BS Mathematics; MSc/PhD for many research roles","entrance":"University-specific","duration":"3 years undergraduate; higher study for research","skills":"Proof, modelling, statistics, logical reasoning","importance":"Develops mathematical methods used in science and industry.","pros":"Research, analytics, finance and teaching pathways.","cons":"Academic research commonly requires advanced study.","growth":"Research leadership, quantitative roles and academia.","difficulty":"Very High","opportunities":"Universities, research institutes, finance and technology.","salary":{"India":[25000,80000,180000],"USA":[4500,8500,14000],"UK":[2300,4200,7000],"Canada":[3500,6500,10500]}},
    {"name":"Physicist","category":"Research","subjects":["Physics","Mathematics"],"interest":["Research","Technology","Science"],"qualification":"BSc/BS Physics; MSc/PhD for research scientist roles","entrance":"University-specific; institute exams vary","duration":"3 years undergraduate; further study often needed","skills":"Mathematics, experimentation, modelling, coding","importance":"Advances understanding of matter, energy and physical systems.","pros":"Research and high-technology applications.","cons":"Many specialist roles need postgraduate study.","growth":"Research scientist, academia, instrumentation and applied physics.","difficulty":"Very High","opportunities":"Research labs, universities, energy and technology.","salary":{"India":[25000,75000,170000],"USA":[5000,9000,15000],"UK":[2300,4200,7000],"Canada":[3500,6500,10500]}},
    {"name":"Chemist","category":"Research","subjects":["Chemistry","Mathematics","Biology"],"interest":["Research","Science","Problem solving"],"qualification":"BSc Chemistry; MSc for many specialist roles","entrance":"University-specific","duration":"3 years undergraduate; postgraduate study useful","skills":"Lab methods, analytical chemistry, safety, documentation","importance":"Develops and tests materials, medicines and chemical processes.","pros":"Pharma, materials, environment and quality roles.","cons":"Lab safety and specialised training are essential.","growth":"R&D, quality leadership, process development and academia.","difficulty":"High","opportunities":"Pharma, chemical industry, labs and research.","salary":{"India":[20000,55000,120000],"USA":[4000,7500,12000],"UK":[2100,3500,5500],"Canada":[3200,5500,8500]}},
    {"name":"Agricultural Scientist","category":"Research","subjects":["Biology","Chemistry","Mathematics"],"interest":["Research","Environment","Helping people"],"qualification":"BSc Agriculture or related; MSc/PhD for research roles","entrance":"ICAR or university/state admission routes; check current rules","duration":"4 years BSc Agriculture commonly","skills":"Crop science, soil, statistics, field research","importance":"Improves crop production, sustainability and food security.","pros":"Research, extension, industry and public-sector roles.","cons":"Some work involves field conditions and travel.","growth":"Specialist research, policy, agribusiness and leadership.","difficulty":"High","opportunities":"Research institutes, government, agribusiness and NGOs.","salary":{"India":[25000,65000,140000],"USA":[4000,7500,12000],"UK":[2100,3700,6000],"Canada":[3200,5800,9000]}}
]

# Use the importance statement as each career's short description.
for career in CAREERS:
    career["description"] = career["importance"]

SUBJECTS = ["Biology","Physics","Chemistry","Mathematics","Computer Science","Artificial Intelligence","Commerce","Arts","Humanities","Fine Arts","Physical Education","English"]
INTERESTS = ["Helping people","Healthcare","Research","Technology","Problem solving","Building things","Business","Numbers","Law","Leadership","Creativity","Design","Writing","Communication","Teaching","Public service","Sports","Fitness","Animals","Environment","Storytelling","Investigation","Energy"]
COUNTRIES = {"India":"INR","USA":"USD","UK":"GBP","Canada":"CAD"}

# ----------------------------- STYLE -------------------------
def apply_theme(theme):
    if theme == "Dark":
        bg, card, text, muted = "#0b1220", "#121d30", "#f1f5f9", "#a8b5c7"
    else:
        bg, card, text, muted = "#f4f7fb", "#ffffff", "#172033", "#65748b"
    st.markdown(f"""
    <style>
    .stApp {{background:{bg}; color:{text};}}
    [data-testid="stSidebar"] {{background:{card};}}
    .hero {{padding:28px 30px;border-radius:22px;background:linear-gradient(120deg,#263d83,#6848a8 55%,#147d91);color:white;margin-bottom:18px;}}
    .hero h1 {{font-size: clamp(27px,4vw,42px);margin:0;font-weight:800;}}
    .hero p {{font-size:15px;opacity:.92;margin:8px 0 0;}}
    .metric-card {{background:{card};border:1px solid rgba(130,150,180,.22);padding:18px;border-radius:17px;min-height:105px;}}
    .metric-label {{color:{muted};font-size:13px;}}
    .metric-value {{font-size:26px;font-weight:800;color:{text};margin-top:4px;}}
    .career-card {{background:{card};border:1px solid rgba(130,150,180,.25);border-radius:16px;padding:17px;margin:8px 0;}}
    .tag {{display:inline-block;padding:4px 9px;border-radius:20px;background:rgba(80,120,220,.14);font-size:12px;margin:2px;}}
    .small-muted {{color:{muted};font-size:13px;}}
    div.stButton>button {{border-radius:11px;font-weight:650;}}
    </style>
    """, unsafe_allow_html=True)

def money(value, currency):
    symbols = {"INR":"₹","USD":"$","GBP":"£","CAD":"C$"}
    if not value:
        return "Not listed"
    return f"{symbols.get(currency, '')}{value:,.0f}"

def career_by_name(name):
    return next((c for c in CAREERS if c["name"] == name), None)

def recommend_careers(subjects, interests, skills, level):
    scored = []
    for c in CAREERS:
        subject_hits = len(set(subjects).intersection(c["subjects"]))
        interest_hits = len(set(interests).intersection(c["interest"]))
        skill_hits = sum(1 for s in skills if s.lower() in c["skills"].lower())
        score = subject_hits * 3 + interest_hits * 2 + skill_hits
        if score > 0:
            reasons = []
            if subject_hits:
                reasons.append(f"matches {subject_hits} selected subject(s)")
            if interest_hits:
                reasons.append(f"matches {interest_hits} interest(s)")
            if skill_hits:
                reasons.append("uses skills you selected")
            scored.append((score, c, "; ".join(reasons)))
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:8]

def build_pdf_report(student, selected_careers):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import mm
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=16*mm, leftMargin=16*mm, topMargin=16*mm, bottomMargin=16*mm)
        styles = getSampleStyleSheet()
        story = [Paragraph("ADVANCE CAREER GUIDER AI", styles["Title"]), Paragraph("Personal Career Exploration Report", styles["Heading2"]), Spacer(1, 8)]
        story.append(Paragraph(f"Student: {student} | Generated: {datetime.now().strftime('%d %b %Y')}", styles["Normal"]))
        story.append(Spacer(1, 12))
        for c in selected_careers:
            story.append(Paragraph(c["name"], styles["Heading2"]))
            story.append(Paragraph(c["description"], styles["BodyText"]))
            story.append(Paragraph(f"Qualification: {c['qualification']}", styles["BodyText"]))
            story.append(Paragraph(f"Entrance: {c['entrance']} | Duration: {c['duration']}", styles["BodyText"]))
            story.append(Paragraph(f"India monthly estimate: {money(c['salary']['India'][0], 'INR')}–{money(c['salary']['India'][2], 'INR')}", styles["BodyText"]))
            story.append(Spacer(1, 8))
        doc.build(story)
        return buffer.getvalue()
    except Exception as e:
        st.error(f"PDF could not be generated: {e}")
        return None

def assistant_reply(question):
    q = question.lower()
    if any(w in q for w in ["neet","mbbs","doctor","medical"]):
        return "For an MBBS pathway in India, students generally need 10+2 with the required PCB subjects and NEET-UG qualification. Check the current NTA information bulletin and counselling authority for eligibility, dates and seat rules. Related paths include BDS, nursing, physiotherapy, pharmacy and allied health."
    if any(w in q for w in ["salary","pay","income","earning"]):
        return "Salary depends on qualification, location, employer, experience and skills. Open Explore Careers, select a career and review its illustrative monthly entry, experienced and senior estimates. Treat them as planning ranges, not guaranteed offers."
    if any(w in q for w in ["engineering","jee","btech"]):
        return "Engineering commonly requires 10+2 with the subjects specified by the institution. JEE Main is used by many institutions, while state and university routes also exist. Compare branches by course content, accreditation, placements and your interest—not salary alone."
    if any(w in q for w in ["ca","chartered accountant","commerce","cs course"]):
        return "Commerce pathways include CA, Company Secretary, economics, finance, business analytics and management. Check ICAI or ICSI for current course stages and eligibility, and compare the study commitment with your interests."
    if any(w in q for w in ["law","clat","lawyer"]):
        return "Law can be studied through a 5-year integrated degree after Class 12 or a 3-year LLB after graduation. CLAT is an admission route for participating NLUs; other universities have their own processes."
    if any(w in q for w in ["artist","design","fine arts","animation"]):
        return "Creative careers value a strong portfolio. Explore graphic design, animation, fashion and architecture, then compare institute requirements, entrance tests, practical work and portfolio expectations."
    if any(w in q for w in ["biology","pcb","without neet"]):
        return "Biology students can explore medicine, nursing, physiotherapy, pharmacy, biotechnology, microbiology, agriculture, psychology and medical laboratory science. Entry requirements differ, so verify each institution's current prospectus."
    if any(w in q for w in ["choose","select","career","confused"]):
        return "Start with three things: subjects you enjoy, work you would like to do, and the training you are willing to complete. Use AI Career Recommendation and the Aptitude Test, then compare 2–3 realistic options. Discuss final choices with a qualified school counsellor."
    if any(w in q for w in ["exam","entrance","admission"]):
        return "Entrance examinations and eligibility change by course, institution and year. Use the career profile as a starting point, then confirm details from the official exam authority and institution prospectus."
    return "I am the built-in rule-based career assistant in this project, not a connected generative AI model. Ask about careers, courses, entrance exams, qualifications, salary estimates or career selection. You can also use Explore Careers for detailed profiles."

# ----------------------------- STATE -------------------------
if "saved" not in st.session_state: st.session_state.saved = []
if "history" not in st.session_state: st.session_state.history = []
if "recommendations" not in st.session_state: st.session_state.recommendations = []
if "quiz_answers" not in st.session_state: st.session_state.quiz_answers = {}
if "quiz_done" not in st.session_state: st.session_state.quiz_done = False
if "chat" not in st.session_state: st.session_state.chat = []
if "student_name" not in st.session_state: st.session_state.student_name = "Student"

# ----------------------------- SIDEBAR -----------------------
with st.sidebar:
    st.markdown("## 🎓 Career Guider AI")
    st.caption("Your career exploration companion")
    theme = st.radio("Appearance", ["Light","Dark"], horizontal=True, index=0)
    apply_theme(theme)
    st.divider()
    page = st.radio("NAVIGATION", [
        "🏠 Dashboard","🧭 AI Recommendation","🔎 Explore Careers","⚖️ Career Comparison",
        "🧠 Aptitude Test","🤖 AI Assistant","⭐ Saved Careers","🗺️ Career Roadmap","ℹ️ About Project"
    ])
    st.divider()
    st.caption("Class 12 Capstone Project")
    st.caption("Career information is educational guidance, not a guarantee.")

# ----------------------------- HEADER -------------------------
st.markdown("""
<div class="hero">
  <h1>ADVANCE CAREER GUIDER AI 🎓</h1>
  <p>Discover your strengths • Explore career pathways • Plan your future</p>
</div>
""", unsafe_allow_html=True)

# ----------------------------- DASHBOARD ----------------------
if page == "🏠 Dashboard":
    st.subheader("Welcome to your career dashboard")
    c1,c2,c3,c4 = st.columns(4)
    for col, label, value in [
        (c1,"Career options",str(len(CAREERS))),
        (c2,"Saved careers",str(len(st.session_state.saved))),
        (c3,"Explored careers",str(len(set(st.session_state.history)))),
        (c4,"Assistant","Ready")
    ]:
        with col:
            st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>',unsafe_allow_html=True)
    st.write("")
    left,right = st.columns([1.25,1])
    with left:
        st.markdown("### 🚀 Start exploring")
        st.write("Use the recommendation tool to match your subjects and interests with possible career paths.")
        if st.button("Find careers for me", type="primary", use_container_width=True):
            st.session_state["jump_recommend"] = True
            st.info("Choose **AI Recommendation** from the sidebar to begin.")
        st.markdown("### 📌 Recently explored")
        if st.session_state.history:
            for n in st.session_state.history[-5:][::-1]:
                st.write("•",n)
        else:
            st.caption("Your explored careers will appear here.")
    with right:
        st.markdown("### 📊 Career categories")
        counts = pd.Series([c["category"] for c in CAREERS]).value_counts().reset_index()
        counts.columns = ["Category","Careers"]
        fig = px.pie(counts, names="Category", values="Careers", hole=.48)
        fig.update_layout(margin=dict(t=10,b=10,l=0,r=0),height=300,legend_title_text="")
        st.plotly_chart(fig,use_container_width=True)
    st.markdown("### ✨ Popular pathways")
    popular = ["Doctor (MBBS)","Software Developer","Chartered Accountant","AI / Machine Learning Engineer"]
    cols = st.columns(4)
    for col,n in zip(cols,popular):
        c=career_by_name(n)
        with col:
            st.markdown(f'<div class="career-card"><b>{c["name"]}</b><p class="small-muted">{c["category"]}</p></div>',unsafe_allow_html=True)

# ----------------------------- RECOMMENDATION -----------------
elif page == "🧭 AI Recommendation":
    st.subheader("🎯 Personalized career recommendation")
    st.info("This version uses a transparent rule-based matching algorithm. It is not a live external AI model.")
    with st.form("recommend_form"):
        name = st.text_input("Your name", value=st.session_state.student_name)
        subjects = st.multiselect("Select your favourite subjects", SUBJECTS)
        interests = st.multiselect("Select your interests", INTERESTS)
        skills = st.multiselect("Which skills describe you?", ["Communication","Python","Mathematics","Creativity","Leadership","Research","Problem solving","Writing","Drawing","Teamwork","Analysis"])
        level = st.selectbox("Current education level", ["Class 10","Class 11","Class 12","Undergraduate","Graduate"])
        submitted = st.form_submit_button("✨ Generate my career matches", type="primary")
    if submitted:
        st.session_state.student_name = name.strip() or "Student"
        st.session_state.recommendations = recommend_careers(subjects,interests,skills,level)
        st.session_state.profile = {"subjects":subjects,"interests":interests,"skills":skills,"level":level}
    if st.session_state.recommendations:
        st.markdown(f"### Results for {st.session_state.student_name}")
        for score,c,reason in st.session_state.recommendations:
            with st.expander(f"{c['name']}  •  Match score {score}",expanded=True):
                st.write(c["description"])
                st.caption("Why it matched: "+reason)
                st.write("**Qualification:**",c["qualification"])
                st.write("**Typical entrance route:**",c["entrance"])
                if st.button("View full career profile",key="rec_"+c["name"]):
                    st.session_state.history.append(c["name"])
                    st.session_state["selected_career"] = c["name"]
                    st.info("Open Explore Careers and choose this career to see the complete profile.")

# ----------------------------- EXPLORE ------------------------
elif page == "🔎 Explore Careers":
    st.subheader("🔎 Explore career library")
    f1,f2,f3 = st.columns([1.5,1,1])
    with f1: search = st.text_input("Search career or keyword",placeholder="e.g. doctor, coding, design")
    with f2: category = st.selectbox("Category",["All"]+sorted(set(c["category"] for c in CAREERS)))
    with f3: subject_filter = st.selectbox("Subject",["All"]+SUBJECTS)
    filtered=[]
    for c in CAREERS:
        text_blob=(c["name"]+" "+c["category"]+" "+c["description"]+" "+c["skills"]).lower()
        if search.lower() in text_blob and (category=="All" or c["category"]==category) and (subject_filter=="All" or subject_filter in c["subjects"]):
            filtered.append(c)
    st.caption(f"{len(filtered)} career(s) found")
    if not filtered: st.warning("No careers match those filters. Try a broader search.")
    names=[c["name"] for c in filtered]
    if names:
        chosen=st.selectbox("Select a career to view its full profile",names)
        c=career_by_name(chosen)
        st.session_state.history.append(chosen) if not st.session_state.history or st.session_state.history[-1]!=chosen else None
        st.markdown(f"## {c['name']}")
        st.markdown(f'<span class="tag">{c["category"]}</span>'+''.join(f'<span class="tag">{s}</span>' for s in c["subjects"]),unsafe_allow_html=True)
        st.write(c["description"])
        a,b,d=st.columns(3)
        a.metric("Course duration",c["duration"])
        b.metric("Difficulty",c["difficulty"])
        d.metric("Category",c["category"])
        st.markdown("### Career profile")
        x,y=st.columns(2)
        with x:
            st.write("**Required qualification**",c["qualification"])
            st.write("**Entrance examinations / route**",c["entrance"])
            st.write("**Important skills**",c["skills"])
            st.write("**Career importance**",c["importance"])
        with y:
            st.write("**Advantages**",c["pros"])
            st.write("**Challenges**",c["cons"])
            st.write("**Future opportunities**",c["opportunities"])
            st.write("**Career growth**",c["growth"])
        st.markdown("### 💰 Estimated monthly salary")
        st.caption("Illustrative gross monthly estimates. Actual pay varies by country, city, employer, qualification, experience and currency. Zero means this dataset does not provide a comparable estimate.")
        salary_rows=[]
        for country,currency in COUNTRIES.items():
            vals=c["salary"].get(country,[0,0,0])
            salary_rows.append({"Country":country,"Currency":currency,"Entry level":money(vals[0],currency),"Experienced":money(vals[1],currency),"Senior":money(vals[2],currency)})
        st.dataframe(pd.DataFrame(salary_rows),hide_index=True,use_container_width=True)
        if st.button("⭐ Save this career",type="primary"):
            if chosen not in st.session_state.saved: st.session_state.saved.append(chosen)
            st.success("Career saved to your list.")
        if st.button("📄 Download this career report"):
            pdf=build_pdf_report(st.session_state.student_name,[c])
            if pdf: st.download_button("Download PDF",data=pdf,file_name="career_report.pdf",mime="application/pdf")

# ----------------------------- COMPARISON ---------------------
elif page == "⚖️ Career Comparison":
    st.subheader("⚖️ Compare career pathways")
    choices=st.multiselect("Choose 2–4 careers", [c["name"] for c in CAREERS], default=["Doctor (MBBS)","Software Developer"])
    country=st.selectbox("Salary country",list(COUNTRIES.keys()))
    currency=COUNTRIES[country]
    selected=[career_by_name(n) for n in choices]
    if len(selected)>=2:
        rows=[]
        for c in selected:
            sal=c["salary"].get(country,[0,0,0])
            rows.append({"Career":c["name"],"Category":c["category"],"Monthly entry":sal[0],"Monthly experienced":sal[1],"Monthly senior":sal[2],"Duration":c["duration"],"Difficulty":c["difficulty"],"Qualification":c["qualification"],"Opportunities":c["opportunities"]})
        df=pd.DataFrame(rows)
        st.dataframe(df[["Career","Category","Duration","Difficulty","Qualification","Opportunities"]],hide_index=True,use_container_width=True)
        plot_df=df.melt(id_vars="Career",value_vars=["Monthly entry","Monthly experienced","Monthly senior"],var_name="Experience level",value_name=f"Monthly salary ({currency})")
        plot_df=plot_df[plot_df[f"Monthly salary ({currency})"]>0]
        if not plot_df.empty:
            fig=px.bar(plot_df,x="Career",y=f"Monthly salary ({currency})",color="Experience level",barmode="group",title=f"Illustrative monthly salary comparison — {country}")
            st.plotly_chart(fig,use_container_width=True)
        else: st.info("No salary data available for this country in the selected careers.")
        st.caption("Salary comparisons are approximate estimates and should not be treated as guaranteed outcomes.")
    else:
        st.info("Select at least two careers to compare.")

# ----------------------------- APTITUDE TEST ------------------
elif page == "🧠 Aptitude Test":
    st.subheader("🧠 Career interest and aptitude quiz")
    st.write("Answer 15 questions. This is a self-reflection activity, not a validated psychometric test.")
    questions=[
        ("Which activity sounds most interesting?",["Helping patients","Building software","Managing a business","Creating artwork","Researching nature"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which school task do you enjoy?",["Biology practical","Computer project","Business case study","Drawing/design","Science investigation"],["Medical","Technology","Commerce","Design","Research"]),
        ("What problem would you like to solve?",["Health challenges","Digital problems","Money and planning","Visual communication","Scientific questions"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which work setting appeals to you?",["Hospital or clinic","Technology company","Office or startup","Studio","Laboratory"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which strength fits you best?",["Empathy","Logical thinking","Organisation","Creativity","Curiosity"],["Medical","Technology","Commerce","Design","Research"]),
        ("What would you rather create?",["A health programme","An application","A business plan","A visual identity","A scientific model"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which subject would you explore further?",["Biology","Computer Science","Commerce","Fine Arts","Physics/Chemistry"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which challenge motivates you?",["Improving patient care","Debugging a system","Growing an organisation","Designing a solution","Testing a hypothesis"],["Medical","Technology","Commerce","Design","Research"]),
        ("How do you prefer to work?",["With people directly","With computers","With teams and plans","Visually and creatively","With evidence and experiments"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which result feels rewarding?",["Someone gets better support","A tool works well","A project succeeds","A design communicates clearly","A discovery explains something"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which skill would you most like to develop?",["Patient care","Programming","Finance","Illustration","Data analysis"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which project would you choose?",["Health awareness campaign","Build a website","Plan a small enterprise","Create an animation","Conduct a science study"],["Medical","Technology","Commerce","Design","Research"]),
        ("What do you value most in work?",["Helping others","Innovation","Business impact","Expression","Knowledge"],["Medical","Technology","Commerce","Design","Research"]),
        ("Which role sounds appealing?",["Healthcare professional","Software engineer","Financial analyst","Graphic designer","Research scientist"],["Medical","Technology","Commerce","Design","Research"]),
        ("What would you like your future work to involve?",["Health and wellbeing","Technology and systems","Markets and organisations","Art and media","Science and discovery"],["Medical","Technology","Commerce","Design","Research"])
    ]
    with st.form("aptitude_form"):
        answers={}
        for i,(question,options,cats) in enumerate(questions):
            answers[i]=st.radio(f"{i+1}. {question}",options,key=f"apt_{i}")
        done=st.form_submit_button("Calculate my result",type="primary")
    if done:
        score={k:0 for k in ["Medical","Technology","Commerce","Design","Research"]}
        for i,ans in answers.items():
            idx=questions[i][1].index(ans)
            score[questions[i][2][idx]]+=1
        ranking=sorted(score.items(),key=lambda x:x[1],reverse=True)
        st.session_state.quiz_answers=score
        st.session_state.quiz_done=True
        st.session_state.quiz_result=ranking
    if st.session_state.quiz_done:
        ranking=st.session_state.quiz_result
        st.success(f"Your strongest interest area: {ranking[0][0]}")
        st.write("This is an interest indicator, not a final career decision.")
        chart=pd.DataFrame(ranking,columns=["Area","Score"])
        st.plotly_chart(px.bar(chart,x="Area",y="Score",title="Your interest profile"),use_container_width=True)
        mapping={"Medical":["Doctor (MBBS)","Nurse (BSc Nursing)","Physiotherapist"],"Technology":["Software Developer","Data Scientist","AI / Machine Learning Engineer"],"Commerce":["Chartered Accountant","Business Analyst","Company Secretary"],"Design":["Graphic Designer","Animator","Architect"],"Research":["Biotechnologist","Physicist","Chemist"]}
        st.markdown("### Suggested careers to explore")
        for area,_ in ranking[:2]:
            st.write(f"**{area}:** "+", ".join(mapping[area]))

# ----------------------------- AI ASSISTANT -------------------
elif page == "🤖 AI Assistant":
    st.subheader("🤖 Career assistant")
    st.warning("Rule-based demo assistant — no external AI service or API is connected.")
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    prompt=st.chat_input("Ask about careers, courses, entrance exams or salary...")
    if prompt:
        st.session_state.chat.append({"role":"user","content":prompt})
        answer=assistant_reply(prompt)
        st.session_state.chat.append({"role":"assistant","content":answer})
        st.rerun()
    if st.button("Clear conversation"):
        st.session_state.chat=[]
        st.rerun()

# ----------------------------- SAVED CAREERS -----------------
elif page == "⭐ Saved Careers":
    st.subheader("⭐ Your saved careers")
    if not st.session_state.saved:
        st.info("No saved careers yet. Open Explore Careers and save a career.")
    else:
        for n in st.session_state.saved:
            c=career_by_name(n)
            with st.expander(n):
                st.write(c["description"])
                st.write("**Qualification:**",c["qualification"])
                if st.button("Remove from saved",key="remove_"+n):
                    st.session_state.saved.remove(n)
                    st.rerun()
        saved_objs=[career_by_name(n) for n in st.session_state.saved if career_by_name(n)]
        if saved_objs:
            pdf=build_pdf_report(st.session_state.student_name,saved_objs)
            if pdf: st.download_button("📄 Download saved careers report (PDF)",data=pdf,file_name="saved_careers_report.pdf",mime="application/pdf")

# ----------------------------- ROADMAP ------------------------
elif page == "🗺️ Career Roadmap":
    st.subheader("🗺️ Build a simple career roadmap")
    career_name=st.selectbox("Choose a career", [c["name"] for c in CAREERS])
    c=career_by_name(career_name)
    st.markdown(f"### Roadmap: {career_name}")
    steps=[
        ("1. Understand the pathway",c["qualification"]),
        ("2. Check entrance requirements",c["entrance"]),
        ("3. Choose a recognised institution","Compare official eligibility, accreditation, fees, curriculum and support."),
        ("4. Build relevant skills",c["skills"]),
        ("5. Gain practical exposure","Look for supervised projects, internships, volunteering or observation opportunities where appropriate."),
        ("6. Plan long-term growth",c["growth"])
    ]
    for title,desc in steps:
        st.markdown(f'<div class="career-card"><b>{title}</b><p class="small-muted">{desc}</p></div>',unsafe_allow_html=True)
    st.info("Always verify current eligibility, entrance dates, fees and recognition on official institution/exam websites.")

# ----------------------------- ABOUT --------------------------
elif page == "ℹ️ About Project":
    st.subheader("ℹ️ About this capstone project")
    st.write("Advance Career Guider AI is a student-focused career exploration web application built with Python and Streamlit.")
    st.markdown("### Project objectives")
    st.write("- Help students explore career pathways across academic streams.")
    st.write("- Match subjects and interests with career options using transparent rules.")
    st.write("- Present indicative salary ranges and career information.")
    st.write("- Provide comparison, aptitude reflection, saved careers and a rule-based assistant.")
    st.markdown("### Technology stack")
    st.write("Python • Streamlit • Pandas • Plotly • ReportLab (PDF report generation)")
    st.markdown("### Important limitations")
    st.write("The recommendation engine and chatbot are rule-based demonstrations, not a trained AI model. Salary figures are illustrative sample data. Entrance requirements, eligibility and salary conditions can change. Confirm decisions using official sources and qualified career counsellors.")
    st.markdown("### Viva explanation")
    st.write("The app stores career records as Python dictionaries. A scoring function compares selected subjects and interests with each career's tags. Streamlit session state stores saved careers, chat messages and quiz results during the session. Plotly generates interactive charts.")

# ----------------------------- FOOTER -------------------------
st.divider()
st.caption("© Advance Career Guider AI | Educational capstone demonstration | Verify all admission and salary information independently.")

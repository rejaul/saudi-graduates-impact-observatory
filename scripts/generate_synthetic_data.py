"""Generate the synthetic graduate dataset used by the Saudi Graduates Impact Observatory prototype.

All records are computer-generated for demonstration. No real person is represented.
Usage:  python scripts/generate_synthetic_data.py   (writes data/synthetic_graduates.json)
"""
import json, random, os

random.seed(2026)
UNIS=[("IU","Islamic University of Madinah","الجامعة الإسلامية بالمدينة المنورة","Madinah","المدينة المنورة",30),
("KSU","King Saud University","جامعة الملك سعود","Riyadh","الرياض",14),
("KAU","King Abdulaziz University","جامعة الملك عبدالعزيز","Jeddah","جدة",12),
("UQU","Umm Al-Qura University","جامعة أم القرى","Makkah","مكة المكرمة",12),
("IMSIU","Imam Mohammad Ibn Saud Islamic University","جامعة الإمام محمد بن سعود الإسلامية","Riyadh","الرياض",12),
("KFUPM","King Fahd University of Petroleum & Minerals","جامعة الملك فهد للبترول والمعادن","Dhahran","الظهران",7),
("KKU","King Khalid University","جامعة الملك خالد","Abha","أبها",7),
("QU","Qassim University","جامعة القصيم","Buraidah","بريدة",6)]
REG=[("SEA","Southeast Asia","جنوب شرق آسيا"),("SA","South Asia","جنوب آسيا"),("WCA","West & Central Africa","غرب ووسط أفريقيا"),
("EA","East Africa","شرق أفريقيا"),("MENA","Middle East & North Africa","الشرق الأوسط وشمال أفريقيا"),("CA","Central Asia","آسيا الوسطى"),
("EU","Europe","أوروبا"),("AM","Americas","الأمريكتان")]
C=[("Indonesia","إندونيسيا","SEA",10),("Malaysia","ماليزيا","SEA",4),("Thailand","تايلاند","SEA",3),("Philippines","الفلبين","SEA",3),
("Pakistan","باكستان","SA",7),("India","الهند","SA",5),("Bangladesh","بنغلاديش","SA",4),("Sri Lanka","سريلانكا","SA",2),
("Nigeria","نيجيريا","WCA",8),("Senegal","السنغال","WCA",4),("Mali","مالي","WCA",3),("Niger","النيجر","WCA",3),("Ghana","غانا","WCA",3),("Chad","تشاد","WCA",3),
("Kenya","كينيا","EA",5),("Tanzania","تنزانيا","EA",3),("Somalia","الصومال","EA",3),("Ethiopia","إثيوبيا","EA",3),("Uganda","أوغندا","EA",2),
("Egypt","مصر","MENA",4),("Sudan","السودان","MENA",4),("Yemen","اليمن","MENA",4),("Jordan","الأردن","MENA",2),("Morocco","المغرب","MENA",2),
("Uzbekistan","أوزبكستان","CA",3),("Kazakhstan","كازاخستان","CA",2),("Kyrgyzstan","قيرغيزستان","CA",2),
("Bosnia and Herzegovina","البوسنة والهرسك","EU",2),("Albania","ألبانيا","EU",2),("France","فرنسا","EU",1),
("United States","الولايات المتحدة","AM",1),("Brazil","البرازيل","AM",1)]
F=[("ISL","Islamic Studies & Sharia","الدراسات الإسلامية والشريعة"),("ARB","Arabic Language","اللغة العربية"),("MED","Medicine & Health Sciences","الطب والعلوم الصحية"),
("ENG","Engineering","الهندسة"),("CS","Computer Science","علوم الحاسب"),("BUS","Business & Economics","إدارة الأعمال والاقتصاد"),("EDU","Education","التربية"),("SCI","Natural Sciences","العلوم الطبيعية")]
UNI_F={"IU":{"ISL":6,"ARB":4,"CS":1,"ENG":1,"SCI":1},"IMSIU":{"ISL":5,"ARB":3,"BUS":1,"EDU":2},"UQU":{"ISL":4,"ARB":2,"MED":1,"EDU":2,"SCI":1},
"KSU":{"MED":3,"ENG":2,"SCI":2,"BUS":1,"ARB":2,"CS":1},"KAU":{"MED":2,"ENG":2,"BUS":2,"SCI":2,"CS":1,"ISL":1},"KFUPM":{"ENG":5,"CS":3,"SCI":2,"BUS":1},
"KKU":{"ISL":2,"ARB":2,"MED":1,"EDU":2,"SCI":1},"QU":{"ISL":2,"ARB":2,"SCI":1,"ENG":1,"BUS":1}}
S=[("EDU","Education","التعليم"),("REL","Religious affairs","الشؤون الدينية"),("HLT","Health","الصحة"),("PRV","Private sector","القطاع الخاص"),
("GOV","Government","القطاع الحكومي"),("NGO","Civil society / NGO","المجتمع المدني"),("ACA","Academia & research","الأكاديميا والبحث"),("SELF","Self-employed","عمل حر")]
PD={"ISL":{"DAWAH":.7,"EDU":.55,"COMM":.3,"LEAD":.2,"TIES":.3,"KNOW":.2},"ARB":{"EDU":.8,"KNOW":.3,"DAWAH":.3,"TIES":.3,"COMM":.15},
"MED":{"HEALTH":.9,"KNOW":.3,"COMM":.3,"LEAD":.2,"TIES":.2},"ENG":{"ENT":.45,"LEAD":.3,"KNOW":.3,"COMM":.2,"TIES":.15},
"CS":{"ENT":.5,"EDU":.3,"KNOW":.3,"TIES":.15},"BUS":{"ENT":.7,"COMM":.3,"LEAD":.3,"TIES":.15},"EDU":{"EDU":.9,"LEAD":.3,"COMM":.3,"TIES":.2},
"SCI":{"KNOW":.6,"EDU":.5,"HEALTH":.1,"TIES":.15}}
SECT={"DAWAH":"REL","EDU":"EDU","HEALTH":"HLT","ENT":"PRV","COMM":"NGO","LEAD":"GOV","KNOW":"ACA","TIES":"ACA"}
TOP=["Islamic finance","Arabic linguistics","renewable energy","food security","urban planning","hadith sciences"]
EN={"KNOW":{1:["I have published two papers in a regional journal on {t}.","I translated a classical text on {t} into my mother tongue."],
 2:["I now lead a research laboratory at my university and supervise doctoral researchers.","I organised an international conference on {t} at our university."],
 3:["My research was adopted by the national ministry when drafting the new policy on {t}."]},
"EDU":{1:["I teach Arabic language lessons to children in my neighbourhood.","Every weekend I work as a teacher for young students."],
 2:["I founded a secondary school that now enrols {n} students.","I head the curriculum department at a teacher-training college."],
 3:["I advised the national ministry of education on reforming the Arabic curriculum nationwide."]},
"DAWAH":{1:["I serve as imam at the local mosque and give the Friday khutbah.","I hold weekly Quran circles for youth."],
 2:["I established an Islamic centre that offers courses on moderation and coexistence."],
 3:["I sit on the national council for religious affairs, promoting moderation across the country."]},
"HEALTH":{1:["I work as a physician treating patients in a rural clinic."],
 2:["I founded a maternal health clinic that serves {n} patients a year.","I lead the surgery department at the regional hospital."],
 3:["I helped design the national vaccination campaign as a public health adviser to the ministry."]},
"ENT":{1:["I started a small business selling school supplies."],
 2:["I founded a software company that now employs {n} people.","Our start-up provides halal certification services to food producers."],
 3:["My company won a national contract and now operates in five provinces across the country."]},
"COMM":{1:["I volunteer with a local charity supporting orphans."],
 2:["I co-founded a foundation that has drilled {n} water wells in remote villages.","Our youth organisation runs vocational training for young people."],
 3:["Our relief network now coordinates nationwide food distribution with government agencies."]},
"LEAD":{1:["I was appointed head of the planning unit in my district office."],
 2:["I was appointed dean of a faculty at a public university.","I serve as director on a regional hospital board."],
 3:["I was appointed deputy minister and now shape national policy on {t}.","I was elected to parliament, where I chair the education committee."]},
"TIES":{1:["I keep in touch with my professors in Saudi Arabia and recommend the Saudi scholarship to younger students."],
 2:["I coordinated a memorandum of understanding between my university and a Saudi university.","I lead the alumni association of Saudi universities in my country."],
 3:["I worked with the embassy and the cultural attaché to launch a national exchange programme with the Kingdom."]}}
AR={"DAWAH":"أعمل إماماً وخطيباً في مسجد الحي وألقي خطبة الجمعة.","EDU":"أقوم بتدريس اللغة العربية للطلاب في مدرسة أهلية.",
"COMM":"أسست جمعية خيرية لرعاية الأيتام في قريتي.","KNOW":"نشرت بحثاً في مجلة علمية محكمة وترجمت كتاباً إلى لغتي.",
"TIES":"أنسق مع جامعتي في المملكة لعقد مذكرة تفاهم مع جامعتنا.","HEALTH":"أعمل طبيباً في مستشفى حكومي وأعالج المرضى مجاناً.",
"ENT":"أسست شركة صغيرة توفر وظائف للشباب.","LEAD":"عُينت عميداً لكلية الشريعة في جامعة حكومية."}
AR3={"EDU":"شاركت مع وزارة التربية في تطوير منهج اللغة العربية على المستوى الوطني."}
IMPL=["I run evening classes for adults who never learned to read.","I help my neighbours fill in official forms and find work.","Most of my time goes to looking after my family and my farm."]
IMPL_AR=["أساعد جيراني في شؤونهم اليومية."]

def wpick(items,wfun):
    ws=[wfun(x) for x in items]; return random.choices(items,weights=ws)[0]

def main():
    grads=[]
    for i in range(600):
        u=wpick(UNIS,lambda x:x[5]); c=wpick(C,lambda x:x[3])
        fk=random.choices(list(UNI_F[u[0]]),weights=list(UNI_F[u[0]].values()))[0]
        gy=random.randint(2005,2025); yrs=2026-gy
        deg=random.choices(["BA","MA","PhD"],weights=[6,3,1.5])[0]
        waves=[{"w":w,"r":int(random.random()<{1:.72,3:.58,5:.47,10:.36}[w])} for w in (1,3,5,10) if gy+w<=2026]
        responded=any(x["r"] for x in waves)
        lang="ar" if random.random()<(.25 if u[0] in("IU","IMSIU","UQU") else .05) else "en"
        doms=[]; story=""
        if responded:
            doms=[d for d,p in PD[fk].items() if random.random()<p]
            pm=min(.35,.05+.015*yrs)
            lvl=random.choices([1,2,3],weights=[1-.35-pm,.35,pm])[0]
            parts=[]
            if lang=="en":
                parts.append(f"After my studies in {u[3]}, I returned home in {gy}.")
                for d in doms:
                    L=lvl if lvl in EN[d] else max(k for k in EN[d] if k<=lvl)
                    parts.append(random.choice(EN[d][L]).format(t=random.choice(TOP),n=random.choice([40,120,350,800])))
                if not doms or random.random()<.15: parts.append(random.choice(IMPL))
            else:
                parts.append(f"بعد تخرجي من {u[4]} عدت إلى بلدي عام {gy}.")
                for d in doms: parts.append(AR3[d] if (d in AR3 and lvl==3) else AR[d])
                if not doms or random.random()<.15: parts.append(random.choice(IMPL_AR))
            story=" ".join(parts)
        ties="TIES" in doms
        grads.append({"id":f"G-{i+1:04d}","uni":u[0],"country":c[0],"field":fk,"degree":deg,"gy":gy,
          "gender":random.choice(["F","M"]) if fk not in("ISL",) else random.choices(["F","M"],[1,3])[0],
          "consent":int(random.random()<.91),"waves":waves,"story":story,"lang":lang,
          "sector":SECT[doms[0]] if doms else random.choice([s[0] for s in S]),
          "partner":int(random.random()<(.08+(.35 if ties else 0))),"mentor":int(random.random()<.15),
          "chapter":int(random.random()<(.25+(.3 if ties else 0))),"orcid":int(fk in("MED","SCI","ENG","CS") and random.random()<.45)})
    data={"unis":[{"k":u[0],"en":u[1],"ar":u[2],"city":u[3]} for u in UNIS],"regions":[{"k":r[0],"en":r[1],"ar":r[2]} for r in REG],
    "countries":[{"k":c[0],"en":c[0],"ar":c[1],"region":c[2]} for c in C],"fields":[{"k":f[0],"en":f[1],"ar":f[2]} for f in F],
    "sectors":[{"k":s[0],"en":s[1],"ar":s[2]} for s in S],"grads":grads}
    root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out=os.path.join(root,"data","synthetic_graduates.json")
    with open(out,"w",encoding="utf-8") as f: json.dump(data,f,ensure_ascii=False)
    print(f"Wrote {len(grads)} synthetic records to {out}")

if __name__=="__main__":
    main()

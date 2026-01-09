# import json
# from sklearn.metrics.pairwise import cosine_similarity
# from sklearn.feature_extraction.text import TfidfVectorizer
# import re
# import nltk
# from nltk.tokenize import RegexpTokenizer
# from nltk.corpus import stopwords

# def preprocess(sentence):
#     sentence=str(sentence)
#     sentence = sentence.lower()
#     sentence=sentence.replace('{html}',"") 
#     cleanr = re.compile('<.*?>')
#     cleantext = re.sub(cleanr, '', sentence)
#     rem_url=re.sub(r'http\S+', '',cleantext)
#     #rem_num = re.sub('[0-9]+', '', rem_url)
#     tokenizer = RegexpTokenizer(r'\w+')
#     tokens = tokenizer.tokenize(rem_url)  
#     filtered_words = [w for w in tokens if len(w) > 2 if not w in stopwords.words('english')]
#     return " ".join(filtered_words)

# def Inv_reg(dict):
#     inv_no_l={}
#     for x, y in dict.items():
#         text = y.replace('\n'," ")
#         text=preprocess(text)
#         lst = re_run(text)
#         if len(list(set(lst))) > 1:
#             inv_no_l[x]= "More than one"
#         if len(list(set(lst))) == 1:
#             l=list(set(lst))
#             inv_no_l[x]= ",".join(str(x) for x in l)
#         if len(list(set(lst))) == 0:
#             inv_no_l[x]= "Not Found"
#     return inv_no_l 

# def foo(dictArg):
#     jsonTodict = json.loads(dictArg)
#     return jsonTodict

# def re_run(text):
#     r1 = re.findall('\s(4[57][0-9]{8})\s',text)
#     return r1


# def comparison_elements(i):
#     i = int(i)
#     prev=0
#     aftr=0
#     for j in range(i-1, 0, -1):
#         if inv_no.get(j) not in ["More than one", "Not Found"]:
#             prev=j
#             break  
#     for j in range(i, len(inv_no)+1):
#         if inv_no.get(j) not in ["More than one", "Not Found"]:
#             aftr=j
#             break
#     if i == len(inv_no):
#         aftr = 0
#     return prev,aftr

# def comp_pos1(i1,i2):
#     lines1 = ocr_text[i1]
#     tokenized1 = nltk.word_tokenize(lines1)
#     nounsa = [word for (word, pos) in nltk.pos_tag(tokenized1) if is_noun(pos)] 
#     nounsa = [e for e in nounsa if e not in ('mettler', 'toledo', 'garvens','gmbh')]
#     lines2 = ocr_text[i2]
#     tokenized2 = nltk.word_tokenize(lines2)
#     nounsb = [word for (word, pos) in nltk.pos_tag(tokenized2) if is_noun(pos)] 
#     nounsb = [e for e in nounsb if e not in ('mettler', 'toledo', 'garvens','gmbh')]
#     train_set = [" ".join(str(x) for x in (nounsa[:5]))," ".join(str(x) for x in (nounsb[:5]))]
#     tfidf_vectorizer = TfidfVectorizer()
#     tfidf_matrix_train = tfidf_vectorizer.fit_transform(train_set)  #finds the tfidf score with normalization
#     cos=cosine_similarity(tfidf_matrix_train[0:1], tfidf_matrix_train)[0][1]
#     return round(cos,2)

# def comp_pos2(i1,i2):
#     lines1 = ocr_text[i1]
#     tokenized1 = nltk.word_tokenize(lines1)
#     nounsa = [word for (word, pos) in nltk.pos_tag(tokenized1) if is_noun(pos)] 
#     nounsa = [e for e in nounsa if e not in ('mettler', 'toledo', 'garvens','gmbh')]
#     lines2 = ocr_text[i2]
#     tokenized2 = nltk.word_tokenize(lines2)
#     nounsb = [word for (word, pos) in nltk.pos_tag(tokenized2) if is_noun(pos)] 
#     nounsb = [e for e in nounsb if e not in ('mettler', 'toledo', 'garvens','gmbh')]
#     train_set = [" ".join(str(x) for x in (nounsa[:5]+nounsa[-5:]))," ".join(str(x) for x in (nounsb[:5]+nounsb[-5:]))]
#     tfidf_vectorizer = TfidfVectorizer()
#     tfidf_matrix_train = tfidf_vectorizer.fit_transform(train_set)  #finds the tfidf score with normalization
#     cos=cosine_similarity(tfidf_matrix_train[0:1], tfidf_matrix_train)[0][1]
#     return round(cos,2)


# def vec_cos(d1,d2):
#     doc1,doc2 = d1,d2
#     doc1_list = doc1.split(" ")[:15]+doc1.split(" ")[-20:]
#     doc2_list = doc2.split(" ")[:15]+doc2.split(" ")[-20:]
#     train_set = [" ".join(str(x) for x in doc1_list)," ".join(str(x) for x in doc2_list)]
#     tfidf_vectorizer = TfidfVectorizer()
#     tfidf_matrix_train = tfidf_vectorizer.fit_transform(train_set)
#     return cosine_similarity(tfidf_matrix_train[0:1], tfidf_matrix_train)


# def main_fun(ocr_text_in):
#     companies = ['habasit', 'plasmacut', 'siemens', 'sew moteur']
#     global is_noun
#     is_noun = lambda pos: pos[:2] == 'NN'
#     global ocr_text 
#     ocr_text = foo(ocr_text_in)
#     #ocr_text = ocr_text_in
#     global inv_no
#     inv_no = Inv_reg(ocr_text)
#     call1 = {}
#     for key, value in sorted(inv_no.items()):
#         call1.setdefault(value, []).append(key)
#     try:
#         for i in call1.get('Not Found'):
#             prev,after = comparison_elements(i)
#             if prev!=0 and after != 0:
#                 if "igus" in ocr_text[i]:
#                     continue
#             result_prev = round(vec_cos(ocr_text[prev],ocr_text[i])[0][1],2)
#             result_after = round(vec_cos(ocr_text[after],ocr_text[i])[0][1],2)
#             if result_prev> result_after and result_prev>0.50:
#                 inv_no.update({i:inv_no[prev]})               
#     except:
#         pass
#     call2 = {}
#     for key, value in sorted(inv_no.items()):
#         call2.setdefault(value, []).append(key)
#     try:
#         for i in call2.get('Not Found'):
#             prev,after = comparison_elements(i)
#             if prev!=0 and after != 0:
#                 a= comp_pos1(prev,i)
#                 b= comp_pos1(after,i)
#                 #Logic 1
#                 if a == 0 and b ==0:
#                     a= comp_pos2(prev,i)
#                     b= comp_pos2(after,i)
#                 #if a == 0 and b == 0:
#                     #inv_no.update({i:'Unique'})
#                     #print("Updated - Logic 1")
#                     #continue
#                 #Logic 2
#                 if a>b and a>=0.5 and b>=0.5:
#                     inv_no.update({i:inv_no[prev]})
#                     continue
#                 #Logic 3
#                 if a>=0.35 and b<=0.05:
#                     inv_no.update({i:inv_no[prev]})
#                     continue
#                 #Logic 4
#                 if a == 0 and b >0.8:
#                     inv_no.update({i:inv_no[after]})
#                     continue
#                 #Logic 5
#                 if a==b and a!=0 and b!=0:
#                     inv_no.update({i:inv_no[prev]})
#                     continue
#                 #Logic 6
#                 if b == 0 and a >= 0.2:
#                     a= comp_pos2(prev,i)
#                     b= comp_pos2(after,i)
#                     if b ==0 and a>0.3:
#                         inv_no.update({i:inv_no[prev]})
#                         continue
#                 #Logic 7
#                 for company in companies:
#                     if company in ocr_text[i] and company in ocr_text[prev]:
#                         inv_no.update({i:inv_no[prev]})
#                         continue
#     except:
#         pass
#     call2 = {}
#     for key, value in sorted(inv_no.items()):
#         call2.setdefault(value, []).append(key)
#     #final_out = json.dumps(call2)
#     # for key, value in call2.items():
#     #     call2[key]= str(value)[1:-1]
    
#     saved={}
#     unsaved={}
#     try:
#         for key, value in sorted(call2.items()):
#             if key not in ["More than one", "Not Found"]:
#                 check_values=[]
#                 for i in value:
#                     if int(i) == len(inv_no):
#                         print(inv_no.get(int(i)-1))
#                         check_values.append(inv_no.get(int(i)-1))
#                     else:
#                         print(inv_no.get(int(i)-1))
#                         check_values.append(inv_no.get(int(i)-1))
#                         check_values.append(inv_no.get(int(i)+1))
#                 check= "no"
#                 for v in check_values:
#                     if v=="More than one" or v == "Not Found":
#                         check = "yes"
#                 #check=any(str(item) in check_values for item in ["More than one", "Not Found"])
#                 #if not check:
#                 if check == "no":
#                     saved[key]=check_values
#                 else:
#                     unsaved[key]=check_values
#             else:
#                 unsaved[key]=check_values
#     except:
#         pass
#     final_out = json.dumps(unsaved)
#     return final_out
#     #return final_out     
#     #return call2

# # oc={1: 'plasmacut metallverarbeitung gmbh plasmacut raiffeisenstrare 31177 harsum tel 05127 214778 fax 05127 214794 pla iffeisenstr 31177 mettler toledo garvens gmbh lieferschein anlieferung werk ere kampstrasse hneteohit 32286 31180 giesen datum 2021 kunden 1802 hre bestellung 4504133588 ansprechpartner unser sachbearbeiter frau kinga stetter uliczka ustid de288372773 projekt pos artikel bezeichnung liefertermin menge 1800 2070 endblech 2021 stick 24261302 endblech 80x60x2 000027965 mat 4301 geschl 2mm reklamationen sind innerhalb von arbeitstagen schriftlich geltend machen unterschrift wareneingang lieferbedingung werk ausschl vverpackung stick getauscht nein to0gs4 gee seite von konto 34586215 blz 25950130 sparkasse hildesheim plasmacut metaliverarbeitung gmbh maik bannasch jens vogel bic nolade hik amtsgericht hildesheim iban 2595 0130 0034 5862 hrb 203397',
# #   2: 'iisteeeeheln gladbacher str 456 international 41460 neuss aernea abholzeiten wsieooos nord bitte avisieren sie ihre abholung unter transport imetals nord ihre referenz 4504124320 mettler toledo garvens gmbh datum ansprechpartner hasede einkaufsabteilung kampstrafe unsere liefernummer 1051942401 31180 giesen unsere auftrags datum tel 05121 933 1031579548 2021 ihre kunden 1018404 ihr ansprechpartner niederlassung roggenbuck bielefeld tel 521 20883 fax 521 20883 nroggenbuck imetals nord www imetals nord standard lkw auftraggeber mettler toledo garvens gmbh verang cpt giesen bielefeld gedruckt 2021 konpstrane serene freigegeben durch harfroo3 31180 giesen bis 2021 sonstige warenannahmezeiten uhr tel vorschriften warenannahme 05121 933437 wee wir weisen dieser stelle darauf hin dass ende der laufzeit des kontraktes eine verbindliche abnahmeverpflichtung seitens ihres hauses besteht alte kunnr 37980 geeichte und einsehbare messwerte aus frei programmierbarer zusatzeinrichtung pos material bezeichnung bestellt geliefert gewicht abmessung 2075231 4301 k240 120m 120m 516 000 472 geschwei konstruktionsrohre 10296 iso 1127 ungegliht geschliffen korn 240 charge intern uz239495 0115611001 18m 1005605010 bund folie 517 480 charge intern 23914 0117474901 102m 1005605010 bund folie 517 480 wee als abruf gber jahr losgr6ben von min 120 zzgl verpackung und maut abruf eee seite 700 gelten unsere allgemeinen liefer und zahlungsbedingungen die unter abrufbar sind international metal service nord gmbh geschaftsfuhrer ust de308325552 sitz der geselischaft dusseldorf andreas willer www imetals nord registergericht diisseldorf hrb 78448 hans josef hoss hamborner str 40472 disseldort thierry philippe',
# #   3: 'lieferschein datum 2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover mass dees 2437165953 mettler toledo garvens gmbh auitrage nis 1423756299 kampstr ihre bestellung 4504131483 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rollkarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftstiicken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf thre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge packstiick menge 0010 flachstahi gezogen 165 1059413677 10278 h11 10088 4301 aisi 304 von ihre artikelnr 24113286 bestellnummer 4504131 483 lieferantencharge 051039 0020 flachstahi gezogen 103 1059413677 10278 h11 10088 4301 aisi 304 acces 24117288 bestellnummer 4504131483 lieferantencharge 273989 0030 flachstahl gezogen 362 1059413677 10278 h11 10088 4301 aisi 304 von ihre artikelnr 241 15584 bestellnummer 4504131483 lieferantencharge ctc1002668 0040 flachstahi gezogen 395 1059420977 10278 h11 10088 4301 aisi 304 von thyssenkrupp schulte gmbh beschaftstihrung detlet schotten vorsitzender tobi schlorumpfsweg 30453 hannover peter zarth nzenderl tobias hegmanns bankverbindung commerzbank giz der geselischatt essen registergericht essen hrb 26718 ban 38300400000204053300 bic cobadeffxxx ust deb11154786 steuernummer 112 e7oe 0833',
# #   4: 'lieferschein datum 2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover 437155953 mettler toledo garvens gmbh tries pstr 110 ihre bestellung 4504131483 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rollkarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftstiicken angeben seite von seite gewicht pos bezeichnung menge 1__packstiick menge ihre artikelnr 24110084 bestellnummer 4504131483 lieferantencharge 281750 0050 flachstahl gezogen 553 1059413677 10278 h11 10088 121 4301 aisi 304 von ihre artikelnr 24117709 bestellnummer 4504131483 lieferantencharge 929176 0060 flachstahi gezogen 329 1059413677 10278 h11 10088 4301 aisi 304 von ihre artikelnr 24111667 bestellnummer 4504131483 lieferantencharge 004047 gesamt 260 lieferbedingungen cpt frachtfrei anlieferadresse die leistungserklaérungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten kénnen sie uber unsere homepage unter nttps www thyssenkrupp schulte leistungserklaerungen htm herunterladen thyssenkrupp schulte gmbh geschaftsfihn ung detlef schotten vorsitzender schlorumafsweg 30463 hannover peter zarth poieae ete tebtiai ogmnangs ankverbindung commerzbank sez ger geselischatt essen registergericht essen hrb 26718 ban 38300400000204053300 bic cobadeffxxx ust deb11154786 steuerrummon 5795 0833',
# #   5: 'lieferschein datum 2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover beleg 2437160038 mettler toledo garvens gmbh auriaaenie 1423759672 eomirstn ihre bestellung 4504133753 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rolikarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftsticken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf thre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge __packstiick menge 0010 rundstah geschliffen besser zerspanbar 037 1059415218 10278 10088 4301 aisi 304 von ihre artikelnr 24110198 bestellnummer 4504133753 lieferantencharge odcz 0020 rundstahl geschliffen besser zerspanbar 127 1059415207 10278 10088 4301 aisi 304 von ihre artikelnr 24110197 bestellnummer 4504133753 lieferantencharge odcz gesamt 108 lieferbedingungen cpt frachtfrei anlieferadresse die leistungserklarungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten kénnen sie uber unsere homepage unter nttps www thyssenkrupp schulte leistungserklaerungen het herunterladen thyssenkrupp schulte gmbh geschéftstahrung detlef schotten vorsitzender schlorumpfsweg 30453 hannover peter zarth esate teetae haggmanng bankverbindung commerzb sitz der gesellschaft essen registergericht hri iban 38300400000204053300 bic cobadeffxxx ust de811154786 stousrnuntors s798 onn',
# #   6: 'lieferschein thyssenkrupp schulte gmbh schlorumptsweg_ 30453 hannover datum mbh schlorumpfsweg nnover mettler toledo garvens gmbh geers 1423759672 kampstr ihre bestellung 4504133753 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rollkarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftsticken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf ihre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge 1__packstiick menge 0010 vierkantstahl gezogen 024 1059420979 10278 h11 10088 4301 aisi 304 von ihre artikelnr 24113416 bestellnummer 4504133753 lieferantencharge 506691 gesamt lieferbedingungen cpt frachttrei anlieferadresse die leistungserklarungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten k6énnen sie uber unsere homepage unter html herunterladen thyssenkrupp schulte gmbh geschaftsfiihr detlef sch schierumpaweg s0m6s hence peaitete rung lef schotten vorsitzender tobias hegmanns ankverbindung commerzbank sitz der geselischaft essen register hrb 2671 iban 38360400000208082500 bic cobadeffxxxx ust de811154786 stouernunwners 798 0e33',
# #   7: 'datum 2021 seite von mettler toledo garvens gmbh kampstr 31180 giesen deutschland fertigung werk2 ungebucht lieferschein 90834656 mettler toledo mettler toledo measurement instrument shanghai ltd shotasners rag sper l7g ita bee r204 201308 unit 204 building yang hao road china pilot free trade zon 201308 shanghai phone 64850435 fax 61209799 www com ihr auftrag kundenaufrag 4504001963 kunden cde21 auffragsdatum ihre referenz ihr warenempfanger ihr kontakt tel transport incoterms fca shipper address unloaded lieferat see geliefert durch dsv air sea ltd 90834656 pos artikel liefermenge offene menge einheit stk 0010 24345299 flange d60 othd m20 paket 12730155 part order 0020 24345300 flansch d60 ithd m20 paket 12730155 part order 120 300 stk soo 6s7 bank name hsbc bank china company limited shanghai branch account number 688 000660 001 cny 068 000553 055 usd 068 000553 056 eur 068 000553 057 chf',
# #   8: 'hommel hercules werkzeughandel lieferschein lieferungsnummer 8102241890 lieferschein datum 2021 warenempfanger 449091502 druckdatum 2021 rsandart gls undennr 449091502 seite hhw zentrale viernheim 68519 viernheim mettler toledo garvens gmbh kampstr 31180 giesen hasede ihr partner aubendienst christoph winter m0151 1955 0077 christoph winter hommel hercules com ihr partner chemnitz robert leistner 03722 5993 2515 03722 5993 2548 robert leistner hommel hercules com artikelbezeichnung artikel menge interne daten charge mhd gewicht sehr geehrte damen und herren herzlichen dank fir ihren auftrag folgende artikel sind dieser lieferung enthalten 209320010 shop benutzer rené liibeck 84057 auftrag 201828317 2021 ihre bestellung 209320010 2021 nachfiillpack 200 paar lose bilsomat 400 303l 1093009354 990 uus 1205011101 stat warennr 39269060 002 folgende positionen sind zur zeit leider nicht lieferbar die nachlieferung erfolgt schnellstens segmentkreissageblatt 425x4x50 144 zahn 1002170003 990 restliche artikel werden aus versandtechnischen griinden separat geliefert haben sie fragen ihrer lieferung wir helfen ihnen gerne weiter bitte halten sie hierzu die lieferscheinkopf genannten daten bereit herzlichen dank die lieferung erfolgt unseren bekannten verkaufs und lieferbedingungen bitte beachten sie hierzu unsere allgemeinen geschaftsbedingungen unter achtung unsere artikelnummer hat sich geandert wir haben eine vorangestellt hommel hercules werkzeughandel gmbh 68519 viernheim 6204 739 info hommel hercules com www hommel hercules com hausanschrift heidelberger str 68519 viernheim sitz viernheim registergericht darmstadt hra 61622 komplementar hommel hercules messtechnik verwaltungs gmbh sitz kiinzelsau amtsgericht stuttgart hrb 590342 gesch ftsfihrer dirk adamczyk zld0'
# #   }
# # print(main_fun(oc))

import pandas as pd
import json
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
import re
import nltk
nltk.download('stopwords')
from nltk.tokenize import RegexpTokenizer
from nltk.corpus import stopwords
import sys
if sys.version_info[0] < 3: 
    from StringIO import StringIO
else:
    from io import StringIO


def preprocess(sentence):
    sentence=str(sentence)
    sentence = sentence.lower()
    sentence=sentence.replace('{html}',"") 
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', sentence)
    rem_url=re.sub(r'http\S+', '',cleantext)
    #rem_num = re.sub('[0-9]+', '', rem_url)
    tokenizer = RegexpTokenizer(r'\w+')
    tokens = tokenizer.tokenize(rem_url)  
    filtered_words = [w for w in tokens if len(w) > 2 if not w in stopwords.words('english')]
    return " ".join(filtered_words)

def Inv_reg(dict):
    inv_no_l={}
    for x, y in dict.items():
        print(x)
        text = str(y).replace('\n'," ")
        text=preprocess(text)
        lst = re_run(text)
        if len(list(set(lst))) > 1:
            l=list(set(lst))
            inv_no_l[x]= ",".join(str(x) for x in l)
            # inv_no_l[x]= "More than one"
        if len(list(set(lst))) == 1:
            l=list(set(lst))
            inv_no_l[x]= ",".join(str(x) for x in l)
        if len(list(set(lst))) == 0:
            inv_no_l[x]= "Not Found"
    return inv_no_l 

def foo(dictArg):
    jsonTodict = json.loads(dictArg)
    return jsonTodict

def re_run(text):
    r1 = re.findall('\s(4[57][0-9]{8})\s',text)
    return r1


def comparison_elements(i):
    i = int(i)
    prev=0
    aftr=0
    for j in range(i-1, 0, -1):
        if inv_no.get(j) not in ["More than one", "Not Found"]:
            prev=j
            break  
    for j in range(i, len(inv_no)+1):
        if inv_no.get(j) not in ["More than one", "Not Found"]:
            aftr=j
            break
    if i == len(inv_no):
        aftr = 0
    return prev,aftr

def comp_pos1(i1,i2):
    lines1 = ocr_text[i1]
    tokenized1 = nltk.word_tokenize(lines1)
    nounsa = [word for (word, pos) in nltk.pos_tag(tokenized1) if is_noun(pos)] 
    nounsa = [e for e in nounsa if e not in ('mettler', 'toledo', 'garvens','gmbh')]
    lines2 = ocr_text[i2]
    tokenized2 = nltk.word_tokenize(lines2)
    nounsb = [word for (word, pos) in nltk.pos_tag(tokenized2) if is_noun(pos)] 
    nounsb = [e for e in nounsb if e not in ('mettler', 'toledo', 'garvens','gmbh')]
    train_set = [" ".join(str(x) for x in (nounsa[:5]))," ".join(str(x) for x in (nounsb[:5]))]
    tfidf_vectorizer = TfidfVectorizer()
    tfidf_matrix_train = tfidf_vectorizer.fit_transform(train_set)  #finds the tfidf score with normalization
    cos=cosine_similarity(tfidf_matrix_train[0:1], tfidf_matrix_train)[0][1]
    return round(cos,2)

def comp_pos2(i1,i2):
    lines1 = ocr_text[i1]
    tokenized1 = nltk.word_tokenize(lines1)
    nounsa = [word for (word, pos) in nltk.pos_tag(tokenized1) if is_noun(pos)] 
    nounsa = [e for e in nounsa if e not in ('mettler', 'toledo', 'garvens','gmbh')]
    lines2 = ocr_text[i2]
    tokenized2 = nltk.word_tokenize(lines2)
    nounsb = [word for (word, pos) in nltk.pos_tag(tokenized2) if is_noun(pos)] 
    nounsb = [e for e in nounsb if e not in ('mettler', 'toledo', 'garvens','gmbh')]
    train_set = [" ".join(str(x) for x in (nounsa[:5]+nounsa[-5:]))," ".join(str(x) for x in (nounsb[:5]+nounsb[-5:]))]
    tfidf_vectorizer = TfidfVectorizer()
    tfidf_matrix_train = tfidf_vectorizer.fit_transform(train_set)  #finds the tfidf score with normalization
    cos=cosine_similarity(tfidf_matrix_train[0:1], tfidf_matrix_train)[0][1]
    return round(cos,2)


def vec_cos(d1,d2):
    doc1,doc2 = d1,d2
    doc1_list = doc1.split(" ")[:15]+doc1.split(" ")[-20:]
    doc2_list = doc2.split(" ")[:15]+doc2.split(" ")[-20:]
    train_set = [" ".join(str(x) for x in doc1_list)," ".join(str(x) for x in doc2_list)]
    tfidf_vectorizer = TfidfVectorizer()
    tfidf_matrix_train = tfidf_vectorizer.fit_transform(train_set)
    return cosine_similarity(tfidf_matrix_train[0:1], tfidf_matrix_train)


def main_fun(ocr_text_in):
    df = pd.read_csv(StringIO(ocr_text_in), sep= ",",encoding='latin-1')
    df["Page_Number"]= df["Page_Number"].astype(int)
    print(df)
    global ocr_text
    #ocr_text= dict(df.iloc[:, -1])
    ocr_text=dict(zip(df.Page_Number, df.Text))
    print(ocr_text)
    companies = ['habasit', 'plasmacut', 'siemens', 'sew moteur']
    global is_noun
    is_noun = lambda pos: pos[:2] == 'NN' 
    #ocr_text = foo(ocr_text_in)
    # ocr_text = ocr_text_in
    print(ocr_text)
    global inv_no
    inv_no = Inv_reg(ocr_text)
    print(inv_no)
    call1 = {}
    for key, value in sorted(inv_no.items()):
        call1.setdefault(value, []).append(key)
    try:
        for i in call1.get('Not Found'):
            prev,after = comparison_elements(i)
            if prev!=0 and after != 0:
                if "igus" in ocr_text[i]:
                    continue
            result_prev = round(vec_cos(ocr_text[prev],ocr_text[int(i)])[0][1],2)
            result_after = round(vec_cos(ocr_text[after],ocr_text[int(i)])[0][1],2)
            if result_prev> result_after and result_prev>0.50:
                inv_no.update({i:inv_no[int(prev)]})               
    except:
        pass
    call2 = {}
    for key, value in sorted(inv_no.items()):
        call2.setdefault(value, []).append(key)
    try:
        for i in call2.get('Not Found'):
            prev,after = comparison_elements(i)
            if prev!=0 and after != 0:
                a= comp_pos1(prev,i)
                b= comp_pos1(after,i)
                #Logic 1
                if a == 0 and b ==0:
                    a= comp_pos2(prev,i)
                    b= comp_pos2(after,i)
                #if a == 0 and b == 0:
                    #inv_no.update({i:'Unique'})
                    #print("Updated - Logic 1")
                    #continue
                #Logic 2
                if a>b and a>=0.6 and b>=0.5:
                    inv_no.update({i:inv_no[prev]})
                    continue
                #Logic 3
                if a>=0.4 and b<=0.05:
                    inv_no.update({i:inv_no[prev]})
                    continue
                #Logic 4
                if a == 0 and b >0.8:
                    inv_no.update({i:inv_no[after]})
                    continue
                # #Logic 5
                # if a==b and a!=0 and b!=0:
                #     inv_no.update({i:inv_no[prev]})
                #     continue
                #Logic 6
                if b == 0 and a >= 0.2:
                    a= comp_pos2(prev,i)
                    b= comp_pos2(after,i)
                    if b ==0 and a>0.3:
                        inv_no.update({i:inv_no[prev]})
                        continue
                #Logic 7
                for company in companies:
                    if company in ocr_text[i] and company in ocr_text[prev]:
                        inv_no.update({i:inv_no[prev]})
                        continue
    except:
        pass
    call2 = {}
    for key, value in sorted(inv_no.items()):
        call2.setdefault(value, []).append(key)
    #final_out = json.dumps(call2)
    # for key, value in call2.items():
    #     call2[key]= str(value)[1:-1]
    
    saved={}
    unsaved={}
    try:
        for key, value in sorted(call2.items()):
            err=["More than one", "Not Found"]
            if key not in ["More than one", "Not Found"]:
                check_values=[]
                for i in value:
                    if int(i) == len(inv_no):
                        check_values.append(inv_no.get(int(i)-1))
                    else:
                        check_values.append(inv_no.get(int(i)-1))
                        check_values.append(inv_no.get(int(i)+1))
                check=any(item in check_values for item in err)
                if not check:
                    saved[key]=value
                else:
                    unsaved[key]=value
            else:
                unsaved[key]=value
    except:
        pass

    # Split when key_value contains multiple PO numbers
    for unsaved_key, unsaved_value in sorted(unsaved.items()):
        if len(unsaved_key.split(","))>1:
            sub_unsaved_keys = unsaved_key.split(",")
            for sub_key in sub_unsaved_keys:
                for v in unsaved_value:
                    unsaved.setdefault(sub_key,[]).append(v)
    # Remove key_value with multiple PO numbers
    for key in list(unsaved.keys()):
        if len(key.split(","))>1:
            del unsaved[key]
            continue
    final_out = json.dumps(unsaved)
    return final_out


# oc={1: 'plasmacut metallverarbeitung gmbh plasmacut raiffeisenstrare 31177 harsum tel 05127 214778 fax 05127 214794 pla iffeisenstr 31177 mettler toledo garvens gmbh lieferschein anlieferung werk ere kampstrasse hneteohit 32286 31180 giesen datum 2021 kunden 1802 hre bestellung 4504133588 ansprechpartner unser sachbearbeiter frau kinga stetter uliczka ustid de288372773 projekt pos artikel bezeichnung liefertermin menge 1800 2070 endblech 2021 stick 24261302 endblech 80x60x2 000027965 mat 4301 geschl 2mm reklamationen sind innerhalb von arbeitstagen schriftlich geltend machen unterschrift wareneingang lieferbedingung werk ausschl vverpackung stick getauscht nein to0gs4 gee seite von konto 34586215 blz 25950130 sparkasse hildesheim plasmacut metaliverarbeitung gmbh maik bannasch jens vogel bic nolade hik amtsgericht hildesheim iban 2595 0130 0034 5862 hrb 203397',
#   2: 'lieferschein 4504133754 datum 4504133755 2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover beleg 2437160038 mettler toledo garvens gmbh auriaaenie 1423759672 eomirstn ihre bestellung 4504133753 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rolikarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftsticken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf thre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge __packstiick menge 0010 rundstah geschliffen besser zerspanbar 037 1059415218 10278 10088 4301 aisi 304 von ihre artikelnr 24110198 bestellnummer 4504133753 lieferantencharge odcz 0020 rundstahl geschliffen besser zerspanbar 127 1059415207 10278 10088 4301 aisi 304 von ihre artikelnr 24110197 bestellnummer 4504133753 lieferantencharge odcz gesamt 108 lieferbedingungen cpt frachtfrei anlieferadresse die leistungserklarungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten kénnen sie uber unsere homepage unter nttps www thyssenkrupp schulte leistungserklaerungen het herunterladen thyssenkrupp schulte gmbh geschéftstahrung detlef schotten vorsitzender schlorumpfsweg 30453 hannover peter zarth esate teetae haggmanng bankverbindung commerzb sitz der gesellschaft essen registergericht hri iban 38300400000204053300 bic cobadeffxxx ust de811154786 stousrnuntors s798 onn',
#   3: 'lieferschein 4504133701 datum 4504133702 4504133703 4504133704 4504133705 4504133706 4504133707 4504133708 4504133709  2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover mass dees 2437165953 mettler toledo garvens gmbh auitrage nis 1423756299 kampstr ihre bestellung 4504131483 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rollkarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftstiicken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf thre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge packstiick menge 0010 flachstahi gezogen 165 1059413677 10278 h11 10088 4301 aisi 304 von ihre artikelnr 24113286 bestellnummer 4504131 483 lieferantencharge 051039 0020 flachstahi gezogen 103 1059413677 10278 h11 10088 4301 aisi 304 acces 24117288 bestellnummer 4504131483 lieferantencharge 273989 0030 flachstahl gezogen 362 1059413677 10278 h11 10088 4301 aisi 304 von ihre artikelnr 241 15584 bestellnummer 4504131483 lieferantencharge ctc1002668 0040 flachstahi gezogen 395 1059420977 10278 h11 10088 4301 aisi 304 von thyssenkrupp schulte gmbh beschaftstihrung detlet schotten vorsitzender tobi schlorumpfsweg 30453 hannover peter zarth nzenderl tobias hegmanns bankverbindung commerzbank giz der geselischatt essen registergericht essen hrb 26718 ban 38300400000204053300 bic cobadeffxxx ust deb11154786 steuernummer 112 e7oe 0833',
#   4: 'lieferschein datum 2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover 437155953 mettler toledo garvens gmbh tries pstr 110 ihre bestellung 4504131483 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rollkarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftstiicken angeben seite von seite gewicht pos bezeichnung menge 1__packstiick menge ihre artikelnr 24110084 bestellnummer 4504131483 lieferantencharge 281750 0050 flachstahl gezogen 553 1059413677 10278 h11 10088 121 4301 aisi 304 von ihre artikelnr 24117709 bestellnummer 4504131483 lieferantencharge 929176 0060 flachstahi gezogen 329 1059413677 10278 h11 10088 4301 aisi 304 von ihre artikelnr 24111667 bestellnummer 4504131483 lieferantencharge 004047 gesamt 260 lieferbedingungen cpt frachtfrei anlieferadresse die leistungserklaérungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten kénnen sie uber unsere homepage unter nttps www thyssenkrupp schulte leistungserklaerungen htm herunterladen thyssenkrupp schulte gmbh geschaftsfihn ung detlef schotten vorsitzender schlorumafsweg 30463 hannover peter zarth poieae ete tebtiai ogmnangs ankverbindung commerzbank sez ger geselischatt essen registergericht essen hrb 26718 ban 38300400000204053300 bic cobadeffxxx ust deb11154786 steuerrummon 5795 0833',
#   5: 'lieferschein 4504133754 datum 4504133755 2021 thyssenkrupp schulte gmbh schlorumptsweg 30453 hannover beleg 2437160038 mettler toledo garvens gmbh auriaaenie 1423759672 eomirstn ihre bestellung 4504133753 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rolikarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftsticken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf thre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge __packstiick menge 0010 rundstah geschliffen besser zerspanbar 037 1059415218 10278 10088 4301 aisi 304 von ihre artikelnr 24110198 bestellnummer 4504133753 lieferantencharge odcz 0020 rundstahl geschliffen besser zerspanbar 127 1059415207 10278 10088 4301 aisi 304 von ihre artikelnr 24110197 bestellnummer 4504133753 lieferantencharge odcz gesamt 108 lieferbedingungen cpt frachtfrei anlieferadresse die leistungserklarungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten kénnen sie uber unsere homepage unter nttps www thyssenkrupp schulte leistungserklaerungen het herunterladen thyssenkrupp schulte gmbh geschéftstahrung detlef schotten vorsitzender schlorumpfsweg 30453 hannover peter zarth esate teetae haggmanng bankverbindung commerzb sitz der gesellschaft essen registergericht hri iban 38300400000204053300 bic cobadeffxxx ust de811154786 stousrnuntors s798 onn',
#   6: 'lieferschein thyssenkrupp schulte gmbh schlorumptsweg_ 30453 hannover datum mbh schlorumpfsweg nnover mettler toledo garvens gmbh geers 1423759672 kampstr ihre bestellung 4504133753 vom 2021 31180 giesen ihr name herrn fritz frése abladestelle rollkarte 3510962744 kunden 113813 kundenbetreuer herr faak ansprechpartner herr faak telefon 0511 42074 fax 0511 42074 mail michael faak thyssenkrupp materials com bitte auf allen schriftsticken angeben seite von seite liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung liefertermin ist unbedingt einzuhalten keine vorab und keine verspatete lieferung auftraggeber mettler toledo garvens gmbh kampstr 31180 giesen wir liefern auf ihre rechnung und gefahr unseren allgemeinen liefer und zahlungsbedingungen www thyssenkrupp schulte gewicht pos bezeichnung menge 1__packstiick menge 0010 vierkantstahl gezogen 024 1059420979 10278 h11 10088 4301 aisi 304 von ihre artikelnr 24113416 bestellnummer 4504133753 lieferantencharge 506691 gesamt lieferbedingungen cpt frachttrei anlieferadresse die leistungserklarungen nach bauproduktenverordnung baupvo verordnung 305 2011 harmonisierten bauprodukten k6énnen sie uber unsere homepage unter html herunterladen thyssenkrupp schulte gmbh geschaftsfiihr detlef sch schierumpaweg s0m6s hence peaitete rung lef schotten vorsitzender tobias hegmanns ankverbindung commerzbank sitz der geselischaft essen register hrb 2671 iban 38360400000208082500 bic cobadeffxxxx ust de811154786 stouernunwners 798 0e33',
#   7: 'datum 2021 seite von mettler toledo garvens gmbh kampstr 31180 giesen deutschland fertigung werk2 ungebucht lieferschein 90834656 mettler toledo mettler toledo measurement instrument shanghai ltd shotasners rag sper l7g ita bee r204 201308 unit 204 building yang hao road china pilot free trade zon 201308 shanghai phone 64850435 fax 61209799 www com ihr auftrag kundenaufrag 4504001963 kunden cde21 auffragsdatum ihre referenz ihr warenempfanger ihr kontakt tel transport incoterms fca shipper address unloaded lieferat see geliefert durch dsv air sea ltd 90834656 pos artikel liefermenge offene menge einheit stk 0010 24345299 flange d60 othd m20 paket 12730155 part order 0020 24345300 flansch d60 ithd m20 paket 12730155 part order 120 300 stk soo 6s7 bank name hsbc bank china company limited shanghai branch account number 688 000660 001 cny 068 000553 055 usd 068 000553 056 eur 068 000553 057 chf',
#   8: 'hommel hercules werkzeughandel lieferschein lieferungsnummer 8102241890 lieferschein datum 2021 warenempfanger 449091502 druckdatum 2021 rsandart gls undennr 449091502 seite hhw zentrale viernheim 68519 viernheim mettler toledo garvens gmbh kampstr 31180 giesen hasede ihr partner aubendienst christoph winter m0151 1955 0077 christoph winter hommel hercules com ihr partner chemnitz robert leistner 03722 5993 2515 03722 5993 2548 robert leistner hommel hercules com artikelbezeichnung artikel menge interne daten charge mhd gewicht sehr geehrte damen und herren herzlichen dank fir ihren auftrag folgende artikel sind dieser lieferung enthalten 209320010 shop benutzer rené liibeck 84057 auftrag 201828317 2021 ihre bestellung 209320010 2021 nachfiillpack 200 paar lose bilsomat 400 303l 1093009354 990 uus 1205011101 stat warennr 39269060 002 folgende positionen sind zur zeit leider nicht lieferbar die nachlieferung erfolgt schnellstens segmentkreissageblatt 425x4x50 144 zahn 1002170003 990 restliche artikel werden aus versandtechnischen griinden separat geliefert haben sie fragen ihrer lieferung wir helfen ihnen gerne weiter bitte halten sie hierzu die lieferscheinkopf genannten daten bereit herzlichen dank die lieferung erfolgt unseren bekannten verkaufs und lieferbedingungen bitte beachten sie hierzu unsere allgemeinen geschaftsbedingungen unter achtung unsere artikelnummer hat sich geandert wir haben eine vorangestellt hommel hercules werkzeughandel gmbh 68519 viernheim 6204 739 info hommel hercules com www hommel hercules com hausanschrift heidelberger str 68519 viernheim sitz viernheim registergericht darmstadt hra 61622 komplementar hommel hercules messtechnik verwaltungs gmbh sitz kiinzelsau amtsgericht stuttgart hrb 590342 gesch ftsfihrer dirk adamczyk zld0'
#   }
# print(main_fun(oc))
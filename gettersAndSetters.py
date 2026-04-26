#!/usr/bin/env python3
fields = ""
input1 = " "
while input1!="":
    fields+=input1
    input1 = input()
word = ""
out = ""
count = 0;
words=[]
for c in fields:
    if ((c==" ")|(c=="\n")|(c=="\t")) & (word!=""):
        words.append(word.replace(";","").replace(" ",""))
        word=""
    else:
        word+=c
words.append(word.replace(";",""))
count=0
name=""
namename = ""
type1=""
for w in words:
    if w=="private":
        count = 0
    if count==1:
        type1 = w
    elif count==2:
        namename = w
        name = w[:1].upper() + w[1:]
        out = out+"\tpublic "+type1+" get"+name+"(){\n\t\treturn "+namename+";\n\t}\n"
        out = out+"\tpublic void set"+name+"("+type1+" "+namename+"){\n\t\tthis."+namename+"="+namename+";\n\t}\n"
    count+=1
print(out)

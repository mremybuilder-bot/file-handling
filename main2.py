file=open("codingal.txd","r")
counter=0
content=file.read()
contentlist=content.split("\n")
print(contentlist)
for i in contentlist:
    if i:
        counter=counter+1
print(f"the number of lines in file is {counter}")
fileread=open("codingal.txd","r")
print("the file is in read mode ")
print(fileread.read())
fileread.close()

filewrite=open("codingal.txd","w")
filewrite.write("file is in write mode")
filewrite.write(" Hi I am Jacob and I am 11 years old")
filewrite.close()

filewrite=open("codingal.txd","a")
filewrite.write("file is in write mode\n")
filewrite.write(" Hi I am Jacob and I am 11 years old")
filewrite.close()
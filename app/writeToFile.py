import datetime

def writeToTXT(TCXfile):
    d = datetime.datetime.now()
    filename = "RowSession" + d.strftime("%d") + d.strftime("%b")

    with open (filename + ".txt", "a") as f:
        f.write(TCXfile)

    with open (filename + ".txt") as r:
        print("Wrote this to " + filename + ": ")
        print(r.read())
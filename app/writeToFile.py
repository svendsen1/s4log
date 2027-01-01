import datetime

def writeToTCX(TCXfile):
    d = datetime.datetime.now()
    filename = "RowSession" + d.strftime("%d") + d.strftime("%b")

    with open (filename + ".tcx", "a") as f:
        f.write(TCXfile)

    with open (filename + ".tcx") as r:
        print("Wrote this to " + filename + ": ")
        print(r.read())
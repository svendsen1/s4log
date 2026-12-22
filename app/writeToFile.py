import datetime

d = datetime.datetime.now()
filename = "RowSession" + d.strftime("%d") + d.strftime("%b")

with open (filename + ".txt", "a") as f:
    f.write("first session is on")

with open (filename + ".txt") as r:
    print(r.read())
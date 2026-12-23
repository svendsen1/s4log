from  writeToFile import writeToTXT
import datetime

def makeHeader(dateAndTime, sport):
    header =    f"""<?xml version="1.0" encoding="UTF-8"?>
                    <TrainingCenterDatabase xmlns="http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2">
                    <Activities>
                        <Activity Sport="{sport}">
                        <Id>{dateAndTime}</Id>"""
    return header

def makeXml():
    # iso formats the time 
    iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")
    start = datetime.datetime.now(datetime.timezone.utc)

    xml = makeHeader(iso(start), "Other")
    return xml

writeToTXT(makeXml())
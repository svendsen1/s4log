from  writeToFile import writeToTXT
import datetime

# iso formats the time 
iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")

# does not include heartrate yet
def makeTrackpoint(time, distance):
    ackt = f"""          <Trackpoint>
            <Time>{iso(time)}</Time>
            <DistanceMeters>{distance}</DistanceMeters>
          </Trackpoint>
"""
    return ackt

def makeLap(startTime, totalTime):
    distance = 0
    cal = 0
    trackpoints = [0,1,2]
    trackpoint = ""
    lap =   f"""      <Lap StartTime="{iso(startTime)}">
        <TotalTimeSeconds>{totalTime}</TotalTimeSeconds>
        <DistanceMeters>{distance}</DistanceMeters>
        <Calories>{cal}</Calories>
        <Intensity>Active</Intensity>
        <TriggerMethod>Manual</TriggerMethod>
        <Track>
"""
    for p in range(3):
        trackpoint +=   makeTrackpoint(startTime, distance + p)
    lapend = f"""        </Track>
      </Lap>
"""
    returnLap = lap + trackpoint + lapend
    return returnLap

def makeHeader(dateAndTime, sport):
    header =    f"""<?xml version="1.0" encoding="UTF-8"?>
<TrainingCenterDatabase xmlns="http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2">
  <Activities>
    <Activity Sport="{sport}">
      <Id>{dateAndTime}</Id>
"""

    xml = header + makeLap(dateAndTime, 100)

    xml += f"""    </Activity>
  </Activities>
</TrainingCenterDatabase>"""
    return xml


def makeXml():
    start = datetime.datetime.now(datetime.timezone.utc)

    xml = makeHeader(start, "Other")
    return xml

writeToTXT(makeXml())
from  writeToFile import writeToTCX
import sys
import csv

# does not include heartrate yet
def makeTrackpoint(time, distance, cadence, watts, speed):
    ackt = f"""          <Trackpoint>
            <Time>{time}</Time>
            <DistanceMeters>{distance}</DistanceMeters>
            <Cadence>{cadence}</Cadence>
            <Extensions>
                <TPX xmlns="http://www.garmin.com/xmlschemas/ActivityExtension/v2">
                <Speed>{speed}</Speed>
                <Watts>{watts}</Watts>
                </TPX>
            </Extensions>
          </Trackpoint>
"""
    return ackt

def makeLap(startTime, rows):
    trackpoints = ""

    for row in rows:
        trackpoints +=   makeTrackpoint(row["timestamp"], row["distance"], row["stroke_rate"], row["watts"], row["speed"])

    lapend = f"""        </Track>
      </Lap>
"""

    lap =   f"""      <Lap StartTime="{startTime}">
        <TotalTimeSeconds>{rows[-1]["timestamp"]}</TotalTimeSeconds>
        <DistanceMeters>{rows[-1]["distance"]}</DistanceMeters>
        <Intensity>Active</Intensity>
        <TriggerMethod>Manual</TriggerMethod>
        <Track>
"""
    returnLap = lap + trackpoints + lapend
    return returnLap

def makeHeader(rows, dateAndTime, sport):
    header =    f"""<?xml version="1.0" encoding="UTF-8"?>
<TrainingCenterDatabase xmlns="http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2">
  <Activities>
    <Activity Sport="{sport}">
      <Id>{dateAndTime}</Id>
"""

    xml = header + makeLap(dateAndTime, rows)

    xml += f"""    </Activity>
  </Activities>
</TrainingCenterDatabase>"""
    return xml


def makeXml(rows):
    start = rows[0]["timestamp"]
    xml = makeHeader(rows, start, "Rowing")
    return xml

def main():
    csv_file = sys.argv[1]
    with open(csv_file, newline="") as f:
        rows = list(csv.DictReader(f))
        
    writeToTCX(makeXml(rows))
main()
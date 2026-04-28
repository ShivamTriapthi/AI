names = ["Burglary", "Earthquake", "Alarm", "JohnCalls", "MaryCalls"]

probablity_burglary = float(input("P(Burglary)"))
probablity_earthquake = float(input("P(Earthquake)"))

probablity_alarm = [
  [
    float(input("P(Alarm | no burglary , no eartquake)")),
    float(input("P(Alarm | no burglary ,  eartquake)"))
   ],
   [
     float(input("P(Alarm | burglary , no eartquake)")),
    float(input("P(Alarm | burglary ,  eartquake)"))
   ]
]

probablity_john_call = [
  float(input("P(JohnCall | no alarm)")),
  float(input("P(JohnCall |  alarm)"))
]

probablity_mary_call = [
  float(input("P(MaryCall | no alarm)")),
  float(input("P(MaryCall |  alarm)"))
]

def calculate_probability(burglary, earthquake, alarm, john_calls, mary_calls):
  prob_bur = probablity_burglary if burglary else 1 - probablity_burglary
  prob_earth = probablity_earthquake if earthquake else 1- probablity_earthquake
  prob_alarm = probablity_alarm[burglary][earthquake] if alarm else 1 - probablity_alarm[burglary][earthquake]
  prob_john = probablity_john_call[alarm] if alarm else 1-probablity_john_call[alarm]
  prob_mary =probablity_mary_call[alarm] if alarm else 1-probablity_mary_call[alarm]

  return prob_bur*prob_earth*prob_alarm*prob_john*prob_mary

while True:
    print("\nEnter values (1 = Yes, 0 = No, -1 = Exit)")

    burglary = int(input("Burglary: "))
    if burglary == -1:
        break

    earthquake = int(input("Earthquake: "))
    if earthquake == -1:
        break

    alarm = int(input("Alarm: "))
    if alarm == -1:
        break

    john_calls = int(input("JohnCalls: "))
    if john_calls == -1:
        break

    mary_calls = int(input("MaryCalls: "))
    if mary_calls == -1:
        break
    
    result = calculate_probability(burglary ,earthquake,alarm , john_calls , mary_calls)

    print("Proble ", round(result,8))

    
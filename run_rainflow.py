from math import sin, cos

time = [4.0 * i / 200 for i in range(200 + 1)]
signal = [0.2 + 0.5 * sin(t) + 0.2 * cos(10*t) + 0.2 * sin(4*t) for t in time]



from pprint import pprint
import rainflow

cycles  = rainflow.count_cycles(signal)
pprint(cycles)
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0:
            return "Green"
        elif timer >30 and timer <=90:
            return "Red"
        elif timer==30:
            return "Orange"

        return "Invalid"
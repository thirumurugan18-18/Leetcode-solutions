class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        fives=0
        tens=0
        twentys=0
        for i in range(0,len(bills)):
            if bills[i]==5:
                fives=fives+1
            if bills[i]==10:
                tens=tens+1
                if fives<=0:
                    return False
                else:
                    fives=fives-1
            if bills[i]==20:
                twentys=twentys+1
                if fives>=1 and tens>=1:
                    fives = fives-1
                    tens = tens-1
                elif fives>=3:
                    fives = fives -3
                else:
                    return False
        return True

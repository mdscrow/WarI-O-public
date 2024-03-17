from random import randint
class Species():
    def __init__(self,initialMember):
        self.eval = 0
        self.members = []
        self.members.append(initialMember)

    def addmember(self,member):
        self.members.append(member)

    def selectRandomMember(self):
        memberNo = randint(0,len(self.members)-1)
        return self.members[memberNo]
    
    def calcTotalEval(self):
        self.eval = 0
        for member in self.members:
            self.eval += member.getEval()

    def getEval(self):
        return self.eval
    
    def reproduce(self): #extremely basic asexual reproduction, just copies the genome completely into the next gen
        self.calcTotalEval()
        roll = randint(0, self.eval)
        for member in self.members:
            if member.eval >= roll:
                return member
            else:
                roll -= member.eval
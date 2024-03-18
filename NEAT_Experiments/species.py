from random import randint
class Species():
    def __init__(self,initialMember):
        self.eval = 0
        self.members = []
        self.members.append(initialMember)

    def addmember(self,member): #adds a genome to the species
        self.members.append(member)

    def selectRandomMember(self): # returns a random member of the species
        memberNo = randint(0,len(self.members)-1)
        return self.members[memberNo]
    
    def calcTotalEval(self): # sets the total eval of the species
        self.eval = 0
        for member in self.members:
            self.eval += member.getEval()
    
    def reproduce(self): #extremely basic asexual reproduction, just copies the genome completely into the next gen
        roll = randint(0, self.eval)
        for member in self.members:
            if member.eval >= roll:
                return member
            else:
                roll -= member.eval

    def getEval(self): #getter
        return self.eval

if __name__ =="__main__":
    print('debugger')
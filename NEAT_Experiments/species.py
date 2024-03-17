from random import randint
class Species():
    def __init__(self):
        self.members = []

    def addmember(self,member):
        self.members.append(member)

    def selectRandomMember(self):
        memberNo = randint(0,len(self.members)-1)
        return self.members[memberNo]
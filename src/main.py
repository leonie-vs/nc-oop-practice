from ghost import Ghost
from mansion import Mansion

caspar = Ghost("Caspar", scariness=1)
print(caspar.boo())

m = Mansion("Hill House")
g1 = Ghost("Spooky Steve", 7)
g2 = Ghost("Wailing Wally", 4)

m.add_ghost(g1)
m.add_ghost(g2)

print(m.spook_all())
# ["👻 Boo! I am Spooky Steve and my scariness is 7!",
#  "👻 Boo! I am Wailing Wally and my scariness is 4!"]
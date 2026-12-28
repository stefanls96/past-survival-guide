# one entry per line of the video: [(text on screen, how it is said, emotion), ...] parts of one line are recorded separately, or a number = keep the character's own voice (line of the first recording). Second value: silence after.
FIRST=("A captain is trapped by enemy planes, so he turns his warship into an island, and sails it away at night.","A captain is trapped by enemy planes, so he turns his warship into an island and sails it away at night.",.7)
LOOP="And it's only there, because";LSAY="And it's only there because..."
T=[(None,.18),(1,.08),(2,.12),(3,.20),
([("Half the crew thinks he's lost his mind, and they leave.",None,.75),("The other half cuts, until there's a jungle where the deck used to be.","The other half cuts until there's a jungle where the deck used to be.",.75)],.25),
([("In the morning, they park next to the shore, and nobody moves.","In the morning, they park next to the shore and nobody moves.",.65),("A pilot flies over, looks down, and sees an island.",None,.7)],.16),(6,.22),
([("That night, the island starts its engine, and disappears.","That night, the island starts its engine and disappears.",.75)],.28),
([("The next day, the same pilot sees an island again.",None,.75),("He's pretty sure it wasn't there yesterday. But islands don't move.",None,.75),("So he says nothing, because who would believe him?","So he says nothing, because who would believe him.",.75)],.28),
([("The other captains thought trees were a stupid idea.",None,.7),("Two days later, their ships are at the bottom of the sea.",None,.7)],.30),
([("And then, the islands run out. It's just open ocean.","And then the islands run out. It's just open ocean.",.75),("And a jungle in the middle of the ocean looks a lot worse than a ship.",None,.75)],.22),
([("So they throw the whole thing overboard, and run.","So they throw the whole thing overboard and run.",.8)],.28),
([("Nine days after they left, a tired little warship pulls into Australia, with half a crew.","Nine days after they left, a tired little warship pulls into Australia with half a crew.",.7)],.28),
([("It's a museum now. You can walk around on it.",None,.65)],.34),([("No trees.","No trees.",.6)],.30)]

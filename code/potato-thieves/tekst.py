# (text, how it is spelled for the voice or None, emotion, silence after)
P=lambda s:s.replace("Parmentier","Parmen-tee-ay")
T=[("In 1748, France made potatoes illegal.","In seventeen forty eight, France made potatoes illegal!",.8,.22),
("People believed they caused leprosy, so they only fed them to pigs.",None,.75,.32),
("A few years later, a French pharmacist named Parmentier was captured in a war.",P("A few years later, a French pharmacist named Parmentier was captured in a war."),.7,.18),
("And in prison, the enemy fed him potatoes. Every single day.","And in prison, the enemy fed him... potatoes. Every, single, day.",.85,.32),
("He expected to get sick. But three years later, he was perfectly healthy.",None,.8,.22),
("So now he knew something that nobody in France believed: potatoes were safe.","So now he knew something that nobody in France believed. Potatoes were safe!",.8,.35),
("When he got home, people were starving. So he told them to eat potatoes.","When he got home, people were starving. So he told them to eat potatoes!",.9,.18),
("But they would rather go hungry than eat pig food.","But they would rather go hungry, than eat pig food.",1.0,.35),
("That's when he realized: they would never take potatoes if he offered them.","That's when he realized. They would never take potatoes, if he offered them.",.75,.16),
("They had to want them.","They had to want them.",.8,.38),
("So in 1787, he planted a huge field outside Paris, and put armed soldiers around it.","So in seventeen eighty seven, he planted a huge field outside Paris, and put armed soldiers around it!",.85,.32),
("People saw the soldiers and thought: whatever is growing in there must be worth a fortune.","People saw the soldiers and thought, whatever is growing in there, must be worth a fortune!",1.0,.28),
("So they came back at night, and they stole it.",None,.75,.25),
("Then they cooked it. And they liked it.","Then they cooked it. And... they liked it!",.9,.32),
("Soon, everybody wanted potatoes.","Soon, everybody wanted potatoes!",1.0,.22),
("So the reverse psychology worked like a charm.","So, the reverse psychology... worked like a charm!",.85,2.3),
("And all that just because","And all that, just because... in seventeen forty eight, France made potatoes illegal!",.8,0)]

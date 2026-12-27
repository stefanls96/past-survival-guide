# Queue

The only source for posting. Claude chat keeps it up to date. Claude Duet reads it, shows Stefan the schedule and schedules only after he approves. All times are Europe/Belgrade.

Status: `READY` = the video is finished and Stefan approved it; show him the schedule, then schedule it. `SCHEDULED` = already waiting in Metricool, do not schedule again. `PUBLISHED` = already live, do not post again. `HOLD` = do not schedule yet.

## For Duet: how to work from Dec 26, 2026

This replaces everything older, including "items 4-6 go through Buffer".

**Now**

1. Roman toilet (item 3) went out on Dec 26, 20:30 on all four networks. Do not post it again.
2. The three older draft posts for it were deleted by Stefan.
3. Do not say that the next videos wait for Buffer.
4. Test done on Dec 27, 05:17: the app went from 8 to 7 after the Roman toilet post. One post for all four networks counts as ONE. Nothing has to be paid. December has 7 posts left.
5. Items 4, 5 and 6 are on `HOLD`. Stefan wants them reworked first. Do not schedule the files that are in the repo now. Wait until the status here says `READY`.

**Every video from now on**

1. Use Metricool, not Buffer. The free plan is enough: 20 posts per calendar month, one per video.
2. Make ONE post with all networks of that item selected, never one post per network.
3. The description, hashtags and first comment are the same on all networks.
4. Set per network inside that one post:
   - YouTube: type Short (or video for a long one), title, public, category Education, not made for kids.
   - Instagram: Reel, also shown in feed, AI label on.
   - TikTok: title, public, AI label on.
   - Facebook: Reel, title.
5. Set the cover frame from the item. Do not trim any video.
6. No "Narrated with an AI voice." in any text.
7. Show Stefan the schedule and wait for his yes. Then schedule, open the post again and check day, time, networks, video length, titles and AI labels.
8. When a video goes out, tell Stefan without being asked.
9. Before a post, look at how many posts are left this month. Tell Stefan early if the plan needs more than there are. January needs about 21 and the free plan has 20.

**Who does what**

- Claude chat makes the videos and texts and keeps this file up to date. It does not schedule.
- Duet schedules, checks, reports and follows the numbers.
- Stefan approves the text, the video and the schedule.

**Numbers to collect for Claude chat**

On Dec 28 after 20:30, when the Roman video is 48 hours old, write down for every published video and every network: views, likes, comments, average watch time and, on Instagram, how many stay past 3 seconds. YouTube numbers in Metricool may still be empty; then say so and do not guess. Give the numbers to Stefan so he can pass them on. The rework of items 4-6 is based on them.

## Queue

| # | File | Day | Networks | Story | Status |
|---|---|---|---|---|---|
| 1 | `medieval-inn.mp4` | Thu, Dec 24, 2026, 20:30 | YouTube, Instagram, TikTok, Facebook | single video | PUBLISHED |
| 2 | `christmas-banned.mp4` | Fri, Dec 25, 2026, 20:30 | YouTube, Instagram, TikTok, Facebook | single video | PUBLISHED |
| 3 | `roman-toilet.mp4` | Sat, Dec 26, 2026, 20:30 | YouTube, Instagram, TikTok, Facebook | single video | PUBLISHED |
| 4 | `fake-spies.mp4` | Wed, Dec 30, 2026, 20:30 | YouTube, Instagram, TikTok, Facebook | single video | HOLD, will be reworked |
| 5 | `man-in-a-box.mp4` | Thu, Dec 31, 2026, 20:30 | YouTube, Instagram, TikTok, Facebook | single video | HOLD, will be reworked |
| 6 | `island-warship.mp4` | Fri, Jan 1, 2027, 20:30 | YouTube, Instagram, TikTok, Facebook | single video | HOLD, will be reworked |

## Weekly plan (agreed Dec 24, 2026)

Only items in the table above are ready to post. This is the plan for what comes next.

| Day | What | Networks | Time |
|---|---|---|---|
| Thursday | Short, full story | all four | 20:30 |
| Friday | Short, full story | all four | 20:30 |
| Saturday | Short, full story | all four | 20:30 |
| Sunday | Long video, 8-10 min | YouTube, Facebook as a test | 15:00 |
| Sunday | One clip from it, leads to the long video | all four | 20:30 |

First weeks: shorts on Dec 30 (spy, item 4), Dec 31 (man in a crate, item 5), Jan 1 (ship disguised as an island, item 6), Jan 7, Jan 8 and Jan 9. The others are not finished yet; do not schedule them until they appear in the table above as READY. First long video and its clip on Jan 10, made from the best of the first three shorts. The best of the Jan 7-9 shorts becomes the long video on Jan 17, and so on every week.

### Next three shorts (stories agreed Dec 24, nothing made yet, do not schedule)

| Day | Story | Style |
|---|---|---|
| Thu, Jan 7 | The king's food taster | funny "you" video with the hooded man |
| Fri, Jan 8 | Switzerland invades Liechtenstein by accident (2007) | map |
| Sat, Jan 9 | The Polish doctor and the fake epidemic | dark and glowing |

Rules for videos from Jan 7 on:

- Before writing, study how the most viewed video on the same story is built. Use the principle, never its words or pictures.
- Write ten openings, keep the best three, Stefan chooses.
- Check every fact first (the "8,000 saved" number in the epidemic story is not confirmed).
- Small on-screen text near the end: "Follow for more true stories". Not spoken, so the loop stays clean.
- Stefan approves the text before any video is made.
- Do not write "Narrated with an AI voice." in any description (Stefan, Dec 26). The AI label on TikTok and Instagram stays on.
- Openings to try (from viral Shorts Stefan sent on Dec 26): start in the middle of an argument or a doubt that somebody says out loud, with no introduction. One of the three proposed openings should do this.
- Titles to try: first person ("I Mailed Myself to Freedom"). A history channel in those Shorts gets 1 to 1.2 million views with "I" titles.
- Use one simple number early that everybody understands, and show it big on the screen.
- Something must move or change on screen all the time, also while nobody speaks.
- End with a question that is easy to answer in a comment. Never "comment WORD and I will send you a link".
- Use the approved drawing style (`code/lik`). Backgrounds can be simple, but everything must make sense.
- Write `PLAN.md` before drawing: movement, light, camera and sound for every shot. Characters lean back before a move, clothes and hands settle after it, and people take real steps. The brightest spot is what the viewer should look at. Every important move has a sound.
- Hands: use the new fist, relaxed hand and pointing hand in `code/lik/telo2.py` (Dec 25). An arm that carries something keeps the elbow low and close to the body, never sticking out like a hook. Videos finished before that stay as they are.
- Things in the hands are drawn in front of the arm and the palm. Only the fingers go over a handle, and only the thumb over a flat or big thing (`ravno()` in `code/lik/lik3.py`).

### Learned until Dec 26 (use for reworking items 4-6 and for everything after)

What our own numbers say (early, few videos):

- CORRECTED Dec 27 with TikTok's second-by-second curve (Windsor.ai): people leave at the very START, not after 10 seconds. Of 100 viewers, still watching at second 2 / 5 / 10 / 20 / 30: inn 63 / 41 / 25 / 17 / 13, Christmas 51 / 31 / 21 / 15 / 12, Roman toilet 53 / 30 / 23 / 20 / 15. After second 10 the line is almost flat: whoever stays, mostly keeps watching. The first 2 seconds matter most, then seconds 2-5.
- 92% of the inn's TikTok viewers were in Serbia and 5% in Bosnia, for a video in English. So TikTok is a weak judge of our stories. On Instagram 68-77% stay past 3 seconds.
- YouTube is the real judge: only about 2% of its views are from Serbia; 30% USA, 8% UK, then Germany, India, Philippines, Canada, Ireland.
- YouTube curve, inn (45 s): biggest fall at 4.5-6.8 s, from 120 to 83, when "It is 1396" and the innkeeper scene come. Second fall at 17-21 s, during the phrasebook explanation. After that it keeps viewers better than most videos of its length. Average 24 s.
- YouTube curve, "2 AM" (60 s): biggest fall at 4.2-7.2 s, from 108 to 90, before the choice is shown. Second fall at 32-40 s, during "in England from 1285, the night watch could arrest...". Average 36 s.
- CORRECTED Dec 27, how to read the two curves above: their percentages are out of "engaged views", not out of all plays, so values over 100 do not mean rewatching. Out of every 100 PLAYS, still watching. Inn: 80 at half a second, 73 at 4.5 s, 51 at 6.8 s, 37 at 18 s, 20 at the end. "2 AM": 62 at half a second, 58 at 4.2 s, 48 at 7.2 s, 33 at 30 s, 12 at the end. So the inn's opening works; its problem is second 5. "2 AM" already loses 38 of 100 at once: its first picture and "It is two in the morning" are too weak. This count is our stand-in for YouTube Studio's "viewed vs swiped away", which YouTube gives to no connected tool without a computer.
- So in both videos people leave when a year or an explanation comes (a guess from two videos, not proof). Put the year on screen, do not say it. No explaining sentence longer than about 3 seconds.
- Small animated history channels with big hits right now (vidIQ, Dec 27): "He Walked 1,600 Miles for a Haircut" (1K subscribers, 5.2M views), "The Worst Apartment In Ancient Rome" (35K, 14.1M, 34 s), "Priests Told The Pope Satan Invented Coffee" (20K, 4.4M, 34 s), "They Dug Out of Prison, Then All 40 Went Back" (1.1K, 118K in 4 days). Pattern: one person or place and one detail that makes no sense. Use the pattern, never their words, pictures or story text.
- SAME MISTAKE IN ALL OUR VIDEOS (frames checked Dec 27): at second 4-6 the inn, Roman toilet, spy, box and warship leave the exciting picture and cut to a calm one where people stand still, in four of the five with a big year. In the inn and "2 AM" that is where most YouTube viewers leave. So: no scene that only sets the time and place. The second scene must continue the action of the first.
- Compared with four hit Shorts (texts read, two of them watched shot by shot): none says a year out loud. The haircut video speaks about 226 words a minute, the coffee one 231, the island one 181, the Rome one 146; ours 154-188. So speed alone is not the reason. In the two we watched, the first frame already shows an action, a picture lasts 2.4-3.5 s, and a new obstacle comes about every 10 seconds.
- Those hits have very simple characters (ball heads, stick arms, big faces). More detail in our figures is not what is missing. Spend the work on action, faces and backgrounds.
- LENGTH, corrected Dec 27: shorter is not proven better. The history hits last 34 to 98 seconds, most about 60. Studies contradict each other. Take as long as the story keeps giving something new.
- Hits are partly luck: the channel with 5.2M for one Short got 3,266 for the next one; its middle result is about 29,000 (11 Shorts). Another has a middle result of about 7,000 (18 Shorts) and two above 500,000. Judge the channel after about 20 videos.
- Demand for the three held stories (vidIQ title search, not complete): island warship is the strongest (851K on a channel with 1.2K subscribers, posted Dec 13). Mailed-in-a-box stories work (1.2M for Brian Robson), the Henry Brown ones we found only about 26K. Garbo is the weakest (best found 82K).
- Our warship text is too close to that 851K video by accident (same first line idea, "islands do not move", "only the island made it"). It must get another structure before it goes out.
- Proposed, NOT approved by Stefan yet: order warship, box, spy.
- Pauses between sentences take about 29% of the Roman and Christmas videos. No pause at all in the first 5 seconds, and about half as much later.
- "2 AM: A or B?" did best on Instagram: most views and likes, 31 s average watch time. The viewer is the main character and has to choose.
- New and old drawing style: no clear winner yet. Compare all videos at the same age, 48 hours after posting.

Shorts:

- First seconds: the most unbelievable fact, the same one the title and cover promise.
- The most unbelievable picture is on screen in the very first frame, and the voice starts at once. By second 3 the viewer has a question or a choice, answered only at the end. Then a turn in the middle.
- Try some where the viewer chooses.

Long videos:

- Strongest fact in the first 5 seconds, a concrete detail or number by second 20, a new question around second 40, a big turn in the middle.
- A new reason to stay every 60-90 seconds.
- The picture changes every 3-5 seconds in the first minute, later every 5-8.
- Thumbnail: 4 words at most, one clear emotion.

Titles and topics:

- Claude writes 10 titles, Stefan chooses.
- Topics: look at 5 similar history channels and find videos with at least 3 times their usual views. Take the topic, never the words or pictures, and find our own angle.

Against losing monetization (YouTube "inauthentic content" rule):

- Titles must not all follow one formula, and every story needs a different structure, not only a different subject.
- Keep the text, sources and code of every video as proof that the work is ours.

---

## 1. Would You Sleep in This Medieval Inn?

- File: `medieval-inn.mp4` (44 s, vertical 1080x1920, 16 MB)
- Day: Thursday, December 24, 2026, 20:30
- Networks: YouTube, Instagram, TikTok, Facebook
- Story: single video, no other parts
- Cover: frame at 3000 ms

### YouTube

- Type: Short, public, not made for kids, category Education
- Title: Would You Sleep in This Medieval Inn? #shorts
- Description:

```
One bed, two strangers, and an innkeeper who promises there are no fleas.

Based on La Manière de langage, a real French phrasebook from 1396.
Narrated with an AI voice.
```

- Hashtags: #history #medieval #middleages
- First comment: Bed with two strangers, or the stable with the horses? Be honest.

### Instagram

- Type: Reel, also shown in feed, AI label on
- Title: none
- Description:

```
Would you get in, or sleep with the horses? 🐴

Based on a real French phrasebook from 1396.
Narrated with an AI voice.
```

- Hashtags: #history #medieval #middleages #historyfacts
- First comment: none

### TikTok

- AI label on, public
- Title: Would you sleep in this medieval inn?
- Description:

```
Would you get in, or sleep with the horses? 🐴 Based on a real French phrasebook from 1396. Narrated with an AI voice.
```

- Hashtags: #history #medieval #middleages #historyfacts
- First comment: none

### Facebook

- Type: Reel
- Title: Would You Sleep in This Medieval Inn?
- Description:

```
Would you get in, or sleep with the horses? 🐴

Based on a real French phrasebook from 1396.
Narrated with an AI voice.
```

- Hashtags: #history #medieval #middleages
- First comment: none

### Sources

- La Manière de langage, 1396 (innkeeper, mice, rats, traps): https://txm-bfm.huma-num.fr/txm/pdf/maniere1396.pdf
- An Anglo-Norman Reader, ch. 5 (fleas, washing legs, rushes): https://books.openbookpublishers.com/10.11647/obp.0110/ch5.xhtml
- Shared beds, notes on Ian Mortimer: https://blogs.valpo.edu/ellenfoster/?p=774

---

## 2. The Year Christmas Was Banned

- File: `christmas-banned.mp4` (41 s, vertical 1080x1920, 42 MB)
- Day: Friday, December 25, 2026, 20:30
- Networks: YouTube, Instagram, TikTok, Facebook
- Story: single video, no other parts
- Cover: frame at 2500 ms

### YouTube

- Type: Short, public, not made for kids, category Education
- Title: The Year Christmas Was Banned #shorts
- Description:

```
England, 1647. Parliament cancels Christmas, shops must stay open, and holly is not allowed. Then somebody in Canterbury brings out a football.

Narrated with an AI voice.
```

- Hashtags: #history #christmas #england
- First comment: Open your shop, or join the football? Be honest.

### Instagram

- Type: Reel, also shown in feed, AI label on
- Title: none
- Description:

```
Merry Christmas! In 1647, this was against the law. 🎄

Would you open your shop, or play football?
Narrated with an AI voice.
```

- Hashtags: #history #christmas #england #historyfacts
- First comment: none

### TikTok

- AI label on, public
- Title: The Year Christmas Was Banned
- Description:

```
Merry Christmas! In 1647, this was against the law. 🎄 Would you open your shop, or play football? Narrated with an AI voice.
```

- Hashtags: #history #christmas #england #historyfacts
- First comment: none

### Facebook

- Type: Reel
- Title: The Year Christmas Was Banned
- Description:

```
Merry Christmas! In 1647, this was against the law. 🎄

Would you open your shop, or play football?
Narrated with an AI voice.
```

- Hashtags: #history #christmas #england
- First comment: none

### Sources

- National Geographic: https://www.nationalgeographic.com/premium/article/christmas-ban-england-puritans-cromwell
- RTE Brainstorm, Martyn Bennett: https://www.rte.ie/brainstorm/2020/1118/1178881-christmas-banned-cancelled-ireland-britain-1647
- Canterbury Christ Church University (football, riot): https://blogs.canterbury.ac.uk/expertcomment/?p=12282
- University of Portsmouth (ban widely ignored): https://history.port.ac.uk/?p=3026

---

## 3. What Romans Used Instead of Toilet Paper

- File: `roman-toilet.mp4` (43 s, vertical 1080x1920, 29 MB)
- Day: Saturday, December 26, 2026, 20:30
- Networks: YouTube, Instagram, TikTok, Facebook
- Story: single video, no other parts
- Cover: frame at 3500 ms
- Changed Dec 26, 16:48, on Stefan's request: one Metricool post for all four networks, with the Instagram description and hashtags below on all of them, and the YouTube first comment. The three older separate posts (Instagram, TikTok, Facebook) are only drafts now. Never turn them on, or the video goes out twice.

### YouTube

- Type: Short, public, not made for kids, category Education
- Title: What Romans Used Instead of Toilet Paper #shorts
- Description:

```
Twenty seats, no walls, and a sponge on a stick. But did Romans really wipe with it? The evidence is not so clear.

```

- Hashtags: #history #ancientrome #romans
- First comment: Sponge on a stick, or a piece of broken pot? Choose one.

### Instagram

- Type: Reel, also shown in feed, AI label on
- Title: none
- Description:

```
Twenty seats. No walls. One sponge on a stick. 🧽

Sponge or broken pot: what would you choose?
```

- Hashtags: #history #ancientrome #romans #historyfacts
- First comment: none

### TikTok

- AI label on, public
- Title: What Romans Used Instead of Toilet Paper
- Description:

```
Twenty seats. No walls. One sponge on a stick. 🧽 Sponge or broken pot: what would you choose?
```

- Hashtags: #history #ancientrome #romans #historyfacts
- First comment: none

### Facebook

- Type: Reel
- Title: What Romans Used Instead of Toilet Paper
- Description:

```
Twenty seats. No walls. One sponge on a stick. 🧽

Sponge or broken pot: what would you choose?
```

- Hashtags: #history #ancientrome #romans
- First comment: none

### Sources

- National Geographic (sponge debate, pottery pieces): https://www.nationalgeographic.com/history/article/what-people-do-before-toilet-paper
- Popular Science (20 seats in Ostia): https://www.popsci.com/science/ancient-roman-toilets/
- Brandeis Magazine, Ann Olga Koloski-Ostrow (sewers, flames): https://www.brandeis.edu/magazine/2013/spring/arts-and-culture/roman%20smells.html
- Nature (rats and sewers): https://www.nature.com/articles/533456a

---

## 4. He Invented 27 Spies. Germany Paid Them All.

- File: `fake-spies.mp4` (59 s, vertical 1080x1920, 33 MB)
- Day: Wednesday, December 30, 2026, 20:30
- Networks: YouTube, Instagram, TikTok, Facebook
- Story: single video, no other parts
- Cover: frame at 4300 ms

### YouTube

- Type: Short, public, not made for kids, category Education
- Title: He Invented 27 Spies. Germany Paid Them All. #shorts
- Description:

```
Juan Pujol García, codename Garbo, spied on London without ever being there. He made it all up, and got a medal from both sides.

```

- Hashtags: #history #ww2 #spy
- First comment: Which lie would you never have believed: the wine in Glasgow, or the widow's pension?

### Instagram

- Type: Reel, also shown in feed, AI label on
- Title: none
- Description:

```
27 spies. Not one of them was real. And he still got paid for all of them. 🕵️

The true story of Juan Pujol García, codename Garbo.
```

- Hashtags: #history #ww2 #spy #historyfacts
- First comment: none

### TikTok

- AI label on, public
- Title: He invented 27 spies and Germany paid them all
- Description:

```
27 spies. Not one was real. 🕵️ The true story of Juan Pujol García, codename Garbo.
```

- Hashtags: #history #ww2 #spy #historyfacts
- First comment: none

### Facebook

- Type: Reel
- Title: He Invented 27 Spies. Germany Paid Them All.
- Description:

```
He never went to London. He never met his 27 agents, because they did not exist. And he got a medal from both sides. 🕵️

The true story of Juan Pujol García, codename Garbo.
```

- Hashtags: #history #ww2 #spy
- First comment: none

### Sources

- MI5, Agent Garbo (three refusals, Lisbon, guidebook, Glasgow wine, D-Day, both medals): https://www.mi5.gov.uk/agent-garbo
- English Heritage (27 invented agents, all paid for by the Germans): https://english-heritage.org.uk/visit/blue-plaques/juan-pujol-garcia
- The agent who "died" and the widow's pension: https://www.barcelona-metropolitan.com/features/a-master-of-disguise/

---

## 5. He Mailed Himself to Freedom in a Wooden Box

- File: `man-in-a-box.mp4` (58 s, vertical 1080x1920, 30 MB)
- Day: Thursday, December 31, 2026, 20:30
- Networks: YouTube, Instagram, TikTok, Facebook
- Story: single video, no other parts. The end runs into the start, so do not trim it.
- Cover: frame at 3000 ms

### YouTube

- Type: Short, public, not made for kids, category Education
- Title: He Mailed Himself to Freedom in a Wooden Box #shorts
- Description:

```
In 1849, Henry Brown shipped himself from slavery in Virginia to freedom in Philadelphia. 27 hours in a box marked "this side up".

```

- Hashtags: #history #blackhistory #truestory
- First comment: 27 hours in a three-foot box, and you cannot make a sound. Would you have dared?

### Instagram

- Type: Reel, also shown in feed, AI label on
- Title: none
- Description:

```
The box said "this side up". Nobody read it. 📦

The true story of Henry "Box" Brown, 1849.
```

- Hashtags: #history #blackhistory #truestory #historyfacts
- First comment: none

### TikTok

- AI label on, public
- Title: He mailed himself to freedom
- Description:

```
The box said "this side up". Nobody read it. 📦 The true story of Henry "Box" Brown, 1849.
```

- Hashtags: #history #blackhistory #truestory #historyfacts
- First comment: none

### Facebook

- Type: Reel
- Title: He Mailed Himself to Freedom in a Wooden Box
- Description:

```
His wife and children were sold away. So Henry Brown had himself nailed into a box and mailed to freedom. 📦

Virginia to Philadelphia, 1849. 27 hours.
```

- Hashtags: #history #blackhistory #truestory
- First comment: none

### Sources

- US National Park Service (box size, three air holes, water, "this side up", 27 hours): https://www.nps.gov/nebe/learn/historyculture/henryboxbrown.htm
- National Geographic (family sold in 1848, the knock and the answer): https://www.nationalgeographic.com/culture/article/this-magician-escaped-slavery-by-mailing-himself-to-freedom
- Paying to keep the family together: https://www.worldhistory.org/Henry_Box_Brown/
- The two men who sat on the box: https://www.historynet.com/henry-box-brown-a-slave-signed-sealed-and-delivered
- William Still, The Underground Rail Road, 1872 (opening the box, first words): https://hd.housedivided.dickinson.edu/node/22492

---

## 6. This Island Is a Warship

- File: `island-warship.mp4` (57 s, vertical 1080x1920, 35 MB)
- Day: Friday, January 1, 2027, 20:30
- Networks: YouTube, Instagram, TikTok, Facebook
- Story: single video, no other parts. The end runs into the start, so do not trim it.
- Cover: frame at 2600 ms

### YouTube

- Type: Short, public, not made for kids, category Education
- Title: This Island Is Actually a Warship #shorts
- Description:

```
In 1942, the crew of the Dutch minesweeper Abraham Crijnssen covered their ship in trees and escaped to Australia as an island.

```

- Hashtags: #history #ww2 #navy
- First comment: Would you have stayed on board, or gone when the captain said you could?

### Instagram

- Type: Reel, also shown in feed, AI label on
- Title: none
- Description:

```
Four ships tried to escape. Only the one dressed as an island made it. 🏝️

The true story of the Abraham Crijnssen, 1942.
```

- Hashtags: #history #ww2 #navy #historyfacts
- First comment: none

### TikTok

- AI label on, public
- Title: This island is a warship
- Description:

```
Four ships tried to escape. Only the one dressed as an island made it. 🏝️ The true story of the Abraham Crijnssen, 1942.
```

- Hashtags: #history #ww2 #navy #historyfacts
- First comment: none

### Facebook

- Type: Reel
- Title: This Island Is Actually a Warship
- Description:

```
The captain gave the craziest order of the war: cut down trees. Eight days later, an island arrived in Australia. 🏝️

The true story of the Dutch minesweeper Abraham Crijnssen, 1942.
```

- Hashtags: #history #ww2 #navy
- First comment: none

### Sources

- Royal Australian Navy (hiding by day, moving at night, fate of the other three ships): https://seapower.navy.gov.au/hmas-abraham-crijnssen
- Australian Register of Historic Vessels (Captain Van Miert let men leave, arrival on March 15): https://arhv.sea.museum/en/objects/147219/abraham-crijnssen
- Australian War Memorial: https://www.awm.gov.au/exhibitions/alliesinadversity/australia/crijnssen
- The escape in detail: https://tracesofwar.com/articles/2728/Escape-of-Hr-Ms-Abraham-Crijnssen.htm

---

## Published, do not post again

| File | Story | Date | Links |
|---|---|---|---|
| `medieval-winter-night-vertical.mp4` | One Medieval Winter Night, Part 1 | Dec 24, 2026 | [YouTube](https://www.youtube.com/shorts/2-goagGRKOs), [TikTok](https://www.tiktok.com/@pastsurvivalguide/video/7722664387080654086), [Instagram](https://www.instagram.com/reel/DhT8LyZg-OE/), [Facebook](https://facebook.com/reel/40667523266224576) |
| `medieval-winter-night-part-2.mp4` | One Medieval Winter Night, Part 2 | Dec 24, 2026 | [YouTube](https://www.youtube.com/shorts/0KXIgoiQ2Zc), [TikTok](https://www.tiktok.com/@pastsurvivalguide/video/7722793597074165010), [Instagram](https://www.instagram.com/reel/DhU1h-JBInB/), [Facebook](https://facebook.com/reel/1828844941734250) |
| `medieval-inn.mp4` | Would You Sleep in This Medieval Inn? | Dec 24, 2026 | [YouTube](https://www.youtube.com/shorts/yk8lFbi1pGk), [TikTok](https://www.tiktok.com/@pastsurvivalguide/video/7722955489964854546), [Instagram](https://www.instagram.com/reel/DhV9WHesE9X/), [Facebook](https://facebook.com/reel/1668549915004255) |
| `christmas-banned.mp4` | The Year Christmas Was Banned | Dec 25, 2026 | [YouTube](https://www.youtube.com/shorts/LqvJx72xjjs), [TikTok](https://www.tiktok.com/@pastsurvivalguide/video/7723326367668045842), [Instagram](https://www.instagram.com/reel/DhYiLygC9dd/), [Facebook](https://facebook.com/reel/1797582808007348) |
| `roman-toilet.mp4` | What Romans Used Instead of Toilet Paper | Dec 26, 2026 | [YouTube](https://www.youtube.com/shorts/AEyzTdjkO_0), [TikTok](https://www.tiktok.com/@pastsurvivalguide/video/7723697540222192917), [Instagram](https://www.instagram.com/reel/DhbG_LwqHZ0/), [Facebook](https://facebook.com/reel/29077008545310461) |

`medieval-winter-night-youtube.mp4` is a joined version of both parts. It was not published and is not in the queue.

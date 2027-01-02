# The Not Club: source and guide

A browser 3D cartoon game (Three.js r128, plain JavaScript, no framework). One bookshelf of stories, about thirty of them, starring Brandon and his friends. This guide is written so that a new Claude session with no history can carry on.

- **Main public copy (the one friends have the link to):** https://claude.ai/artifact/HSeUUrsLWchS1wNU7C6J1V
- **Copy on GitHub Pages:** https://toriobrandon.github.io/brandontorio-site/play/ . It also installs on a phone or iPad and then works with no internet.
- Saved progress belongs to one browser at one address, so the two copies do not share it.

## Change something, start to finish

```
cd game-source
# edit a file (table below)
bash build.sh                  # joins everything into index.html, prints the size, reports typing mistakes
python3 tests/shot.py x.py     # look at it (see Testing)
bash app/make_offline.sh       # rebuilds ../play from pub/  (first run downloads the libraries)
```

Then publish both copies:
1. **GitHub Pages:** commit `play/` and `game-source/`, push to `main`. It is live a minute or two later. Installed copies pick up only the files that changed.
2. **The claude.ai page:** publish `pub/index.html` as `index.html` to the artifact above, on the live version (read it first), and leave its other files alone. Only the Claude account that owns the page can do this. From another account, publish a new page and tell Brandon the link is different.

Needs: Python 3, Node, Chrome, and `pip install playwright` for the tests.

## Where things are

| What | File |
|---|---|
| Page, engine, movement, collisions, camera, sound | `index0.html` |
| Order everything is joined in, and small patches | `build.py`, `build.sh`, `mkfree.py`, `mkhaw.py` |
| People: bodies, faces, hair, clothes | `cast.py`, `cast2.js`, `cast3.js`, `kids.js`, `kids2.js` |
| The bookcases | `shelf.js`, **generated** by `python3 mkcases.py` from `cases*.js`; looks in `shelf.css` |
| HD look (sky, wet roads, leaves, light) | `hd.js`, edit it directly (`aaa.py` made the first version long ago; do not run it) |
| Title screen scenes | `reel.js` |
| Menu | `menu.js` |
| "Watch it play" (the computer plays each story) | `watch.js`, `watchb.js` |
| Extra solid boxes, by level, in world coordinates | `xs.json` |
| Separate pages: Lakewood remaster, farm, 2005-style online game | `pub/skyler`, `pub/farm`, `pub/old` |
| The seven puzzle games, copied from their claude.ai pages | `app/pz/` (the list is `PZ` in `app/mkapp.py`) |

Do not edit `index.html`, `lvlife.js`, `lvfree.js`, `lvhaw1.js`, `lvhaw2.js`, `lvnim3.js` or `lvnon3.js`: the build writes them. For Hawaii edit `lvhaw1.src.js` and `lvhaw2.src.js`.

### Level numbers

| No. | Story | Main files |
|---|---|---|
| 0 | Big Bang | `bang.js` |
| 1 | Skyler | `index0.html`, `temples.js`, `shrine.js`, `sham.js` |
| 2 / 24 | Brandon's House, past / present | `house18.js`, `lvh.js` |
| 3 | Run Club | `lv2.js` |
| 4 | Harwood Algebra | `lvhw.js` |
| 5 | Short Film | `lvdbz.js` |
| 6 / 20 | Captain Bob 1 / 2 | `lvbob.js`, `lvb2.js` |
| 7 | Samurai Vivek | `lvvivek.js` |
| 8, 9, 21, 22 | Would You Rather: meat, pets, bulls, closet | `lvmeat.js`, `lvpets.js`, `lvwyr.js` |
| 10 | Mr. Somebody | `lvsome.js` |
| 11 | Fire Hydrant | `lvhyd.js` |
| 12 | Nanny's House | `lvnan.js`, `pub/nanny.js` |
| 13 | Pickleball | `lvpk.js` |
| 14 | Brown Brothers | `lvbro.js` |
| 15 | Game Night | `lvch.js` |
| 16 | Free Play | `lvfree1-4.js`, `lvmix.js`, `planets.js`, `lvgems.js`, `lvgym.js`, `lvcity.js`, and `lvfev.js` + `lvfev2.js` for the East Village part (it copies pieces of level 26, so changes there show up here too) |
| 17 | American Chaos | `lvbad.js` |
| 18 | Silly Underhead | `lvund.js` |
| 19 | ATX Run Guide | `lvatx.js` |
| 25 | Live Life | `lflife1-7.js` |
| 26 | East Village | `lvev*.js` (streets `lvev2`, apartment `lvevapt`, dance studio `lvevpmt`, friends, who is with you and dance class `lvev7`, home `lvev8`, 1 Av station and the L `lvevsub`, Rockaway `lvevrock`, Bathhouse `lvevbath`, fare kiosks and the inside of the M14 bus `lvevbus`, McCarren track and the bar `lvevtrk`, friends asking you to do things plus the timed mile, Lovers of Today and the dinner party `lvevask`, the bus ride with the proof-of-payment check `lvevfare`, the camera that never clips and the "Who are you?" and "Who do you wanna invite?" screens `lvevcam`, what you do in those places plus the spicy pot, Diana, Alex and Bryan `lvev9`) |
| 30 | Race Day | `lvmar1.js`, `lvmar2.js` |
| 31 | Hawaii | `lvhaw1-4` |
| 32 | Whitley vs. the Non-Believers | `lvnon1.js`, `lvnon2.js`, `nb3.js` |
| 33 | Boohoo | `lvnim1.js`, `lvnim2.js`, `nm3.js` |
| 40 | Barton Creek | `lvbc1.js` (the place), `lvbc2.js` (everything you do there), `lvfbc.js` (its part of Free Play) |

A level is a builder that draws the place and calls `solid(...)` for everything you can bump into, then returns an object the engine calls every frame: `up(dt)` (step), `use()` (the button by your hand), `cam` (own camera), `goal()`, `test()` (state for tests), `end()` (put everything back). HD hooks a level can set: `hdW` wet/water, `hdD` sun direction, `hdE` evening, `hdSp` space, `hdAu` autumn leaves, `hdIn` indoors, `noGrass`, `hdH` things to hide.

Anything that takes over the controls must have a way out. Add `quit()` to the level: it returns `['Leave', fn]` while something is going on and nothing otherwise. The engine shows it as the white button beside Menu, and Escape does the same.

Nobody is ever stuck in a forced part either. `part.py` (runs near the end of `build.py`) adds two things to each story: `part()` returns what "Skip this part" does right now, and `film()` says there is only something to watch, which gets run through quickly to its end. The menu opens at any moment, even in a cutscene or a conversation, holds the game still, and offers "Skip this part". The same button shows by itself after 30 seconds in one part. A new stage in a story needs a line in `part.py`. Puzzle games are left out.

Would You Rather: `lvwyd.js` is the engine for all four. Each side is a list of beats that take turns, something good and then the catch. The other side is always one press away and lands on a good part that has not been heard yet. Golf and driving are optional and can be left at any time.

Worlds you left give their graphics memory back after a few seconds (`trimW` in `build.py`, the last two are kept). They load again by themselves if you return, so do not keep your own copies of a world's shapes.

The Puzzles bookcase: The Five Temples lives in `pub/temples/` and opens inside the game. The others are links in `PUZ` in `shelf.js`.

## Testing

Run from this folder, after a build and after `bash app/getlibs.sh`:

- `python3 tests/shot.py my.py` opens the game with the clock stopped and runs `my.py`, where `pg` is the page. In the page, `__g.startLv(26)` starts a level, `__g.step(.033)` moves time on, `__g.draw(.01)` draws one frame, `__g.h.p` is where you are, `__g.near(x,z)` lists the solids there.
- `IDS='[26]' python3 tests/shot.py tests/npc.py` finds people walking through things. `REEL=1` does the title screen.
- `IDS=26 python3 tests/shot.py tests/coltest.py` pushes the player at everything and reports what he passes through.
- `IDS='[0,1,26]' python3 tests/shot.py tests/hdqa.py` switches HD on and off and reports graphics errors.
- `python3 tests/shot.py tests/nav.py` works the bookcases.

After every level change: play it to the end with the Watch player, look at it at 1200x760, 390x844 and 844x390, in normal and in HD, and check the sound version too, since steps on the beat come from the music clock.

## House rules

**Playing**
- Everything a person needs to do is obvious or has an objective. No dead ends. Hints come after a while; nobody is babied. The players are adults and get bored of repetition.
- No walking through things and no invisible walls. Colliders fit what you see.
- Normal and HD are the same game. HD everywhere except the puzzles and Simulated Life; American Chaos keeps it.
- As little on screen as possible, above all on a phone. Lettering is always straight. Say exactly which button or gesture to use.
- When Brandon gives a line, use it word for word. Do not add many of your own.

**Names and privacy (these pages are public)**
- First names and nicknames only. No surnames, street addresses, apartment or building names, phone numbers, or anything out of private messages. That goes for comments and commit messages too.
- Kid-friendly. Good-natured jokes only.
- Original designs: no copyrighted characters, brand logos, song lyrics or real artworks. Real places may be named in plain letters, kindly.

**Names that get mixed up**
- Witherwings is Brandon, Clawfoot is Cristian, Yellowtail is Taha.
- Cristian and Christian are two people. Christian is the pickleball opponent and the Chairman.
- It is Silly Underhead, never Underhead. It is Beth.

**Working with Brandon**
- He wants finished changes published straight to the public game, with no preview step.
- He plays on a computer and a phone and reports what he sees; believe the report and reproduce it.

## Speed notes

- `build.py` `SPL`: worlds in this set have their big meshes cut into blocks so only what is on screen is drawn. Only East Village gains from it; it made the others no faster. Code that needs a mesh's whole triangle list must read `userData.ixF`, not `geometry.index`.
- Places that are switched off are skipped when positions are updated, so set `visible` before relying on `matrixWorld`.
- HD: grass is skipped where there is no lawn nearby (levels with `hdGO`), and shadows redraw every other frame once the picture has had to step down.
- Picture sharpness drops when frames run slow and climbs back when they do not.
- `jokes.py` adds the second line under titles that have none, at the end of the build. `tri.js` makes rooms solid by what is drawn; `TRL` in it lists the levels that use it.

## Bringing in newer houses

Brandon's House and Nanny's House are drawn in his Family Houses project. When they improve there, bring the improvement here with the scripts in `house-import/` (they expect the current `poco.html`, `nanny.html` and the baked daylight picture next to them; paths are at the top of each script).

1. `mk26.py` turns `poco.html` into `house18.js`. It leaves out toy-sized gameplay, puzzle pieces, hidden rooms and Christmas, and re-applies what people-sized players need (wider foyer opening, clear stair landing, the patio table by the pool for the cannonball contest, extra solid furniture).
2. `nx26.py`, `nb26.py`, `mkn26.py`, in that order, turn `nanny.html` into `nanny.js`, light included. The garden stays the one this game already had.

`house18.js` is used by Brandon's House (past and present), Game Night's way in and Free Play. `nanny.js` is used by Nanny's House and Free Play. After an import, let Watch play all of them to the end.

`turn.js` is the indoor camera that turns corners while you hold forward. A level switches it on with `turn:()=>true`.

## Links, updates and offline (the website copy)

- Every level has its own address, made by `app/mkapp.py` from the level names: `play/eastvillage` and `play/east-village` both open The East Village. A new level gets one by itself. They are noindex and not linked from the site.
- New versions put themselves in. `offline.js` reloads the page only if nobody has touched it yet; otherwise the new version is there next time. There is no message to tap.
- The first visit waits 4 seconds, then saves every file in `play/`. "Ready to play offline" means all of it, and the menu says so too. Each file is checked against its hash before it is kept.
- The puzzle games have their own claude.ai pages. The website copy uses the copies in `app/pz/` instead, so they work offline and have addresses like `play/waterfirst`. When one changes on claude.ai, copy its files into `app/pz/` again. A new one needs a line in `PZ`; the build stops if a shelf game would still open on claude.ai.
- Portraits are drawn when something first shows one, or one at a time while you play (`picL`, `facePicL`). Use `facePicL` for a new character, not `facePic`.

## Free Play is one planet

- The map is one rectangle (`WXA..WXB`, `WZA..WZB` in `planets.js`) that repeats in both directions. The shader wraps every point around the player and bends it over a ball, and `BND` does the same in code. Use `wdx()` / `wdz()` for any distance between two things, never plain subtraction.
- `PLN` is the list of places on it. They are only names and landing spots now, there is nothing between them.
- `lvmix.js` has what is only drawn when the lens can see it (`culAdd`, `ownC`), the run-ins between characters from different stories (`SPT` where, `SCR` what they say), the odd things standing around, and the traffic (`road_`).
- When something is hidden set `visible` to `false`, never `0`. Three.js still draws `0`.

## Cameras in the houses

`tri.js` knows every wall. `camSeek` finds a seat with nothing in the way, `seeMe` keeps the lens on your side of the wall, `lensOff` hides flying things in front of it, and leaves dissolve near it.

Nanny's House keeps its ceilings on and the camera stays under them. It is drawn bigger than the model: `NK` in `lvnan.js` is the size in its own game, `NKF` the size in Free Play, where it has to fit between the roads (`FPD` in `lvfree1.js`).

## East Village days

Five things and it is the next day (`nextDay` in `lvev3.js`): new list, and you wake up on a random sidewalk.

## Sitting, and walking through things

- `seat.js` is the one rule for everybody who sits or lies down, in every level. It finds the seat that is drawn under a person and puts them on top of it, at its front edge, facing out. It only changes the picture. Do not nudge heights by hand for a new chair.
- Before every publish run both checks on the built page. They play each level by themselves:
  - `node tests/walk.js URL 100 24 2 12 31 ...` lists people, you, or the camera going through something drawn, and people standing inside furniture.
  - `node tests/seats.js URL OUTDIR 100 24 2 31 ...` takes a before and after picture of every seat somebody uses. Look at them.

## Free Play: getting up high, run clubs, coming back

- `CRS` / `course_` in `lvmix.js`: twelve platform courses in the empty areas, six kinds. The top throws you across the planet. `tests` note: each step must be reachable with a double jump, and no step may hang right over the last one.
- The run club board (`RCL`, `rcGo`, `rcT` in `lvgems.js`) replaced the trip to Lady Bird Lake. Nothing on the Things to do list may send you out of Free Play.
- A book opens a story. `window.__fpR` remembers where you were, and `fpB_` in `build.py` keeps "Back to Free Play" on the screen.
- `groupT` in `lvmix.js` puts people around you wherever you land. `leafS` makes leaves solid where your body is.
- Nothing knocks over the Squad of Trickiness. The vehicle flies instead (`v.flp` in `lvfree2.js`).
- The roach is the size of a real roach. Only the mosquito is giant.

## Phones run out of room

Free Play used about 1.1 GB on a phone, and an iPhone closes a page like that. `slim` in `kids.js` keeps colors and directions in bytes once a place is built, `house18.js` throws away what the house was built from, small pictures are half size on phones (`PHN`), and anything at the side of a long run is made when you get close. Do not keep big plain arrays after a level is built.

## Other rules that live in one place

- `faceP` in `build.py`: what somebody says is never drawn over a face. Do not place bubbles by hand.
- `sides.js`: what is at the side of long runs (Run Club, Race Day, Hawaii, ATX). `sideRow(group, path, width, list, options)`.
- Live Life: if furniture is in the way on every side, people climb over it (`path_` in `lflife3.js`).
- Would You Rather: after six pages a speed round shows both sides fast (`rap` in `lvwyd.js`).
- Pickleball: he plays every point a different way (`PLN_` in `lvpk.js`).
- `zone` in the Hawaii and Whitley files lights the rooms from the floor up, so ceilings are not dark. Ceilings are only drawn from below.

## Free Play: powers, the hook, the sky
- `lvhook.js`: picking things up. Only the crane (hook: things you walk into stick, Shift drops, F throws) and Frogbutt (tongue: grab, then throw) hold things. `GRB` is the list of trees, benches and bins that can come out of the ground: `lft()` in `lvcity.js` remembers every corner they are made of while the world is built, and `grbOut` folds those corners away in the big mesh. `hkOff` puts everything back when you leave.
- Every power has to be visible. A hit, a shot, a push and an emote are the four kinds; `HITS` is who hits differently, `vis_` adds the look to an old power. Anything you wave around must have a cleanup (the 4th argument of `eff`), or it stays in the world when you turn into somebody else.
- `lvsky.js`: Poncho, the snake, the cow, the snowman and the planets, hung around the camera and never bent with the ground; and the telescope.
- Characters are real sizes next to people (`REAL` in `lvfree2.js`). Floating steps are solid up to the top of whoever you are (`TL_`).
- `slim` in `kids.js` must never touch the basic shapes (BALL, CUBE and so on): everything made later is cut from them. Test: `tests/shapes.py`.
- The town hall is only in Captain Bob's own city.
- New sounds are in `newsfx.txt`. A sound name that is not in the table is silent and does not complain.
- `tests/mtx.py`: every character's hit and power in every part of the planet (`MODE=area`) and against everybody else (`MODE=who`).
- `tests/seat2.py` presses every button that sits you down and takes pictures; `tests/boom.py` is the first minute of a level, whole screen, as somebody who has never played.
- `tests/pwr.py` mashes every player's power and hit in nine awkward places, in a car, and while switching; `tests/allp.py` takes a picture of every player's power (WHAT=pow) or hit (WHAT=hit); `tests/dashq.py` is for the ones who dash.

## Picking somebody, and getting out of things

- There is one picker: `pickWho(title, list, done, {cur, x, low})` in `lvh.js`, styled by `pk.css`. Do not draw another one. The title is always "Who are you?".
- A story with a choice gives the pause menu `X.who = {L: () => list, cur: () => key, be: key => ...}`. The menu then shows "Be somebody else". To start a story over as somebody: `pkAgain(level, key)`, and read it at the start with `pkTake(level)`.
- Escape, or a tap beside a panel, closes what is on top (`topX` in `lvh.js`). It finds the closing button by `aria-label="Close"`, `aria-label="Not now"` or `data-esc`, so every panel needs one. With nothing open, Escape leaves the task (`quit()`), and after that it is the menu.
- The bookshelf from the pause menu keeps your story behind it, and Back goes back to it.
- `tests/whoq.py` goes through every picker, `tests/escq.py` opens panels and closes them, and `tests/cri.py` lets the game play itself as one person and writes down every moment with no way out.

## The arena (`lvarena.js`)

Three things in Free Play that are not anybody's power: the snow cone for the snake (three pieces, and the syrup picks the weather), the button with legs, and the valve that floods the town.

- The button is an ordinary person in `N` with the key `q_btn`, so every power that works on people works on it. Being hit, hooked or grabbed counts as being pressed.
- `wetF(x, y, z)` is the water including the flood. `wetAt` is only the water that is always there; use that one to choose where to put things.
- Anything moved around in `own` is hidden when it is far away. Set `userData.nc = 1` on things that have to be seen from far.
- `tests/arall.py` has every character do all three on foot, with the keys, and takes pictures. Run it after changing any of this, or after adding a character.

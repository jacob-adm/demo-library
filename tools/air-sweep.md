# air-sweep

Lists the aircraft near a point right now, as one command or MCP tool an agent can call.

Install and full documentation: https://github.com/jacob-adm/air-sweep

## Demos

air-sweep can tell you where the planes overhead come from. It adds the route a public database lists for each callsign. As JSON it answers which ones are listed for Atlanta. A listed route can be out of date.

**What it shows:** Terminal recording with live data near Atlanta airport. air-sweep --airborne --radius 40 --limit 6 33.64 -84.43 lists six aircraft with callsign, km, bearing, feet, knots, type and route, and no route yet. The same command with --routes 6 adds routes such as JFK-ATL for JBU419. Some low aircraft are listed for other cities, so do not take a listed route as certain. Then air-sweep --json --airborne --radius 60 --limit 40 --routes 20 33.64 -84.43 `>` sky.json saves the sweep, and jq -r '.aircraft[] `|` select(.route.to.iata == "ATL") `|` [.callsign, .route.from.name, `"\(.distance_km)` km away"] `|` @tsv' sky.json prints four flights, from John F Kennedy, Palm Beach, Incheon and Newark. No key and no account. Install with pip install git+https://github.com/jacob-adm/air-sweep.

**The terminal session in the clip:**

```console
evening $ air-sweep --airborne --radius 40 --limit 6 33.64 -84.43
DAL678	0.9	NW 325	1625	163	B752	-
EDV5282	1.9	W 249	2100	150	CRJ9	-
DAL1053	2.8	E 108	1275	129	A321	-
JBU419	3.6	E 73	1275	130	BCS3	-
UAL2733	7.9	N 339	36000	375	B738	-
DAL1002	8.2	E 96	2250	126	B738	-
evening $ air-sweep --airborne --radius 40 --limit 6 --routes 6 33.64 -84.43
DAL678	1.3	NW 306	2000	161	B752	LAX-JFK
EDV5282	2.4	W 251	2375	149	CRJ9	MDW-DTW
DAL1053	2.5	E 111	1200	129	A321	DEN-CVG
JBU419	3.2	E 71	1200	132	BCS3	JFK-ATL
UAL2733	6.8	N 338	36000	375	B738	VCV-SFO
DAL1002	7.8	E 97	2200	127	B738	ATL-ELP
evening $ air-sweep --json --airborne --radius 60 --limit 40 --routes 20 33.64 -84.43 > sky.json
evening $ jq -r '.aircraft[] | select(.route.to.iata == "ATL") | [.callsign, .route.from.name, "\(.distance_km) km away"] | @tsv' sky.json
JBU419	John F Kennedy International Airport	2.5 km away
DAL1173	Palm Beach International Airport	13.4 km away
DAL26	Incheon International Airport	17.1 km away
DAL2123	Newark Liberty International Airport	25.3 km away
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iq4sz7fie2), 2026-12-25

---

air-sweep lets your AI assistant look at the sky. Ask what just flew over London Heathrow, or who lands next, and it looks up live positions before it answers. Here Claude also says which flights have no known route.

**What it shows:** Terminal recording. One line of setup connects air-sweep to Claude. Asked what just flew over Heathrow, it calls the tool and names an arriving Airbus and flights to Barbados and Mumbai. Asked who lands next, it names the same Airbus and says no route is listed.

**The terminal session in the clip:**

```console
demo $ cat sky.json
{"mcpServers": {"air-sweep": {"command": "air-sweep", "args": ["mcp"]}}}

demo $ sh ask.sh "What just flew over Heathrow, and where is it going?"
-> air_sweep {"lat": 51.47, "lon": -0.4543, "radius_km": 15, "airborne": true, "limit": 10,
"routes": 5}

Nearest at 18:35:05 UTC: SHT7Y, an A320 (G-EUYS), 4.5 km east at 450 ft, descending westbound
toward Heathrow; no route listed.
If you saw one climbing out: BAW255T, a British Airways 777-300ER (G-STBC), 8 km west at 2,325
ft, listed as Heathrow to Barbados (BGI).
Also climbing: VIR354, a Virgin Atlantic A350-1000, 9.5 km south at 3,650 ft, listed as Heathrow
to Mumbai (BOM).
None was directly overhead at that moment, and the routes come from a public database, so
they're unverified.

demo $ sh ask.sh "Which plane lands at Heathrow next, and from where?"
-> air_sweep {"lat": 51.4706, "lon": -0.4619, "radius_km": 40, "airborne": true, "limit": 50,
"routes": 20}

Next to land looks like SHT7Y, an Airbus A320 (G-EUYS), 3.9 km out at 250 ft and descending at
18:35:23 UTC. It has probably landed by now.
The tool returned no route for it, so I can't say where it came from.
Behind it is BAW31AT, a British Airways A321neo at 8.4 km and 1,025 ft, listed as coming from
Paris Charles de Gaulle.
The landing order is my inference from position and descent, and the listed route is unverified.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gqarzwcdz3), 2026-12-24

---

air-sweep can tell you when to look up. A few lines of shell pick the jumbo jets and A380s out of the live traffic near London. It runs once and exits, so cron can check for you. Swap in the coordinates of your own town.

**What it shows:** Terminal recording. A short shell script filters the output of air-sweep by aircraft type and lists three Boeing 747s within 250 km of London, with distance, direction and altitude.

**The terminal session in the clip:**

```console
demo $ cat lookup.sh
# Is a jumbo jet or an A380 near London right now?
air-sweep --airborne --radius 250 --limit 200 --routes 0 51.47 -0.45 |
while IFS="$(printf '\t')" read call km bearing feet knots type route; do
  case $type in A388|B74?) echo "LOOK UP  $call, a $type, $km km $bearing at $feet feet";; esac
done

demo $ sh lookup.sh
LOOK UP  UPS217, a B744, 112.2 km E 83 at 39000 feet
LOOK UP  AZG5789, a B748, 163.0 km N 340 at 35000 feet
LOOK UP  DLH403, a B748, 186.8 km W 283 at 37000 feet
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fe5emhndoh), 2026-12-24

---

devdrop put a running app on a phone and air-sweep put the phone on a plane. The GPS follows a real airliner near London. The app calls 3 seconds per km a personal record. A good way to find apps that believe bad GPS.

**What it shows:** Terminal recording beside an Android emulator. devdrop opens a made-up running app. A short script reads an airliner position from air-sweep every few seconds and sets it as the phone GPS. The app shows 4.45 km, a best pace of 3 seconds per km and New personal record.

**The terminal session in the clip:**

```console
demo $ devdrop install runner.apk --to android-15 --launch
ok       emulator-5582 android-15  launch  (0.3s)
1 ok, 0 skipped, 0 failed

demo $ python3 follow.py emulator-5582
following AFR003 B77W 522 knots
  phone is now at 50.9664 -1.2602
  phone is now at 50.9644 -1.2537
  phone is now at 50.9620 -1.2461
  phone is now at 50.9594 -1.2376
  phone is now at 50.9571 -1.2304
  phone is now at 50.9551 -1.2239
  phone is now at 50.9528 -1.2164
  phone is now at 50.9507 -1.2098
  phone is now at 50.9487 -1.2033
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fdkyvcqj2x), 2026-12-24

## Releases

- 2026-12-23: [v0.1.0](https://github.com/jacob-adm/air-sweep/releases/tag/v0.1.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5egpxnvtnh2)

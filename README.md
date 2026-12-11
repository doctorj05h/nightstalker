# nightstalker
Githubbing Nightstalker

Mudlet scripts for Starmourn, exported as Mudlet XML packages:

- `nightstalker_triggers.xml`
- `nightstalker_aliases.xml`
- `nightstalker_keybinds.xml`
- `nightstalker_scripts.xml`
- `nightstalker_timers.xml`
- `nightstalker_travel.xml` (optional, needs the Mudlet Mapper)

To install, import each file in Mudlet via the Package Manager (or drag it into the Mudlet window).

## Space HUD (in `nightstalker_scripts.xml`, `nightstalker_triggers.xml`, `nightstalker_aliases.xml`)

A full-screen space layout that replaces the ground layout while you fly. Type `nsui` in game for its commands.

- **Switching.** It comes up when the ship launches from a station, and the ground layout comes back when you dock. Your ground windows are put back exactly as they were. `nsui space` / `nsui ground` switch by hand; `nsui auto off` stops the automatic switch. If you log in mid-flight, the first space prompt brings it up.
- **Sizing.** Every panel is a % of the Mudlet window and the text size follows the window width, so it fits any screen. `nsui font 1.2` (or `+` / `-`) makes the text bigger or smaller.
- **Layout.** Radar top left, with Chat and Crew Status under it. The game output sits top centre, your Map window (switched to its Space tab) under it, and the target / ship status card at the bottom. Helm and Actions are on the right. In space the map's font is sized to fit its box. Docking puts the Map window back on its previous tab at font 9.
- **Vitals strip.** Hull, shield and capacitor bars from GMCP, speed and max-speed setting, heading, zone and coordinates from the space prompt, and COMBAT / TGT badges. When a trick is refused for lack of charge, a red marker shows the charge it needs.
- **Radar.** Plots your last `ship beacon` scan around your ship, using each object's coordinates from the beacon list and your position from the prompt. It also shows stations in your zone and your autopilot destination. Hover for details. Click a ship to target it, an asteroid to put `ship tether <id>` on the command line, anything else to put a `ship travel to` order there. Click the title bar to show your Beacon window on top instead. `nsui range 40` fixes the range (`auto` by default). The HUD never runs `ship beacon` by itself, since it costs balance.
- **Helm.** The 8 heading buttons (`ship turn <dir>`, change with `nsui turn`), halt, and thrust 100 / 50 / 25%. The button for your current heading is lit.
- **Actions.** Tabs for FLIGHT (the six tricks, beacon, path scan, maxspeed, dock, gatewarp), MINING, COMBAT (target, fire, autofire, countermeasures, scan, the four shield sides, repair), UTILITY (ship details screens, starchart, restart) and TRAVEL. TRAVEL has a STATIONS | GATES | PIRATES switch: STATIONS lists the stations from `stations`, nearest zone first; GATES lists the voidgates from `voidgate list`, nearest first (click one to put `ship gatewarp <gate>` on the command line), with NEAREST GATE to fly to the closest one, and `voidgate nearest <place>` lights up the gate to use; PIRATES lists the refineries and factories from `station pirate refineries` (capture it while docked, read it in space), nearest first, with how many zones away each is and the voidgate closest to it. Click a type to show only that type (or `nsui pirates diamene`), and click a location to put `ship travel to <zone>` on the command line (change it with `nsui piratecmd`). Trick buttons grey out while on cooldown and flash red when the capacitor is too low; they track tricks sent from keybinds and aliases too.
- **Target card.** Pending, locking and locked states, damage taken, and weapon readiness and ammo. With no target it shows ship status instead: component health, backfiring warnings (with a RESTART button) and shield sides.
- Zone distances use the starchart grid from the Starmourn Starcharts sheet: numbered zones like `RS-5154` carry their square in the name, and the named zones are built in.
- Settings and the station list are saved to `nightstalker_spacehud.lua` in your profile folder.
- **To do:** the line for your ship being destroyed isn't known yet. Put it in the disabled `ship destroyed` trigger in the `space hud` trigger group and switch it on.

## Nightstalker Travel (`nightstalker_travel.xml`)

An add-on for the Mudlet Mapper. Install the mapper first, then this package. Type `ntr` in game for help.

- **Travel weights.** Choose how much the pathfinder favours each kind of travel. By default void gates (`gatewarp transfer`) cost 100 and station transfers and takeoffs cost 200, so routes use gates when they help. The crowdmap's own value for gates is 600. Change these with `ntr weight gatewarp 50`, or add your own kind with `ntr match NAME TEXT`.
- **Exit learning.** When a command such as `enter shuttle` or `enter nanites` moves you to another room, it offers to add that as a special exit. Slow trips (shuttles) get a walk delay so the mapper doesn't resend the command mid-flight. If a known exit takes you somewhere new, it offers to update it. Use `ntr learn auto` to skip the question.
- **Transit rooms.** Shuttle cabins you pass through mid-trip (such as "Inside a luxury transport shuttle") are registered as mapper ferry rooms, so speedwalks don't go "off the path". Learning skips them and links the departure room to where you actually land. Unknown no-exit rooms reached mid-trip are added automatically. See `ntr transit`.
- **Game speedwalks.** Moves made by the game's own `PATH TRACK` are learned too.
- **Movement abilities.** `dash w` and similar (sprint, run, swim, `lead caravan` …) are normal movement and are never learned. Manage the list with `ntr moves` / `ntr move add VERB`.
- **Broken exits.** If a speedwalk keeps sending the same special exit without moving (4 tries by default, `ntr faillimit N`), or the game refuses it ("not a valid destination for this voidgate"), the exit is dealt with and the walk re-routes. A learned exit is deleted; a crowdmap exit is locked on your map (`ntr blocked` / `ntr unblock #`).
- **Map backup.** Every special exit your map has ever had is kept in `nightstalker_travel_mapbackup.lua`. If a new map download drops one, it's put back on your map (`ntr restored` to review). A new map that *changes* an exit wins. Restored exits that turn out broken are removed for good. `ntr backup on|off|now`.
- **Hints.** Points out unmapped exits from the room's "You see exits leading ..." line.

Changes are local only (never sent to the crowdmap) and saved to `nightstalker_travel.lua` in your profile folder. They're re-applied whenever the map is reloaded or updated.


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

## Nightstalker Travel (`nightstalker_travel.xml`)

An add-on for the Mudlet Mapper. Install the mapper first, then this package. Type `ntr` in game for help.

- **Travel weights.** Choose how much the pathfinder favours each kind of travel. By default void gates (`gatewarp transfer`) cost 100 and station transfers and takeoffs cost 200, so routes use gates when they help. The crowdmap's own value for gates is 600. Change these with `ntr weight gatewarp 50`, or add your own kind with `ntr match NAME TEXT`.
- **Exit learning.** When a command such as `enter shuttle` or `enter nanites` moves you to another room, it offers to add that as a special exit. Slow trips (shuttles) get a walk delay so the mapper doesn't resend the command mid-flight. If a known exit takes you somewhere new, it offers to update it. Use `ntr learn auto` to skip the question.
- **Transit rooms.** Shuttle cabins you pass through mid-trip (such as "Inside a luxury transport shuttle") are registered as mapper ferry rooms, so speedwalks don't go "off the path". Learning skips them and links the departure room to where you actually land. Unknown no-exit rooms reached mid-trip are added automatically. See `ntr transit`.
- **Game speedwalks.** Moves made by the game's own `PATH TRACK` are learned too.
- **Movement abilities.** `dash w` and similar (sprint, run, swim, `lead caravan` …) are normal movement and are never learned. Manage the list with `ntr moves` / `ntr move add VERB`.
- **Broken exits.** If a speedwalk keeps sending the same special exit without moving (4 tries by default, `ntr faillimit N`), or the game refuses it ("not a valid destination for this voidgate"), the exit is dealt with and the walk re-routes. A learned exit is deleted; a crowdmap exit is locked on your map (`ntr blocked` / `ntr unblock #`).
- **Hints.** Points out unmapped exits from the room's "You see exits leading ..." line.

Changes are local only (never sent to the crowdmap) and saved to `nightstalker_travel.lua` in your profile folder. They're re-applied whenever the map is reloaded or updated.


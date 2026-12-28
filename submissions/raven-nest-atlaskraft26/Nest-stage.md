# River Pine | Raven prologue • design v1

Atlas · owner Nick · Wildborn guild · Slack jobs 1 and 2 · issue numbers pending

**First lesson.** A parent lands with a beetle. The shy sibling gives a soft peep. On the next visit the bold chick shouts. The player learns how much noise a meal is worth.

## Space and pacing

Start as the front chick in a lined stick cup 11 m up an 18 m lodgepole pine. The river bend is always visible through the open side. Frame both siblings, the landing fork and the sky above it. Orbit within ±70° yaw and −10° to +45° pitch around the chick, fade intervening needles and recenter on request. Lock feet to three cup slots until launch. The eggs belong to the earlier clutch and appear only in the opening dissolve.

| Active time | What changes |
| --- | --- |
| 0–30 s | Egg cracks, player gains look control immediately. Parent circles at 6 s. Show the soft call prompt at 10 s. First delivery resolves at 16 s. |
| 30–120 s | First wing exercise. The bold chick demonstrates one loud call. Show the cost on the food bar. |
| 2–5 min | A harmless hawk pass teaches hiding. At 25% growth reveal feather shafts. At 40 flight strength show the nearest landing fork. |
| 5–10 min | Alternate meals and practice. At 60% growth show contour feathers. At 80 strength a parent demonstrates the route. |
| 10–15 min | Both meters fill. Player chooses when to hop out, then makes a short assisted flight toward the river. |

Timings indicate targets. Use thresholds for appearance, progression and launch. A later juvenile mesh or feather layer is needed for the growth changes. Keep the cup footprint fixed. Cold never changes hunger.

## Controls and feedback

| Action | Keyboard / mouse | Gamepad | Behavior |
| --- | --- | --- | --- |
| Look / recenter | Mouse / middle click | Right stick / R3 | Camera only in the cup |
| Beg | E | X (west) | Release before 0.6 s for soft. At 0.6 s issue one loud call instead. Require release, then 1 s cooldown. |
| Hide | Hold Ctrl | Hold B (east) | Cancel calling or practice immediately. Tuck in 0.3 s. Hold Duck at peak until released. |
| Train / hop / lift | Space | A (south) | Context prompt shows exactly which action will fire. Require fresh input on each transition. |
| Aim after launch | WASD | Left stick | Steer within the river corridor |
| Pause | Esc | Menu | Freeze all clocks and input buffers. |

Offer remapping, toggle duck, separate loud-call binding and hold-to-practice. Caption wingbeats, calls and danger with directional arrows. Pair color changes with icons and numbers. Threat cues override tutorial text. On unpause give a 1 s frozen orientation beat.

## Meals, siblings and growth

Use active seconds. Food is fullness, with 0 starving and 100 full. Start all three at 65. Each loses 0.42/s plus effort. Clamp all meters to 0–100. Keep fractional values. Each accepted portion restores 26. Flash the empty crop below 20. At zero stop growth and start a 30 s starvation countdown. Any food cancels it.

Two parents alternate, approaching from the river and forest. Each brings two portions every 80 s, offset by 40 s. For visit n starting at zero, accept calls during [10 + 40n, 16 + 40n). At the end of the window resolve both portions, then depart after 2 s. Calls outside the window still make noise. Count only the highest bid per chick. Duck clears a bid. A hawk interrupts an open visit, preserving bids and reopening a full 6 s window at all-clear. Shift subsequent visits by the delay. A visit due during danger waits until clear.

* Offer one portion per distinct bidder, highest first. Score = 100 − fullness + 20 soft or + 50 loud. Prioritize any bidder below 20 over ordinary bids. Break ties by longest since fed, then player, bold, shy. Reserve the first slot for the player's first successful bid and for any player who lost the previous contested bid. Silence never earns a portion. Carry surplus away.
* Bold begs at window second 1 if below 85, loudly on visit 2 (one-based) or below 30. Shy begs softly at second 3 if below 90. Both duck 0.6 s after alarm. Simulate their food independently. An offscreen parent tops a sibling up to 26 at zero to preserve both tutorial partners. Only player calls build hawk risk.
* Growth starts at 0. Each second add 0.140 points at food ≥50, 0.085 at 20–49.999, 0.030 above zero but below 20. Once full it stays full. Apply meals, then practice cost, then growth, then drain. Count the second food hits zero toward starvation. Death takes priority over launch.

## Flight strength is the tutorial

Start at 0. At 30 s show three feather ticks inside the bar. Tap once to start, then twice 0.6 s apart with ±0.22 s tolerance. A moving highlight, pulse and optional controller vibration mark each beat. Hold mode supplies the next two beats automatically. Each beat plays one Flap cycle. A missed beat resets the pattern after 1 s with no cost. Duck cancels the pattern. Require food ≥25 throughout. On success spend 4 food, add 5 permanent strength and start a 25 s recovery sweep. No input can skip recovery. At 100 stop charging.

At 5 show the recovery sweep, at 25 fade instructions after two consecutive successes, at 40 label the first perch, at 80 preview the path and at 100 replace the ticks with a wing icon. Restore the timing guide after two misses. If either bar lags for 60 s, label its next action. Never consume a buffered practice tap as a launch.

## Hawk

Noise starts at zero. Soft calls add zero, loud calls add 40 immediately. Drain 2/s, floor zero. At 100 queue one pass, clear noise and suppress accumulation through 75 s after all-clear. During the first 120 s cap noise at 80. At 120 s run a guaranteed harmless rehearsal with a parent driving the hawk off. Reset noise and use the same cooldown. No random lethal encounters.

At alarm t=0 cast a moving shadow, show a hawk silhouette and play the parent's double croak. At +3 s check fully tucked, then require continuous cover through +5 s inclusive. Any exposure in that interval on a real pass is fatal. At +6 s sound two soft clicks and display Clear. Disable begging and training during danger. The rehearsal displays a corrective cue on exposure. A pending pass wins over a launch request.

## First flight and failure

Require growth and strength both at 100, food above zero, no danger and no active feed. Show “Hop to the fork”. Keep feeding until the player opts in. On first press clear bids, suspend hunger and threats and blend the camera behind the chick over 0.6 s. At +0.6 s hop to A in a 0.65 s arc with 0.22 m clearance above the higher endpoint. Wait for a fresh press at A and B, using the same arc to B then C. After 8 s idle a parent lands ahead and the prompt pulses. Missing an input leaves the chick perched. Invalid landing geometry returns it to the previous anchor without taking progress.

From C hold lift 0.8 s to spread wings, then transition to a 4 s assisted glide toward the bend. Releasing early resets the windup. Target a clear landing rock 8 m ahead and 2 m lower, chosen by level design. Limit lateral steering to ±1 m. Three flap cues at 1, 2 and 3 s add 0.2 m lift each, blending back to the rock in the final second. Missed cues use automatic lift. Sweep the route before launch. If blocked, keep the bird on C with retry available. On landing emit RavenFledged once, save the juvenile checkpoint and resume food drain. This is still the raven, with its adult achievement ahead.

On starvation or strike, stop input, show the cause and one tip for 3 s, then restart as the same raven in the cup. Clear growth, strength, noise, bids, timers, poses, queued actions and route progress. Reset both siblings and parents. No species unlock. Save on clean exit including cooldowns and food. Resume an interrupted hawk at its warning, an interrupted exercise at rest and a hop at the last stable perch. Never duplicate a meal on reload.

## Acceptance checks for the game team

| Set up and action | Expected |
| --- | --- |
| Spawn and wait | Two siblings, two alternating parents. Visits settle at 16, 56 and 96 s. Without player input death at 184 s. |
| Release at 0.59 s, then hold another call for 2 s | One soft and one loud. Only the strongest bid counts. One loud noise increment. |
| Three eligible bids with a prior loss | Player receives one portion. Exactly one sibling receives the other. |
| Test food at 50, 20, 1, 0 | Growth increments 0.140, 0.085, 0.030, 0. Food 99 plus a portion clamps to 100 before drain. |
| Train at 24 food, miss a beat, then complete at 60 | First two attempts cost zero. Last adds 5 strength and costs 4 before drain. Recovery blocks repeat. |
| After 195 s call loudly at 200, 202, 204 s | Noise before trigger reaches 112. One alarm. Duck by 206.6 and hold through 209 to live. Release at 208 to die. |
| Ignore the 120 s warning | Rehearsal never kills. Siblings hide and the next visit still occurs. |
| Test growth/strength at 99/100, 100/99, 100/100 | Only last pair offers hop when safe. No automatic launch. |
| Interrupt at B, reload, finish all hops, miss lift cues | Resume on B. Reach rock safely. Exactly one completion event and no species change. |
| Die with both meters nearly full | Restart at 65 food and zero progress. No inherited hawk or pending food. |

**Pacing evidence.** Run `python3 pace.py` for a deterministic meter check. First exercise completes at second 30 in the simplified model. Regular 35 s practice reaches readiness at 11:55, skipping visits 3, 6 and 9 gives 13:30, and 43 s practice gives 14:08. Add roughly 10 s for prompt responses and flight. The script assumes successful bids except specified misses and excludes AI, interruptions and movement. In a first-time playtest log first feed, first hide, each meter cap, deaths and rock landing. Target at least 8 of 10 uninterrupted first lives landing between 10 and 15 minutes.

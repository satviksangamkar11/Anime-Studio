ROUND 2 - MiniMax H3 dance-cloning prompt (after your round-1 changes)
Your round-1 changes are applied as below. Please check the new prompt (web search allowed) and answer: are your items fixed? any NEW concrete problem that would make the dance copy less exact or the identity less stable? Use: section | current text | replace with | why (source URL). End with one line: VERDICT: GO or VERDICT: CHANGE (n items).
APPLIED (ChatGPT + Gemini round 1):
- Motion fields listed and bound to <Video 1> inside <Subject 1> (official pattern "whose ... motion comes from <Video 1>"); appearance only from the 3 pictures; "three pictures of the same single person".
- Style opening moved BEFORE [Shot 1] (official ref-en 5.2).
- Camera: "holds a static shot that matches the viewpoint, subject scale, screen position and full-body framing of <Video 1>" ("Static Shot" is the official camera term in base-en).
- Opening pose of the dancer, original speed, same left and right limbs, directions, durations, transitions, pauses, same order; final pose held after 14.7 s.
- Hands: finger shapes, palm directions, wrist rotations and hand paths of <Video 1>, five separate fingers.
- Soundscape ban line removed (model audio is discarded anyway).
- <Video 1> line now says choreography, timing and framing only; dancer's appearance, clothing, background replaced.
NOT APPLIED (with reason, please judge):
- Gemini "remove the <Video 1> line from subject_definitions and retention_analysis": the official ref-en section 1 says subject_definitions covers "a person, an environment, a source video's structure, or an audio track", and its retention example has a video-structure entry "<Video 1> (cut and pacing structure): weak_reference - ...". So the line stays, as a structure entry.
- Negative lists ("no zoom, pan, tilt, no mirroring, no improvisation"): replaced by positive locks (static shot matching <Video 1>; same left and right limbs; same order) because named negatives can be drawn.
- Gemini "drop the counts": kept one short count ("five separate fingers on each hand") as ChatGPT also asked.
=== NEW PROMPT (v5) ===
subject_definitions:
<Subject 1> is Mahakaal Bhairava, whose appearance comes only from <Picture 1> (full body, costume and proportions), <Picture 2> (exact face, beard, forehead markings and skin texture) and <Picture 3> (three-quarter body and costume consistency during turns), three pictures of the same single person, and whose choreography, body orientation, joint paths, hand and finger gestures, foot placement, weight shifts, ground contacts and movement timing come only from <Video 1>. He has deep espresso-brown skin with uneven matte grey ash, a white three-line tripundra with a vertical third-eye mark in its centre, long black hair with a top-knot tied by rudraksha beads, one silver crescent moon at the left side of the top-knot, gold hoop earrings, one black cobra coiled around his neck with its hood raised beside his right shoulder, rudraksha strings and armbands, a knee-length garland of skulls, a crimson dhoti with a tiger-skin wrap, rudraksha anklets, two bare empty hands and bare feet.
<Subject 2> is the cosmic setting from <Picture 1> and <Picture 3>: a dark reflective cosmic ocean that is flat and still like a mirror, distant spiral galaxies, indigo and gold nebulae, and one large eclipse ring behind him.
<Video 1> is the source of the dance choreography, the movement timing and the fixed full-body vertical framing only; the original dancer's appearance, clothing and background are replaced by <Subject 1> and <Subject 2>.
summary:
[reference generation] One continuous 15-second photorealistic vertical shot in which <Subject 1> performs the exact dance from <Video 1> inside <Subject 2>, keeping his identity, ornaments and costume from <Picture 1>, <Picture 2> and <Picture 3>.
retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the same face, beard, tripundra, third-eye mark, crescent moon, neck cobra, skull garland, crimson and tiger-skin dhoti and ash texture in every frame, performing every move, hand gesture and finger shape of <Video 1> in the same order and timing.
<Subject 2> (appears in [Shot 1]): fully_preserved - the same flat reflective cosmic ocean, galaxies, nebulae and eclipse ring in every frame.
<Video 1> (choreography, timing and framing structure): fully_preserved - the choreography, the timing of every move and the static full-body vertical framing; the original dancer, wardrobe and background are replaced.
detailed_description:
The target video is photorealistic live-action footage in one continuous 15-second 9:16 take, with deep indigo and silver cosmic colours.
[Shot 1] The camera holds a static shot that matches the viewpoint, subject scale, screen position and full-body framing of <Video 1>, keeping <Subject 1>'s raised hands and both bare feet inside the frame for the whole take. <Subject 1> is the only figure in the video, standing in <Subject 2>, and keeps the same face, beard, forehead markings, crescent moon, neck cobra, skull garland and dhoti in every frame.
From the first frame <Subject 1> starts in the opening pose of the dancer in <Video 1> and performs the complete choreography at its original speed: chest-level hand gestures, a controlled squat, kneeling transitions, sweeping arm movements, a skyward reach, a standing rise, a pivot turn and a final raised-leg balance. He uses the same left and right limbs as the dancer, with the same movement directions, gesture durations, transitions and pauses, in the same order. After 14.7 seconds he holds the final balanced pose of <Video 1> still to the end of the take, fully visible.
His hands match the visible finger shapes, palm directions, wrist rotations and hand paths of <Video 1>, gesture for gesture, with five separate fingers on each hand. Both hands stay bare and empty for the whole dance.
His hair, the crimson and tiger-skin dhoti, the cobra and the skull garland move with restrained, physically coherent secondary motion and stay clear of his face and hands. The cobra stays coiled around his neck with its hood beside his right shoulder, the crescent moon stays at the left side of his top-knot, and the skull garland keeps its length and order on his chest.
The cosmic ocean is a firm, flat, mirror-like floor under him. Small silver ripples spread on the water surface only from the points where a foot or a knee meets it, and his reflection on the water follows every movement.
The eclipse ring stays fixed in the sky behind him. Distant galaxies, nebulae and slow cosmic dust add depth far behind him and stay behind his body. Cool silver-gold light from the eclipse falls across the set from behind, and soft even light fills the space in front of him, keeping the whole scene clearly readable from the first frame to the last.
The setting is the ancient Puranic cosmos only: open sky, water and stars.
overall_soundscape:
A low, steady cosmic hum with soft water lapping under each step.
non_diegetic_music:
N/A
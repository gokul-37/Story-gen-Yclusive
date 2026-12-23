"""Build the original, text-only Yclusive children's comic story dataset."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
from story_expansions import CONTENT

# Each premise supplies a distinct cast, setting, problem, and resolution. The
# panel builder turns these beats into a complete four-page comic script.
STORIES = [
    # age 3-5 | Good Habits
    ("HAB-01", "Milo's Morning Map", "Milo|Nia", "Milo's sunny bedroom", "Milo wants to get dressed before the little bird outside finishes its song.", "His socks, shirt, and shoes are scattered like a tiny storm.", "Nia shows him a three-picture morning map: dress, wash, pack.", "Milo finds one sock under a book and the other on his teddy.", "He follows each picture, then helps Nia make a map for tomorrow.", "A small routine can make a busy morning calm."),
    ("HAB-02", "The Bubble Bridge", "Tess|Grandpa", "the bathroom before breakfast", "Tess is eager to join the bubbles floating in her bath.", "She reaches for a toy before washing her hands after feeding the garden rabbit.", "Grandpa asks her to remember what her hands touched.", "Tess notices a smudge of carrot on one finger and pauses.", "She washes with soap, rinses, dries, and then sails a toy boat.", "Clean hands help keep playtime healthy."),
    ("HAB-03", "The Quiet Toothbrush Band", "Arun|Pip", "a small bathroom at bedtime", "Arun and his plush penguin Pip are ready for their bedtime concert.", "Arun wants to sing so loudly that he forgets to brush his teeth.", "Pip's pretend drumbeat reminds him of the bedtime steps.", "The toothpaste cap rolls away and the song nearly turns into a grumble.", "Arun finds the cap, brushes every tooth, and sings a softer finish.", "Taking care of yourself can be part of a happy routine."),
    # age 3-5 | Animals & Pets
    ("PET-01", "Puddle's Umbrella", "Lena|Puddle", "a little garden after a rain", "Lena wants to help her puppy Puddle explore the garden.", "Puddle is nervous when raindrops plip from the tall leaves.", "Lena brings a small umbrella and lets Puddle sniff it first.", "A gust flips the umbrella inside out, making Puddle bark in surprise.", "Lena holds it low, and Puddle takes careful steps beside her.", "Patience helps a pet feel safe."),
    ("PET-02", "A Home for Button", "Ollie|Button", "Ollie's warm kitchen", "Ollie finds a tiny snail named Button near the doorstep.", "Button has no leafy place to hide from the hot afternoon sun.", "Ollie asks his aunt how to make a safe temporary shelter.", "The first box is too dry, and Button curls tightly into its shell.", "They add damp leaves and return Button to the shady garden bed.", "Gentle care means learning what a small animal needs."),
    ("PET-03", "The Cat Who Chose the Box", "Zara|Mittens", "a living room full of moving boxes", "Zara hopes her cat Mittens will play with a shiny new toy.", "Mittens hides when the boxes and unfamiliar noises fill the room.", "Zara makes one quiet corner with a blanket, water, and a familiar box.", "The toy bell rings too loudly, and Mittens darts away again.", "Zara puts the toy aside and waits; Mittens peeks out when ready.", "Respecting an animal's comfort is a kind way to care."),
    # age 3-5 | Kindness
    ("KIN-01", "The Red Crayon Share", "Mae|Ben", "a preschool art table", "Mae is drawing a bright red kite with Ben beside her.", "Ben's red crayon has snapped, and he cannot finish his picture.", "Mae offers to share hers and suggests taking turns coloring.", "They both reach at once and the crayon rolls under the table.", "Mae and Ben retrieve it together and make one big kite picture.", "Sharing and taking turns make room for everyone's ideas."),
    ("KIN-02", "A Seat for Sol", "Ivy|Sol", "a busy bus stop", "Ivy waits for the bus with her grandmother and a paper crown.", "Sol arrives carrying a heavy basket and finds every seat taken.", "Ivy notices and offers the dry end of the bench.", "A breeze blows her crown away just as Sol sits down.", "Sol catches the crown, and they wait together with a smile.", "Noticing someone else's need can begin a friendship."),
    ("KIN-03", "The Tower Together", "Rafi|June", "a classroom block corner", "Rafi is building the tallest block tower he can imagine.", "June wants to join, but Rafi worries she will knock it down.", "Rafi gives June the job of choosing a wide, steady base.", "The tower wobbles when they stack too many blocks on one side.", "They rebuild with shared turns and a strong base.", "Including others can make a good idea even better."),
    # age 5-7 | Friendship
    ("FRI-01", "The Kite with Two Tails", "Lila|Dev", "a windy hill above Maple Park", "Lila and Dev bring a kite to the hill for their first flying day.", "They disagree about whether the kite needs one tail or two.", "They test both ideas and listen to what the kite does in the wind.", "The kite dives when each friend pulls the string a different way.", "They coordinate their turns and add a light second tail.", "Friends can solve disagreements by listening and trying ideas together."),
    ("FRI-02", "The Clubhouse Welcome", "Niko|Asha", "a treehouse beside a schoolyard", "Niko and Asha paint a sign for their secret clubhouse.", "New classmate Bea watches from below but is too shy to ask to join.", "Asha suggests making an invitation that tells Bea what the club is for.", "Their first note lands in a puddle before Bea can read it.", "They climb down, invite Bea face to face, and make room for her book ideas.", "A welcoming friend makes belonging easier."),
    ("FRI-03", "The Missing Marble", "Theo|Mina", "a playground marble ring", "Theo and Mina are playing a careful game of marbles.", "Theo's favorite blue marble rolls away while Mina is taking her turn.", "Mina pauses the game and helps Theo search instead of rushing ahead.", "They find three round pebbles, but none is the blue marble.", "A younger child returns the marble, and the friends restart the game with new rules.", "Friendship matters more than winning a turn."),
    # age 5-7 | Honesty
    ("HON-01", "The Painty Paw Print", "Eli|Ms. Noor", "an art room with a paper mural", "Eli helps paint a garden mural for the classroom wall.", "A painty sleeve leaves a bright mark across the finished paper.", "Eli takes a breath and tells Ms. Noor what happened.", "He is afraid the class will think he ruined everyone's hard work.", "The class turns the mark into a butterfly path and Eli helps repair the edge.", "Telling the truth lets people fix a mistake together."),
    ("HON-02", "One Cookie Left", "Pia|Rohan", "a kitchen after a family picnic", "Pia and Rohan return to the kitchen after a picnic.", "Pia has eaten the last cookie that was meant for their shared snack.", "She decides to tell Rohan before making an excuse.", "Rohan looks disappointed, and Pia worries honesty has made things worse.", "Pia apologizes and helps bake a new batch they can both share.", "Honesty and a sincere apology can rebuild trust."),
    ("HON-03", "The Library Book in the Rain", "Sam|Librarian Jo", "the path between school and the library", "Sam carries a library book home beneath a cloudy sky.", "A sudden shower splashes the cover and curls a few pages.", "Sam brings the book back and explains exactly what happened.", "He fears he will never be allowed to borrow another book.", "Librarian Jo shows him how to dry it safely and makes a care plan with him.", "Being truthful helps others respond fairly and kindly."),
    # age 5-7 | Faith
    ("FAI-01", "The Lantern at the Window", "Amira|Grandma", "a neighborhood preparing for a festival", "Amira helps her grandmother hang a lantern in the window.", "A storm clouds the evening, and Amira worries the celebration is lost.", "Grandma invites her to hold onto hope while they prepare a small indoor gathering.", "The lights flicker, and the lantern will not stay lit outside.", "Neighbors bring songs indoors, and the lantern glows safely by the window.", "Faith can give hope and courage when plans change."),
    ("FAI-02", "A Seed and a Promise", "Jonah|Pastor Lee", "a community garden in early spring", "Jonah plants a seed with his family and talks about what he hopes it becomes.", "Days pass, and the soil still looks empty.", "Pastor Lee reminds Jonah that faith and patience can grow together.", "Jonah nearly digs the seed up to check whether anything is happening.", "He waters gently and later discovers a green shoot reaching upward.", "Some good things need trust, care, and time."),
    ("FAI-03", "The Bridge of Quiet Prayers", "Noor|Auntie Salma", "a footbridge near a small village", "Noor crosses the bridge with her aunt on the way to visit a neighbor.", "Noor feels worried about speaking at the community gathering.", "Auntie Salma listens while Noor takes a quiet moment to pray and gather courage.", "At the gathering, Noor's voice catches when everyone turns to her.", "She begins with one honest sentence, and the group listens warmly.", "Faith can steady us as we take a brave next step."),
    # age 7-9 | Superhero
    ("SUP-01", "Captain Compass and the Crosswalk", "Mara|Timo", "the busy streets of Brightside", "Mara's homemade hero badge marks her first day as Captain Compass.", "A broken crossing signal leaves families unsure when to cross safely.", "Mara gathers observations and asks Timo to alert the crossing guard.", "Her cape catches on a fence, delaying her dramatic rescue plan.", "She helps the guard guide people to the safer corner while repairs are called in.", "A hero uses judgment, teamwork, and care for everyone's safety."),
    ("SUP-02", "The Echo Shield", "Jun|Echo", "a hillside town beneath a rocky ridge", "Jun discovers that his invention can turn echoes into a protective sound shield.", "A rockslide blocks the trail used by hikers returning from the ridge.", "Jun measures the loose stones and uses the shield to warn people away.", "The echo repeats the warning so loudly that nobody can hear the ranger's directions.", "Jun lowers the shield and helps the ranger guide hikers along a safe alternate path.", "Power is most useful when it is controlled and shared."),
    ("SUP-03", "The Night of a Thousand Kites", "Suri|Volt", "a rooftop festival in a city of rooftops", "Suri and her robot sidekick Volt patrol a festival of glowing kites.", "A gust tangles the kite lines above a crowded rooftop walkway.", "Suri maps the knots while Volt projects a calm signal to festival helpers.", "Volt's bright beam startles the crowd and pulls one line tighter.", "They dim the beam, clear the walkway, and let trained adults lower the kites.", "Helping safely can mean slowing down and asking for support."),
    # age 7-9 | Animal Adventures
    ("ANA-01", "The Otter's Moonlit Shortcut", "Rumi|Pax", "a winding river in a pine forest", "Rumi the young otter and Pax the heron set off to deliver a message upstream.", "The familiar river bend is flooded, hiding the stones they usually cross.", "Pax scouts from above while Rumi searches the bank for a gentler route.", "A floating branch spins between them and sweeps their message pouch away.", "They retrieve it from reeds and follow a wider, slower channel to the beaver lodge.", "Good adventures rely on different strengths and careful choices."),
    ("ANA-02", "Tala and the Mountain Bees", "Tala|Bram", "a meadow beneath a blue mountain", "Tala the young yak follows Bram the marmot to a field of wildflowers.", "The bee colony has gone quiet, and the meadow's flowers are fading.", "They look for water and observe where the bees last visited.", "A muddy shortcut collapses, so they must turn back and rethink their route.", "They uncover a blocked spring and call the valley keeper to clear it safely.", "Protecting wildlife begins with noticing and respecting its needs."),
    ("ANA-03", "The Foxes of Lantern Marsh", "Kito|Ena", "Lantern Marsh at the edge of a forest", "Fox siblings Kito and Ena carry a glowing reed lantern to their den.", "The marsh paths vanish in thick fog, and their younger cousin is missing.", "They mark each safe turn with soft calls and search together.", "A false glow from fireflies leads them toward deep water.", "Ena spots the cousin's pawprints on dry ground, and Kito calls the family home.", "Courage works best when it stays alert and cares for others."),
    # age 7-9 | Fantasy
    ("FAN-01", "The Library Door in the Oak", "Iris|Moss", "an old oak beside a village library", "Iris finds a tiny door in the oak and meets Moss, a book sprite.", "The tree's story leaves are fading because the village has stopped sharing tales.", "Iris asks children to bring one true or imagined story to the library.", "At first, nobody wants to read aloud, and the leaves remain pale.", "Iris starts with a funny story, and each voice adds color to the oak.", "Stories grow brighter when people share them."),
    ("FAN-02", "The Clockwork Dragon's Nap", "Oren|Tavi", "a mountain workshop above Cloudstep", "Oren and Tavi find a tiny clockwork dragon sleeping in their workshop.", "Its ticking tail has jammed, and the dragon cannot wake without frightening itself.", "They study the gears and ask the dragon what sound feels gentle.", "A heavy wrench makes the gears clank and the dragon curls tighter.", "Tavi hums a steady rhythm while Oren oils one small gear at a time.", "Patience and listening can solve problems that force cannot."),
    ("FAN-03", "The River That Forgot Its Name", "Lumi|Reed", "a magical valley of talking streams", "Lumi the mapmaker meets Reed, a river spirit who has forgotten its name.", "Without its name, the river's little tributaries are losing their way.", "Lumi follows old maps and asks valley creatures what they remember.", "Different creatures recall different names, and the river grows confused.", "Lumi combines their memories into a name that honors every bend and feeder stream.", "A community's memories can help restore what one voice cannot."),
    # age 9-11 | Science Fiction
    ("SCI-01", "Signal from the Green Moon", "Anika|Bo", "a research station on a moon of Jupiter", "Anika and Bo monitor a greenhouse beneath the station's ice dome.", "A repeating signal from a green-lit crater interrupts their seed-growth readings.", "They compare the pulse with the station map and send a small rover to listen.", "The rover's first recording is distorted by a loose antenna and misleading echoes.", "They reposition the antenna and discover the signal is ice shifting around a warm vent.", "Evidence and careful revision are stronger than a thrilling guess."),
    ("SCI-02", "The Library of Lost Satellites", "Mika|Sol", "a repair ship orbiting Earth", "Mika and Sol catalog silent satellites from their small repair ship.", "One old satellite wakes and drifts toward a weather-monitoring network.", "They calculate its path and try a gentle remote correction.", "A stale navigation file points the satellite toward the ship instead.", "Mika verifies the new coordinates while Sol relays a safe correction to mission control.", "Check your information and cooperate when the stakes are high."),
    ("SCI-03", "A Garden on Europa", "Leena|Rafi", "an under-ice habitat on Europa", "Leena and Rafi care for the habitat's first test garden.", "A sensor reports the water loop is losing heat, threatening the seedlings.", "They trace the readings and design a temporary insulated bypass.", "Their first material sample cracks in the cold, forcing a safer redesign.", "They install a flexible wrap, monitor the loop, and save most of the young plants.", "Resilient experiments learn from failure and protect what matters."),
    # age 9-11 | Historical Adventure
    ("HIS-01", "The Scribe's Hidden Route", "Nadiya|Tomas", "a busy port in 15th-century Venice", "Nadiya apprentices in a mapmaker's shop as ships prepare to leave port.", "A flood has blurred the harbor markings on a vital delivery map.", "She compares old records with the tide marks and asks a boat pilot for local knowledge.", "A rushed copy sends Tomas toward a shallow channel.", "Nadiya corrects the map and guides the delivery boat through the deeper route.", "Good records combine careful observation with local experience."),
    ("HIS-02", "The Bellmaker's Apprentice", "Ari|Master Vela", "a medieval town preparing for a winter festival", "Ari learns to shape bells in Master Vela's workshop.", "The town's warning bell cracks just before a heavy snowstorm.", "Ari studies the crack and proposes a smaller clear bell as a temporary signal.", "His first test note is too soft to carry over the market square.", "They move it to the tower and set a pattern the town can recognize.", "Ingenuity can help a community while a lasting repair is made."),
    ("HIS-03", "The Courtyard Cipher", "Farah|Yusuf", "a scholar's courtyard in Abbasid Baghdad", "Farah studies star charts with her cousin Yusuf in a courtyard observatory.", "A copied note hides the location of a missing astronomy text.", "They compare the cipher with the star positions recorded in the margin.", "One smudged symbol suggests the wrong shelf and costs them an evening.", "Farah checks the pattern against a second chart and finds the book in a dry cabinet.", "Patient scholarship and verification preserve knowledge."),
    # age 9-11 | Inspirational
    ("INS-01", "The Last Lap at Dawn", "Keira|Coach Mateo", "a neighborhood running track", "Keira trains before school for her first community race.", "She falls behind during practice and wonders if she belongs on the team.", "Coach Mateo helps her set a personal pacing goal instead of chasing others.", "Rain cancels two sessions, and Keira loses her rhythm.", "She adapts with indoor drills and finishes the race at her steady pace.", "Progress is measured by the effort and growth you can sustain."),
    ("INS-02", "A Thousand Small Notes", "Drew|Ms. Patel", "a school music room", "Drew wants to play a solo at the spring concert.", "The difficult piece sounds tangled, and Drew considers giving up.", "Ms. Patel helps divide it into short phrases and a daily practice plan.", "Drew misses a note at rehearsal and feels embarrassed in front of the band.", "Drew keeps practicing, then performs with confidence and recovers from one tiny slip.", "Steady practice builds skill, and mistakes do not erase progress."),
    ("INS-03", "The Bridge Builders' Club", "Maya|Ethan", "a town hall makerspace", "Maya and Ethan enter a youth design challenge with a model bridge.", "Their first bridge bends under the test weights.", "They study the failure and ask other teams how they brace their designs.", "A rushed rebuild uses too much material and tips sideways.", "They make a lighter triangular frame and explain every change to the judges.", "Curiosity, revision, and teamwork turn setbacks into learning."),
    # age 11-13 | Friendship
    ("F13-01", "The Playlist Between Us", "Rhea|Callum", "a school bus on a long field trip", "Rhea and Callum plan a shared playlist for their class trip.", "Their tastes clash, and each thinks the other is dismissing their music.", "They trade one song at a time and explain the memory behind each choice.", "A joke about a favorite band lands badly and silences the conversation.", "Callum apologizes, and they build a playlist that moves between both styles.", "Curiosity about a friend's reasons can repair a careless moment."),
    ("F13-02", "The Empty Seat at Lunch", "Jules|Amir", "a crowded middle-school cafeteria", "Jules and Amir have a familiar lunch table near the window.", "Their friend Rowan starts sitting alone after joining a new club.", "Jules and Amir ask Rowan how the new schedule feels instead of guessing.", "Their first invitation arrives during Rowan's club meeting and sounds like pressure.", "They agree on a different day and keep space open without demanding an answer.", "Respectful friendship makes room for changing interests and boundaries."),
    ("F13-03", "The Paper Crane Pact", "Sana|Leo", "a community center preparing for a fundraiser", "Sana and Leo fold paper cranes for a fundraiser display.", "A disagreement over the design turns their shared project into two competing halves.", "They list what each wants the display to say and find a shared theme.", "A spilled cup ruins a stack of finished cranes and tempers rise.", "They salvage the dry cranes, remake a few together, and credit each other's ideas.", "A friendship can hold disagreement when both people act with respect."),
    # age 11-13 | Sports
    ("SPO-01", "The Quiet Point", "Talia|Coach Ren", "an indoor volleyball court", "Talia practices setting for her school's volleyball team.", "In a close match, a loud crowd makes it hard for teammates to hear calls.", "Talia agrees on simple hand signals with the team during a timeout.", "Her first signal is blocked by a teammate and the next play falls apart.", "They adjust their positions and use clear signals to win the next rally together.", "Communication is a team skill that improves through honest review."),
    ("SPO-02", "The River Road Relay", "Evan|Mina", "a cross-country course beside a river", "Evan and Mina prepare to run the school relay on a winding riverside course.", "Evan's usual sprint strategy leaves him exhausted before the final exchange.", "Mina helps him map the hills and divide his effort across the route.", "A muddy bend slows the team, and Evan is tempted to blame his partner.", "He calls out the hazard, adjusts his pace, and makes a clean handoff.", "Team success depends on preparation, trust, and responsibility."),
    ("SPO-03", "The Rebound Plan", "Zoya|Malik", "a basketball gym during playoff week", "Zoya and Malik lead a young basketball squad through playoff practice.", "The team keeps losing rebounds to taller opponents.", "They study where missed shots land and practice boxing out safely.", "The drill becomes frantic until a player trips over a loose ball.", "They slow down, reset the court, and use spacing to secure rebounds in the game.", "Smart practice and safety help a team adapt to a challenge."),
    # age 11-13 | Mystery & Thriller
    ("MYS-01", "The Clocktower's Second Chime", "Nell|Omar", "a small town clocktower museum", "Nell and Omar volunteer to help prepare the clocktower museum for opening.", "The clock gives an extra chime each night, though its mechanism seems untouched.", "They log the timing and compare it with the building's temperature records.", "A shadow in the stairwell makes their first theory feel much more sinister.", "They find a loose metal bracket expanding in the warm attic and alert the curator.", "A mystery deserves evidence before fear decides the answer."),
    ("MYS-02", "Footprints at Low Tide", "Ari|Beck", "a coastal nature reserve", "Ari and Beck help a ranger survey a beach after a storm.", "Fresh footprints lead toward a protected nesting area after dark.", "They note the pattern and ask the ranger to check the reserve camera logs.", "The tide erases part of the trail, making the tracks seem to vanish mid-stride.", "A camera shows a loose rescue tarp dragging in the wind and making the prints.", "Protecting a place starts with observation and responsible reporting."),
    ("MYS-03", "The Greenhouse Key", "Mira|Dev", "a school greenhouse after closing", "Mira and Dev stay late to water plants for the science fair.", "The greenhouse key is missing, and a rare seed tray is inside.", "They retrace the caretaker's route and check the sign-out board.", "A rattling vent sounds like someone moving among the plants.", "They call the caretaker, who finds the key caught in a watering apron pocket.", "When something feels unsafe, seek a trusted adult and check facts calmly."),
    # age 13-15 | Ancient Myths
    ("MYT-01", "Athena's Unfinished Owl", "Kallia|Mnes", "ancient Athens during a pottery festival", "Kallia apprentices with a potter while stories of Athena inspire the festival art.", "A clay owl meant for the temple procession cracks before it is fired.", "Kallia studies the seam and asks elders how makers honor repairs.", "A visitor claims the flaw is an omen, and the workshop grows anxious.", "Kallia reinforces the owl with a visible gold-colored slip and leads the procession.", "Wisdom can face uncertainty with skill, honesty, and courage."),
    ("MYT-02", "The Thread Beneath the Labyrinth", "Ione|Damon", "a mythic island palace beneath Mount Ida", "Ione and Damon enter an old maze to recover a community water map.", "The familiar thread they carry begins unraveling near a hidden passage.", "They mark turns with chalk and compare the maze to a public cistern plan.", "A false shortcut returns them to the same chamber as the water clock drains.", "Ione notices airflow from the real passage, and they retrieve the map before leaving safely.", "Courage is strongest when paired with a plan and a way home."),
    ("MYT-03", "Persephone's Winter Garden", "Thalia|Demeter", "a mythic garden between the seasons", "Thalia tends a garden where spring and winter meet in a tale of Persephone.", "A sudden frost threatens the tender shoots that feed both realms.", "Thalia listens to Demeter's concern and studies which plants can rest beneath leaves.", "She tries to warm every bed at once and exhausts the garden's small firestones.", "She shelters the young shoots selectively and lets hardy seeds keep their season's sleep.", "Care includes knowing when to protect and when to allow rest."),
    # age 13-15 | Legendary Heroes
    ("LEG-01", "The Shield of Boudica's Grove", "Eira|Boudica", "a legendary grove in ancient Britain", "Eira trains with a shield-bearer whose stories echo Boudica's resolve.", "A frightened village receives a rumor that an enemy force is near.", "Eira checks the road with trusted scouts before urging anyone to act.", "A distant line of torches looks like an army, and panic spreads.", "The scouts identify traveling merchants, and Eira helps the village prepare without lashing out.", "Bravery includes verifying danger and protecting people from panic."),
    ("LEG-02", "The Bow of Atalanta", "Myrto|Atalanta", "a forest course in a Greek hero's legend", "Myrto trains for a forest trial inspired by Atalanta's speed and skill.", "A rival's equipment breaks, and the trial risks becoming unfair.", "Myrto asks the judges to pause and offer a fair repair window.", "She worries that waiting will cost her the lead she has earned.", "The repaired trial resumes, and both runners finish by their own effort.", "True achievement respects fairness as well as talent."),
    ("LEG-03", "The Oar of Sinbad's Crew", "Laleh|Sinbad", "a legendary harbor before a long voyage", "Laleh joins Sinbad's crew to chart a route through a chain of islands.", "A shifting current pulls their ship toward a reef hidden by mist.", "Laleh compares the stars with the sailors' soundings and proposes a safer turn.", "The captain's old chart disagrees, and the crew loses precious daylight debating.", "Sinbad trusts the combined evidence, and Laleh guides the oars around the reef.", "Leadership listens to expertise and adapts when evidence changes."),
    # age 13-15 | Epic Adventures
    ("EPI-01", "The Last Beacon of Vey", "Sera|Tovan", "a mountain pass above the kingdom of Vey", "Sera and Tovan are sworn to carry a beacon flame to the far watchtower.", "A landslide blocks the main pass as a storm approaches the valley.", "They study an old shepherd's route and divide supplies for a careful crossing.", "The wind extinguishes their exposed flame, and the nearest village is cut off.", "They relight it from an ember kept in a covered lantern and signal the village first.", "An epic promise matters most when it serves the people it was made for."),
    ("EPI-02", "The Cartographers of the Drowned Road", "Nima|Cass", "an ancient causeway appearing at low tide", "Nima and Cass map a causeway said to connect two island cities.", "The road is sinking faster than the old charts predict, stranding a rescue party.", "They take new measurements and mark the safe stones with bright cloth.", "A hidden side channel breaks their first route and separates the pair.", "They use agreed signals to reunite, then guide the rescue party one group at a time.", "Shared knowledge and clear signals make difficult crossings possible."),
    ("EPI-03", "The Ember Crown's Choice", "Aven|Rook", "a volcanic citadel above a wide valley", "Aven carries the Ember Crown, a relic said to command the mountain's fire.", "The volcano stirs while rival leaders demand the crown for their own defenses.", "Aven consults the valley keepers and learns the crown can open old lava channels.", "Using it carelessly could save the citadel while sending fire toward the villages below.", "Aven and Rook open a cooled diversion channel together and share the plan with every village.", "Power deserves accountability to everyone affected by its use."),
]

AGE_GENRE = {
    "PET": ("3-5", "Animal & Pets", "age_3_5/animal_pets.json"),
    "HAB": ("3-5", "Good Habits", "age_3_5/good_habits.json"),
    "KIN": ("3-5", "Kindness", "age_3_5/kindness.json"),
    "FAI": ("3-5", "Faith", "age_3_5/faith.json"),
    "FRI": ("3-5", "Friendship", "age_3_5/friendship.json"),
    "HON": ("3-5", "Honesty", "age_3_5/honesty.json"),
    "ANA": ("6-10", "Animal Adventures", "age_6_10/animal_adventures.json"),
    "FAN": ("6-10", "Fantasy", "age_6_10/fantasy.json"),
    "SUP": ("6-10", "Superhero", "age_6_10/superhero.json"),
    "HIS": ("6-10", "Historical Adventure", "age_6_10/historical_adventure.json"),
    "INS": ("6-10", "Inspirational", "age_6_10/inspirational.json"),
    "SCI": ("6-10", "Science Fiction", "age_6_10/science_fiction.json"),
    "F13": ("11-15", "Friendship", "age_11_15/friendship.json"),
    "MYS": ("11-15", "Mystery & Thriller", "age_11_15/mystery_thriller.json"),
    "SPO": ("11-15", "Sports", "age_11_15/sports.json"),
    "MYT": ("11-15", "Ancient Myths", "age_11_15/ancient_myths.json"),
    "EPI": ("11-15", "Epic Adventures", "age_11_15/epic_adventures.json"),
    "LEG": ("11-15", "Legendary Heroes", "age_11_15/legendary_heroes.json"),
}

BEATS = ["A new day begins", "A hope takes shape", "The world gives a hint", "The challenge appears", "The stakes become clear", "A choice is made", "The first attempt", "A setback changes the plan", "A useful insight", "The plan is put to work", "The result arrives", "A thought to carry home"]

def panel_texts(row):
    sid, title, cast, setting, opening, trouble, plan, setback, ending, moral = row
    names = cast.split("|")
    hero = names[0]
    partner = names[1] if len(names) > 1 else hero
    # Story-specific beats are deliberately reused only as anchors. Each panel
    # adds a new observation, decision, or consequence to advance the action.
    n = [
        opening,
        f"In {setting}, {hero} takes a moment to notice what is different today.",
        f"{partner} points out a useful possibility: {plan}",
        trouble,
        f"If they do nothing, the trouble could grow: {trouble[0].lower() + trouble[1:]}",
        f"{hero} and {partner} agree on a practical next step. {plan}",
        f"They begin with one part of the plan, checking that each move is safe and useful.",
        setback,
        f"Instead of rushing on, {hero} and {partner} look at what the setback has taught them.",
        f"They adjust their approach, and {hero} takes the lead while {partner} handles a matching task.",
        ending,
        moral,
    ]
    # Dialogue alternates and keeps each exchange tied to that panel's action.
    d = [
        (hero, "This is going to be a special day!"),
        (hero, "I have an idea, and I want to see it through."),
        (partner, "Tell me what you are hoping for. I will listen."),
        (hero, "Wait, something has gone wrong!"),
        (partner, "Let's stay calm and think about what matters most."),
        (hero, "Let's take it one step at a time and look out for each other."),
        (partner, "I'm right here. What's the first thing I can do?"),
        (hero, "Our first try hit a snag. Let's think again."),
        (partner, "We can use what just happened to guide us."),
        (hero, "All right. Let's put our new plan into action."),
        (partner, "We kept going, and it made a difference!"),
        (hero, moral),
    ]
    # The compact premise is expanded into actual panel action, with scene
    # descriptions that cue a comic artist without requesting or invoking art.
    panels = []
    for i in range(12):
        scene = [
            f"Establishing view of {setting}, with {hero} entering the scene.",
            f"{hero} pauses in {setting}, looking toward the day's small opportunity.",
            f"{hero} and {partner} notice a detail in the surroundings.",
            f"The central difficulty becomes visible in {setting}.",
            f"Close view of {hero} considering who or what may be affected.",
            f"{hero} explains the plan to {partner} and points to the next step.",
            f"{hero} starts the plan while {partner} watches for changes.",
            f"The setback interrupts their attempt; both react and regroup.",
            f"{hero} and {partner} compare clues and see a practical possibility.",
            f"They carry out the revised plan together in {setting}.",
            f"The immediate problem is resolved; {hero} and {partner} share the moment.",
            f"A calm closing moment shows {hero} carrying the lesson forward.",
        ][i]
        panels.append({"panel_number": i + 1, "scene_description": scene, "narration": n[i], "dialogue": [{"character": d[i][0], "text": d[i][1]}]})
    return panels

def build():
    missing_scripts = {row[0] for row in STORIES} - set(CONTENT)
    if missing_scripts:
        raise ValueError(f"Missing complete panel scripts for: {', '.join(sorted(missing_scripts))}")
    grouped = {value[2]: [] for value in AGE_GENRE.values()}
    index = []
    for row in STORIES:
        sid, title, cast, setting, opening, trouble, plan, setback, ending, moral = row
        code = sid.split("-")[0]
        age, genre, relpath = AGE_GENRE[code]
        names = cast.split("|")
        authored = CONTENT.get(sid)
        pages = []
        if authored:
            page_titles = authored.get("page_titles", ["Introduction", "The Problem", "Taking Action", "Resolution"])
            narrations = authored["n"]
            quotes = authored["q"]
            for page_no in range(1, 5):
                page_panels = []
                for local_no in range(1, 4):
                    i = (page_no - 1) * 3 + local_no - 1
                    narration = narrations[i]
                    # The scene text gives the location and visible action while
                    # narration supplies the fuller story beat.
                    first_sentence = narration.split(". ", 1)[0].rstrip(".")
                    scene = f"In {setting}, {first_sentence}."
                    page_panels.append({"panel_number": local_no, "scene_description": scene, "narration": narration, "dialogue": [{"character": names[i % 2], "text": quotes[i]}]})
                pages.append({"page_number": page_no, "page_title": page_titles[page_no - 1], "panels": page_panels})
            description = " ".join(pages[i]["panels"][0]["narration"] for i in range(4))
            characters = [
                {"name": names[0], "role": "protagonist", "description": f"The central character in {title}. {opening}"},
                {"name": names[1], "role": "companion", "description": f"A supportive companion who helps {names[0]} face the challenge in {setting}."},
            ]
        else:
            for page_no in range(1, 5):
                page_panels = panel_texts(row)[(page_no - 1) * 3:page_no * 3]
                for local_panel_no, panel in enumerate(page_panels, 1):
                    panel["panel_number"] = local_panel_no
                pages.append({"page_number": page_no, "page_title": ["Introduction", "Problem", "Action", "Conclusion"][page_no - 1], "panels": page_panels})
            description = f"{opening} {trouble} {ending}"
            characters = [{"name": names[0], "role": "protagonist"}, {"name": names[1], "role": "companion"}]
        story = {"story_id": sid, "title": title, "age_group": age, "genre": genre, "description": description, "characters": characters, "moral": moral, "pages": pages}
        grouped[relpath].append(story)
        index.append({"story_id": sid, "title": title, "age_group": age, "genre": genre, "file_path": f"dataset/{relpath}", "moral": moral})
    for relpath, stories in grouped.items():
        destination = ROOT / "dataset" / relpath
        destination.parent.mkdir(parents=True, exist_ok=True)
        wrapped = {
            "age_group": stories[0]["age_group"],
            "genre": stories[0]["genre"],
            "stories": stories,
        }
        destination.write_text(json.dumps(wrapped, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    index_path = ROOT / "dataset" / "story_index.json"
    index_path.parent.mkdir(exist_ok=True)
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    build()

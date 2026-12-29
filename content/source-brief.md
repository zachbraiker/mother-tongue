# moons & mother tongues: website brief

Poems by Zachary Jourdan Braiker. 33 poems, read aloud, each with a song.

**To build this:** give your AI tool this file and the two folders beside it (`images`, `drawings`), and paste:

> Build the website described in this brief as a static site. Use the poems exactly as written, including lowercase, spelling and line breaks. Do not write any new copy. Start with the landing screen and the first three poems, show me, then do the rest.

## 1. The idea

It should feel like opening a book in a quiet room. The words are the design. If an element competes with a line of poetry, take it out.

## 2. What Zach chose

| Question | Decision |
|---|---|
| First screen | One line alone, then a video of Zach reading just below it |
| Powerful lines | Scattered at random through the site, fading in on scroll |
| Reels | Embedded. They are Zach reading his poems |
| Songs | One per poem, paired below for Zach to edit |
| Photos and paintings | A few, large, between poems |
| Look | Warm paper, dark ink |
| Build | With an AI tool |

## 3. The page, top to bottom

One long scroll, with a direct address for every poem so any one can be shared.

1. **Landing.** Empty paper. One line from section 5, picked at random, fades in at the centre. Nothing else on screen.
2. **The first reading.** Scroll once and the featured reel appears, centred. Under it: the title, *moons & mother tongues*, and Zach's name.
3. **Contents.** All 33 titles as a plain list. Each jumps to its poem.
4. **The poems, 1 to 33.** Each one in this order: title, video reading (only if there is one), poem, drawing, song.
5. **Between poems.** A scattered line, a large image, or plain space.
6. **The end.** The red hat photo, Zach's name, a link to his Instagram.

A small "contents" link stays in one corner. No other menu.

## 4. Look

- **Paper:** `#f5eede`, sampled from the book
- **Ink:** `#33251a`, the book's own ink
- **Links and song titles:** `#6b4a1f`
- **Titles and scattered lines:** Annie Use Your Telescope (free on Google Fonts). It is the hand lettering in the book.
- **Poems:** EB Garamond (free on Google Fonts), 21px on desktop, 19px on phones, line height 1.6. The hand lettering gets tiring over a long poem.
- **Layout:** poems left-aligned in a column centred on the page, about 34rem at most. Generous space above and below each.
- **Long lines on phones:** wrap with a small hanging indent, so a wrapped line never looks like a new one.
- **Prose poems** (12, 16, 29): normal paragraphs that wrap freely.
- **Drawings:** the book's own illustrations, on transparent backgrounds. Use one per poem, about 220px wide, below the text. Where a poem has several, use the first and keep the rest for spacing out long poems.

No cards, boxes, shadows, icons or gradients.

## 5. The scattered lines

There are 16. On each visit:

- Shuffle them. The first goes on the landing screen.
- Spread the other 15 through the gaps between poems, never two in a row, never in a gap that holds an image.
- Never place a line directly before or after the poem it comes from. The reader should meet it later and recognise it.
- Give each about 70% of the screen height, centred, 32 to 44px, 26px on phones.
- Fade in over about 1.5 seconds as it enters the screen, once. If the visitor's device asks for reduced motion, just show it.
- Clicking a line goes to its poem.

```json
[
  {
    "from": "the tree in the center",
    "line": "the unbearable tenderness\nof being seen completely"
  },
  {
    "from": "the pictures remember you",
    "line": "i see now your pleasure was what i wanted\nnot what you needed"
  },
  {
    "from": "the tree in the center",
    "line": "i live my life in language\ncarefully arranging grief into sentences"
  },
  {
    "from": "mother tongue",
    "line": "you the passport me the country\nyou the border me the war\nyou the law me the land"
  },
  {
    "from": "touchless",
    "line": "the way the moon\nwets the sea\nwithout touching her"
  },
  {
    "from": "the tree in the center",
    "line": "even the most\nradiant things\ncannot stay."
  },
  {
    "from": "you said give it time",
    "line": "the words joy and grief\nare separated only by a stage"
  },
  {
    "from": "you said give it time",
    "line": "come near\ncome near\ncome near"
  },
  {
    "from": "a thousand deaths",
    "line": "a thousand deaths\nto find two homes"
  },
  {
    "from": "halfway between",
    "line": "my light became yours\nbut soon the rain dissolved\nthe candles\nthe flowers\neven the bear"
  },
  {
    "from": "monkey climb",
    "line": "today i say goodbye\nto what never was\nwhat never be"
  },
  {
    "from": "how she became wind",
    "line": "even the wildflower won't stay,\nso how could you,"
  },
  {
    "from": "the tree in the center",
    "line": "that women are cities\nand home a tree"
  },
  {
    "from": "mother tongue",
    "line": "i've never met a god without a face"
  },
  {
    "from": "mother tongue",
    "line": "a sari in the snow\nhow badly i wanted to know\nyou would not say"
  },
  {
    "from": "how she became wind",
    "line": "an ever-present lover\nwho never pursues"
  }
]
```

## 6. The readings

| Reel | Poem |
|---|---|
| https://www.instagram.com/reel/Dhf-WHbvo0V/ | Zach to fill in |
| https://www.instagram.com/reel/DgUiiwwSQnW/ | Zach to fill in |
| https://www.instagram.com/reel/Df7BIrDtf1M/ | Zach to fill in |

- Feature the first one near the top until Zach picks another.
- Use Instagram's own embed for each reel (on the reel: ••• then Embed). The account has to be public.
- Load each embed only as the reader gets near it. They are heavy.
- Instagram's frame is white and carries its own buttons. For a cleaner look, use Zach's original video files instead: the same reading, with no frame around it.
- Zach plans to record more. Make adding a reading a one-line change per poem.

## 7. The songs

- One quiet line under each poem: *pairs with* **song**, artist.
- Clicking it opens a small YouTube player in place. Nothing plays by itself, and starting one song stops any other.
- The links below are YouTube searches. Choose the official upload for each and use its video address.
- Clean versions exist for some of the rap tracks, if Zach prefers them.

## 8. The images

Already cropped: borders, frame edges and stray slivers removed. Show them whole on desktop, up to 85% of the screen height, on paper. On phones, run them edge to edge. The `-wide` versions are for filling a desktop screen.

| Where | File | Size |
|---|---|---|
| After poem 2 | `polka-dot-dress-painting.jpg` (or `-wide`) | 1449 x 2576 |
| After poem 6 | `woman-by-the-window.jpg` | 678 x 848 |
| After poem 25 | `performer-orange-jacket.jpg` (or `-wide`) | 1751 x 2189 |
| After poem 31 | `sepia-portrait.jpg` | 1932 x 2415 |
| The end | `red-hat-sunset.jpg` (or `-wide`) | 1200 x 1500 |

**Held back, too small to run large:** `garden-painting.jpg` (664 px wide, a nude), `blue-hat-painting.jpg` (632), `arms-open.jpg` (386), `man-with-penny-farthing.jpg` (378). Never enlarge an image past its real size.

## 9. Build notes

- Plain static site. Netlify, Cloudflare Pages and GitHub Pages can all host one free.
- Keep poems, lines, songs and readings in one data file, separate from the design, so Zach can change a song without touching code.
- Poems must be real text: selectable, searchable, readable by a screen reader.
- Resize images for the web and load them as the reader scrolls.
- Give every image a short plain description for screen readers.
- Check on a phone first. Most people will arrive from Instagram.

## 10. Done when

- [ ] All 33 poems match this file, line for line
- [ ] The scattered lines land in different places on each reload
- [ ] The three reels play on a phone
- [ ] Every song plays on click, and only on click
- [ ] A link to a single poem opens at that poem
- [ ] No photo is blurry, stretched or cut through a face

## 11. For Zach to settle

- [ ] Which poem is read in each reel
- [ ] Edits to the 33 songs
- [ ] A larger original of the woman by the window, if there is one
- [ ] Permission from the people in the photos, and credit for the paintings. Two are signed and dated 2001. The blue hat file carries a copyright notice: 2011, Stephen Siteman.
- [ ] Possible typos, left as written:
  - Poem 1: "when words sets fire sets against the sky"
  - Poem 9: "ain't" and "aint" both appear
  - Poem 16: stray space in "the first . i don't press"
  - Poem 18: "again im near"
  - Poem 22: signed "-zach", the only poem that is

## 12. The poems and their songs


### 1. mother tongue

- Address: `#mother-tongue`
- Drawings: `01-mother-tongue-1.webp`, `01-mother-tongue-2.webp`, `01-mother-tongue-3.webp`
- Reading: none yet
- Song: **Desert Rose**, Sting. Longing sung in two languages, for a poem about finding a mother tongue.
- Find it: https://www.youtube.com/results?search_query=Desert+Rose+Sting

```text
speak again
you to i
when words sets fire sets against the sky
words in the way
of the only thing i wanted all day
i’ve never met a god without a face
seen you in an ancient place
followed you down
below you rise
and my yearning lies
at your feet
i got near you
too near
too fucking near
a mile away
a kilometer away
i got carried away
got so close
the magic of this border
broken
a new world order
then suddenly
all i knew
the you
gone
the trees
the tips
the toes
the longing
the prose
only god
and flesh
knows
too near
too close
the boundaries
between
merge
and emerge
twisted
and turned
a sari in the snow
how badly i wanted to know
you would not say
so alone
in the room
no moon
only ears
and ears
and words with no meaning
and suddenly i was speaking you
again
in mother tongue
which was poetry
you stood between me and myself
and asked me if i could
i can’t be your friend
i am not
i will not
i won’t
we return
untraveled
you the passport me the country
you the border me the war
you the law me the land
you the harbor me the sails
you the flesh me the soul
where the voice stops and i start
where you stop i start
where i start
and you stop
where i speak
mother tongue
```

### 2. the tree in the center

- Address: `#the-tree-in-the-center`
- Drawings: `02-the-tree-in-the-center-1.webp`, `02-the-tree-in-the-center-2.webp`, `02-the-tree-in-the-center-3.webp`, `02-the-tree-in-the-center-4.webp`
- Reading: none yet
- Song: **Autumn Leaves**, Nat King Cole. Red leaves let go in the poem too, and nothing radiant gets to stay.
- Find it: https://www.youtube.com/results?search_query=Autumn+Leaves+Nat+King+Cole

```text
mother passed me around
like hors d'oeuvres at a dinner party
so many nannies like unwanted lovers
a collection of global women
that held me without feeding me breast
just heart
sissy
tracy
anna
una
lorraine
mrs ryan
the african
the southern
the sweetheart
all shades
between women
who were not mothers
not lovers
not
there was a tree
that grew in the center of my home
a 100-foot tree
surrounded by glass
in the middle
a garden, small
and the tree grew tall
an eagle on the top
as a child i played all day
with the tree who
never fell
behind the house a dense forest
with ferns to press on wounds
to make them whole
further in the forest
a tar pit
you could fall into it
it was black
and would swallow you whole
at night i went from one wing of the house
to the other
to sleep next to anna
on a water bed
while she read
to me from bird talk magazine
we watched dallas together
she confided in me
and i confided in her
she was one of the many women
craving mothers i flew through
never happy with so many cities
endless cities with travel to
the sacredness of albuquerque
its native ache
seattle's green solemnity
the bebop of vegas, awake
the what you looking at
north carolina
then a train in rain
a woman across the aisle
and for a while i could not tell
if she was one of the many
or the one
i live my life in language
carefully arranging grief into sentences
and then you touched my face
as if sorrow itself
opened my legs
your name inside me
emerged from the ordinary
your eyes closed briefly
the way flowers close around evening
and when you opened them again
the unbearable tenderness
of being seen completely
the way a tree is seen
through glass
the way a child is seen
from a water bed
by a woman who read
about birds
the train moved through the rain
our autumn releases itself
from red leaves
yet time & dreams
impossible instants
joy arriving in grief
desire expressing prayer
i do not know
if the tree is standing
i do not know
if the glass is there
or the garden
or the birds
or the eagle
somewhere ferns are still
pressed to a wound
somewhere the tar is still black
how this heart of mine
on its graceful days
does not expand or know
that women are cities
and home a tree
no one told me
whether it fell
even the most
radiant things
cannot stay.
```

### 3. the green in my brown eye

- Address: `#the-green-in-my-brown-eye`
- Drawings: `03-the-green-in-my-brown-eye-1.webp`, `03-the-green-in-my-brown-eye-2.webp`, `03-the-green-in-my-brown-eye-3.webp`
- Reading: none yet
- Song: **Redemption Song**, Bob Marley & The Wailers. The oxcart, the sweatshop, the better world she never saw.
- Find it: https://www.youtube.com/results?search_query=Redemption+Song+Bob+Marley+%26+The+Wailers

```text
mother asked for a poem
whenever it comes
she said
my poems are not happy
i said
just write what comes
she said
so
your hand in mine
i count rings
a boy tracing rings of a tree
you cry again
why
you will not say
you ask your questions again
never the how
never the when
never the where i have been
none of your questions are for me
when in love
my eyes go green
tell me again
of the green tortoise
and the black sea
the tiger you brought to my classroom
the delight of the desert morning
the eggs you opened
the sidewalk that cooked them
from bleeding sun
to a hardened eye
tell me then
of the snails on your arms
the silk they traced
from fingertip
to fingertip
and dad's dad saw and said
son
she's the one
what does it cost to be beautiful
you never said
so many secrets held
between sweet sixteen
your eyes green
her eyes green
your grandmother's green eyes
saved her from the oxcart
and to the sweatshop she went
sending money
to a land of the dead
a better world
a better world
she had never seen
you're a jew
she tells me
do you even know what that means
when i am in love
my eyes go green
the lovers i met along the way
guides to ruined cities
gypsy souls
arriving
descending
never arriving
i follow them
to rooms they never open
when i am in love
my brown eyes are green
```

### 4. grandmother

- Address: `#grandmother`
- Drawings: `04-grandmother-1.webp`, `04-grandmother-2.webp`
- Reading: none yet
- Song: **Baraye**, Shervin Hajipour. A song made of people's reasons, for a daughter asking where the kindness is.
- Find it: https://www.youtube.com/results?search_query=Baraye+Shervin+Hajipour

```text
grandmother,
i have travelled far.
through broken cities,
through broken dreams,
searching, grandmother -
for god,
for kindness,
for a song
for you
i am a daughter of the sun.
the air. the lace. the grace.
a daughter of the sun,
blown whole
petal
by
petal
hopeful,
soulful,
so full
christ in heart.
in the evening rain,
in the morning rain,
covered in white,
covered -
in god's light.
grandmother,
don't they see my heart,
covered in flowers?
don't they see
lioness
in my cave?
grandmother,
they don't know i talk to horses.
they don't know.
so take me to the sun.
warmer still.
quite still.
opening,
unfolding,
still
like mother's love.
in these forbidden cities,
where is the kindness?
in these broken rooms,
where is the song?
grandmother,
i have travelled so far.
petal by petal,
i have travelled
so far.
```

### 5. you said give it time

- Address: `#you-said-give-it-time`
- Drawings: `05-you-said-give-it-time-1.webp`, `05-you-said-give-it-time-2.webp`, `05-you-said-give-it-time-3.webp`
- Reading: none yet
- Song: **Killing Me Softly With His Song**, Roberta Flack. A performer, a listener and a song that undoes someone.
- Find it: https://www.youtube.com/results?search_query=Killing+Me+Softly+With+His+Song+Roberta+Flack

```text
you said give it time
as if time were a thing to give
were a thing
you said once i will be
and i will always be
and i will try to see
as if be were a thing
you said soon to forget
as if i could forget
as if forget were a thing
a thing that i gave to you
you said i played the song you said
until i could play no more
a record without a vinyl
vinyl without a floor
i played the tree
i planted the tree
i saw the tree
and became what you were
through me
the ladder
the tree
the escape
i write to you endlessly
i write
i write
i write
a flower grown from the seed
to the soil
to the bloom
to the fall
to the earth
to the soil
to the fall
to the earth
to the soil
to the tree
to the storm
i break
uprooted
you have uprooted me
i watch myself come
i watch myself go
i watch myself come and go
like the heart heals around the wound
and the wound remains
inside the wound
i close myself off to something
a song
a soil
a seed
i grow inside my head
nothing has bloomed
or opened
or unfolded
or fed upon itself
a ladder withdrew
into the eyes of this birth
this round womb called mother
this flat earth
i could not speak back to
the words joy and grief
are separated only by a stage
i am on that stage
calling out to you
not as an actor
not as a man
that is a song
that cannot sing itself
come near
come near
come near
```

### 6. the pictures remember you

- Address: `#the-pictures-remember-you`
- Drawings: `06-the-pictures-remember-you-1.webp`, `06-the-pictures-remember-you-2.webp`
- Reading: none yet
- Song: **The Freshmen**, The Verve Pipe. Looking back at what you were too young to know.
- Find it: https://www.youtube.com/results?search_query=The+Freshmen+The+Verve+Pipe

```text
i lay them on the bed i never laid you on
these pictures of our past these photos of you
on the bed where i lay the gloss
the glossy us & twenty years the photos say
& who am i now ask the photos
they remember you & so do i
you showered you said
it was an invitation to a party
i did not know i was invited to
you showered you said
& here i am on my bed
you looking into the mirror & into me
seeing both of us then & now so clearly
how could you have known how much i loved you
how could you have known
what love was without a storyline
without a hook or an eye
or a man like me to wish you goodnight
without having his way
that was my way
& to love you with the longing of the heart
of the thought of the moment of the of of
the war on the radio & your wet hair on my shirt
i see now your pleasure was what i wanted
not what you needed
the pleasure was for the unmade man in me
& what you wanted was simplicity
daily love a bit of god some devotion
had i known
had i known
had i known how
i would be a father & you my sea
i wish i knew how could i have
how could i have how could i have
i wish i knew how
had i known how
how
how
```

### 7. terra nullius

- Address: `#terra-nullius`
- Drawings: `07-terra-nullius-1.webp`, `07-terra-nullius-2.webp`
- Reading: none yet
- Song: **The Blower's Daughter**, Damien Rice. He can't look away and he can't cross the border.
- Find it: https://www.youtube.com/results?search_query=The+Blower%27s+Daughter+Damien+Rice

```text
a lioness yawns eating her fill
you yawned
the closer i came
i settled for god
a far god
a god of shut doors
and fragile trees
you hugged in the rain
i prayed my way
into unwanting you
& then your mouth opened
& he was there
lingering
at the back of your throat
in the wet between
in the softness between
god unfinished in your heat
endless eyes
an unconquered country
maps unsigned
borders breathing
border kept
gate refusing
entry
a fingertip
to fingertip
to fingertip
to tip
softness to wetness
wetness to air
air to flicker
flicker to bed
bed to
are you all in
to love you is to stand at your border
turning back every army
even my own
```

### 8. the ward

- Address: `#the-ward`
- Drawings: `08-the-ward-1.webp`, `08-the-ward-2.webp`
- Reading: none yet
- Song: **Disarm**, The Smashing Pumpkins. Childhood hurt, with bells and strings that suit the tick tock.
- Find it: https://www.youtube.com/results?search_query=Disarm+The+Smashing+Pumpkins

```text
i'm of the song
the sword
the tongue
the pain
the magic
the bone
the blood again
not a good man
a safe man
a flame or a stone
memory
naked
bloodless
alone
a bodyless heart
a doorless room
a moon without a red balloon
i flew into you
like a bird to a window
once i was a great banyan tree
when you had me
now the door
now the key
the tick tock clock
the nigerian man
with the shivering hand
pressing pills under my tongue
larvae
rolling in flames
fresh flesh
shock
they ask me why no talk
why no talk
tick tock
```

### 9. your choice

- Address: `#your-choice`
- Drawings: `09-your-choice-1.webp`
- Reading: none yet
- Song: **Till I Collapse**, Eminem. Hunger as fuel, the light that won't dim.
- Find it: https://www.youtube.com/results?search_query=Till+I+Collapse+Eminem

```text
hunger ain't dull
dull hunger
aint no hunger
at all
i crave
a ruined city
of lions and loins
flesh and soul
revolution arise
thighs and sighs
fireflies
arise
dare not dim
light within
with in
with
in
in
in
```

### 10. nobody walks in

- Address: `#nobody-walks-in`
- Drawings: `10-nobody-walks-in-1.webp`
- Reading: none yet
- Song: **Slippin'**, DMX. A man at the bottom, saying so out loud.
- Find it: https://www.youtube.com/results?search_query=Slippin%27+DMX

```text
nobody walks in
nobody
but him
face to the glass
blood in his hand
same song
same breath
same song
somebody's dying in here
says the man in the corner
head in his hand
save me god i am not dead
i am a kid with a toy
i am a man with a kid
the clock don't love me
and
and
i ran
too much for much
too fucking much
say it
too much
at the bar nobody comes in
nobody
nobody
nobody
```

### 11. touchless

- Address: `#touchless`
- Drawings: `11-touchless-1.webp`, `11-touchless-2.webp`
- Reading: none yet
- Song: **Such Great Heights**, The Postal Service. Closeness measured across a distance.
- Find it: https://www.youtube.com/results?search_query=Such+Great+Heights+The+Postal+Service

```text
lover counts to one hundred
and mother to three
the i in me
bows to the
you in you
one dance
one moment
perhaps two
who
's counting
me you
i raise my voice
you lower yours
the volume rises
the volume falls
the frequency remains
you ask me
what close means
close
means
close enough
to drown
means
far enough
to swim
water is water
ice tide steam
the wet of your skin
the fertile heart
knows descent
as arrival
i cannot un
become
this becoming
i am not beloved
not sage not poet
not hero not saint
a man
part the clouds
the way the moon
wets the sea
without touching her
```

### 12. take me somewhere

- Address: `#take-me-somewhere`
- Drawings: `12-take-me-somewhere-1.webp`, `12-take-me-somewhere-2.webp`
- Reading: none yet
- Song: **Fast Car**, Tracy Chapman. Anywhere but here, as long as it's with you.
- Find it: https://www.youtube.com/results?search_query=Fast+Car+Tracy+Chapman

```text
take me somewhere, anywhere, not here.

take me to the river where we walked as children,

or your dad’s deli, where i waited for you to finish your shift: hair up, apron stained with mustard.

take me to the bookstore, where you stole for me for the first time,

or to the back of that spacious cadillac, where i learned you.

take me somewhere, anywhere, not here.

not to the summer of silence we agree never to discuss.

not to the year where i was the awkward kid, the bullied kid, the cowardly kid afraid of his own body, or to the years where i thought i was so much more than i am.

not to where i lost you, after the days by your side praying in all the language and traditions i know, for a few more days with you.

don’t take me there.

take me to you, impossible as that is.

not to the promise of you, or objects you once touched where your fragrance lingers in the air like a scented ghost.

take me somewhere, anywhere, not here, anywhere will do, as long as it’s near you.

take me.
```

### 13. halfway between

- Address: `#halfway-between`
- Drawings: `13-halfway-between-1.webp`
- Reading: none yet
- Song: **Motorcycle Drive By**, Third Eye Blind. A road, a city and someone gone from both.
- Find it: https://www.youtube.com/results?search_query=Motorcycle+Drive+By+Third+Eye+Blind

```text
halfway between
home & city
brighter than
the moon
glowing, sacred
the color of dreams
we must have driven by
a 100 times
one night a shine
grew beneath
with red candles
a toy bear
the wheel of a bike
flowers everywhere
my light became yours
but soon the rain dissolved
the candles
the flowers
even the bear
the city
took the wheel
and made you
disappear
now
it’s just a light
halfway between
home & city
```

### 14. bird poem

- Address: `#bird-poem`
- Drawings: `14-bird-poem-1.webp`
- Reading: none yet
- Song: **Mr. Jones**, Counting Crows. Night street, drinkers, people making their own noises.
- Find it: https://www.youtube.com/results?search_query=Mr.+Jones+Counting+Crows

```text
i threw rocks at your bird
but they never connected
you scolded me
constantly
“that bird is an ancestor
come back to haunt us”
this nameless bird
perched in silence
there everyday
a statue above the street
where children play,
and drunks walk alone
making their own bird
noises
once i touched his
beak
colder than i imagined
and much more fragile
```

### 15. marbles & munitions

- Address: `#marbles-munitions`
- Drawings: `15-marbles-munitions-1.webp`
- Reading: none yet
- Song: **One Mic**, Nas. It swings from a whisper to a war and back.
- Find it: https://www.youtube.com/results?search_query=One+Mic+Nas

```text
i’ve known
marbles & munitions
commanded armies of toy
soldiers
battling solitude
before i knew
war turns
playgrounds
families
& flowers
to rubble
i was left
shrouded by snow
buried by time
forgotten
until
finally
freed by the rain
```

### 16. maybe we will throw more parties

- Address: `#maybe-we-will-throw-more-parties`
- Drawings: `16-maybe-we-will-throw-more-parties-1.webp`, `16-maybe-we-will-throw-more-parties-2.webp`
- Reading: none yet
- Song: **Dancing On My Own**, Calum Scott. A dance song slowed down into grief. She'd want the dancing.
- Find it: https://www.youtube.com/results?search_query=Dancing+On+My+Own+Calum+Scott

```text
for a friend who died.

maybe we will throw more parties, fun parties: music we loved in high school, music that makes us dance and feel and want to open up something we lost. so, maybe we will throw more parties: maybe we will feel more, dance more, love deeper, maybe more parties. maybe we will forget what we do for a living and remember why. maybe we won’t wear our make up today. maybe we will love a little harder, hug a little longer, try to say the unsayable. maybe we will remember. remember who we are without the institution reminds us, the title reminding us, the gram reminds us. do you measure your life in grams? no. so, let’s throw more parties. for her, let’s. for her, let’s dance a little more, and forget a little harder. for her let’s remember who we were before we forgot who we were supposed to be. so, let’s throw parties, and dance more, and say less. “ok, i’ll give it a go,” she said, and said before she left this world. “cocky was a hell of a reach. maybe harder than sucky.” she said. “i’m writing!!!” she said. “you’re actually serious, aren’t you?” she said. “wow. that is genius,” she said. “are you actually for real? never known anything like it,” she told me. “somebody who will tell me my perfectionism is killing me. instead of giving it a round of applause.” and “i. bloody. love. this.” and “i’ll write it today. i’m goddamn sick of wallowing myself.” are you in london? where have you gone? what do i do with 22 saved voice chats on whatsapp. do i listen and feel you or not and feel you. either way i feel you. twenty-two of them. your voice still in my phone. still mid-thought. still bloody you. my thumb plays the first . i don’t press. i press. i stop. i can’t stand to hear you and i can’t stand to never hear you again. twenty-two. i counted. i keep counting, like the number might change. i wish i could have helped you. maybe i couldn’t. maybe nobody could. maybe that’s why we throw the parties. “not at all! i’m sitting here with a big smile! you are doing the only thing that is going to help!” she said. “i love that. i think i’m just really tired.” sleep now.
```

### 17. bring

- Address: `#bring`
- Drawings: `17-bring-1.webp`
- Reading: none yet
- Song: **Ne Me Quitte Pas**, Wyclef Jean. The original lyric offers a lover rain. So does this poem.
- Find it: https://www.youtube.com/results?search_query=Ne+Me+Quitte+Pas+Wyclef+Jean

```text
i am
a fire
no one remembers setting
what i love
won’t come near
i seek
a vessel that does not
contain me
how much is too much
asks the queen of rio
i walk the night
alone while
homeless men shiver
in shadows
i love a thousand women
and long only you
so
you bring the magic
i bring the rain
in this dark hour of
grandmother clocks
i taste your cool milk
the open mouth of yours
the open mouth of mine
leaves fall
all at once
you bring the magic
i bring the rain
```

### 18. the falcon

- Address: `#the-falcon`
- Drawings: `18-the-falcon-1.webp`
- Reading: none yet
- Song: **i hate u, i love u**, gnash. Coming or going, and neither one can tell.
- Find it: https://www.youtube.com/results?search_query=i+hate+u%2C+i+love+u+gnash

```text
my silhouette
in your eye
am i coming
or going
have i arrived
or fled from you
you scan me like
a great falcon
i feel no urge
to convince you
what can i see
that you won’t hear
again you’re crying
again im near
```

### 19. on lightness

- Address: `#on-lightness`
- Drawings: `19-on-lightness-1.webp`
- Reading: none yet
- Song: **Obsesion**, Aventura. A he-said, she-said duet for a he-said, she-said poem.
- Find it: https://www.youtube.com/results?search_query=Obsesion+Aventura

```text
keep it light she said
keep it light
but i am lit he said
lit
quite a bit she said
quite a bit
should i quit he said
quit
i am fire song moon and river she said
river and moon
i’ll swoon he said i’ll swoon
too soon she said
too soon
```

### 20. climb on

- Address: `#climb-on`
- Drawings: `20-climb-on-1.webp`
- Reading: none yet
- Song: **When I Dream Of Michelangelo**, Counting Crows. Reaching upward for a touch that is almost there.
- Find it: https://www.youtube.com/results?search_query=When+I+Dream+Of+Michelangelo+Counting+Crows

```text
to want sleep
where i see you
and life
where i chase you
holding
and held
rising with your breath
falling with mine
the forbidding
poured into me
closer than inside
arriving
ungentle
arriving
when kali's climb
makes shiva still
```

### 21. the unlatching

- Address: `#the-unlatching`
- Drawings: `21-the-unlatching-1.webp`, `21-the-unlatching-2.webp`
- Reading: none yet
- Song: **The Art Of Letting You Go**, Ewan J Phillips. The title is the poem's whole argument.
- Find it: https://www.youtube.com/results?search_query=The+Art+Of+Letting+You+Go+Ewan+J+Phillips

```text
the city of soul
aflame
fingertip to fingertip
hand on
hand
the water
yearning
for shore
you are leaving again
while i say this
or coming again
while i write
i never learned the which of you
looks & my looking & between
our gaze
a third thing exhales
a womb i yearn for like
a hermit crab for
a shell to expand into
the less i need you
the more
i love
you free
the cage locks the one
who grips the key hardest
my hand held the bird
too tight
the asking
too much
walk to me you say
i unlearned how to
ask permission of the
goddess
never to push
the moon
you said
i walked the
map of you barefoot & owned
nothing
i have tasted the salt
of your collarbone
and paid the tax
i am learning the
without of you
of all things
alive
go or stay or go
i still pray
with both hands
open
with both hands
free
```

### 22. a thousand deaths

- Address: `#a-thousand-deaths`
- Drawings: `22-a-thousand-deaths-1.webp`
- Reading: none yet
- Song: **I Will Follow You into the Dark**, Death Cab for Cutie. Devotion that outlasts dying.
- Find it: https://www.youtube.com/results?search_query=I+Will+Follow+You+into+the+Dark+Death+Cab+for+Cutie

```text
a thousand deaths
to find two homes
the leaf hangs
the web holds
shoes off
ordain me
submerge me
darjeeling
remove my face
hold me now
goddess to god
mirror to mirrorless
the woman selling papaya
yearns for me
never sacrifice
fire
for a tree
-zach
```

### 23. arose

- Address: `#arose`
- Drawings: `23-arose-1.webp`
- Reading: none yet
- Song: **Yeh Jo Des Hai Tera**, A.R. Rahman. A homeland calling, for a goddess whose eye is a lake in India.
- Find it: https://www.youtube.com/results?search_query=Yeh+Jo+Des+Hai+Tera+A.R.+Rahman

```text
the bell once rung
is rung
the god once seen is seen
is seen is she seen
the eye of the goddess
is a lake in the hills of india
her abdomen rises
unmissable she says
laughing knowing
i love words
and ain't isn't one
it's a dangerous game
she warns me
back arching
belly expanding
the girl with balloon
sees
the rose once dead
now wet
once seen
is coming
```

### 24. monkey climb

- Address: `#monkey-climb`
- Drawings: `24-monkey-climb-1.webp`
- Reading: none yet
- Song: **Walking in Memphis**, Marc Cohn. A pilgrim who comes to a holy place full of ghosts.
- Find it: https://www.youtube.com/results?search_query=Walking+in+Memphis+Marc+Cohn

```text
monkey climb
the temple walls
mouth full of sand
we were lovers once
these ancient trees
observe the photograph of me
hear the village bell
the black and white flame
rising in you
rising in me
today i say goodbye
to what never was
what never be
climb temple walls
declare to the sand
a mouthful of stars
is a universe
```

### 25. a painted face

- Address: `#a-painted-face`
- Drawings: `25-a-painted-face-1.webp`
- Reading: none yet
- Song: **All of Me**, John Legend. Tender, bodily and about being loved whole.
- Find it: https://www.youtube.com/results?search_query=All+of+Me+John+Legend

```text
a painted face
the stillest eyes
i light your life
i make you sigh
this lit without
the star above
my naked grace
my curves undone
gentle to your hard
the deeper you go
the more i flow
the ancient grace i hold
is mine and mine alone
so flow flow flow
my lips open
so flow flow flow
a little more
a little more
a little more
```

### 26. i miss the her i never had

- Address: `#i-miss-the-her-i-never-had`
- Drawings: `26-i-miss-the-her-i-never-had-1.webp`
- Reading: none yet
- Song: **When It Hurts So Bad**, Lauryn Hill. Wanting what was never yours.
- Find it: https://www.youtube.com/results?search_query=When+It+Hurts+So+Bad+Lauryn+Hill

```text
i miss the her i never had. the sea
keeps saying something nameless in the dark.
i held her once, so briefly, and in me
one touch still burns, a fingertip, a spark.
the wind is never only wind. it sings
a voice i know too well. i shake with fear.
she is a light, a shadow, many things,
a nameless goddess, never far, not near.
it feels like roses dying, slow and red,
like cold rain falling on the autumn leaves.
she will not see me. still, she's always led
me where the heart, unfound, forever grieves.
let nothing end. let all of it just stay
the way a kiss goodnight won't go away
```

### 27. banyan (before mine you are yours)

- Address: `#banyan-before-mine-you-are-yours`
- Drawings: `27-banyan-before-mine-you-are-yours-1.webp`, `27-banyan-before-mine-you-are-yours-2.webp`
- Reading: none yet
- Song: **Adiga Adiga Reprise**, Joanna Sherlin. An Indian love song for the banyan and the watching moon.
- Find it: https://www.youtube.com/results?search_query=Adiga+Adiga+Reprise+Joanna+Sherlin

```text
before mine you are yours
before me you are another’s
i the seed
you the tree
banyan tree
weeping before me
a knife in the bark
it is 6 pm
winter is here
moonlight on the painting
the moon watching me
the painting peels
you unfold
snow in your hair
black eyes, black hair
all night into my lap you fall
my neck your breasts
more eyes than wrists
more scent than sight
your forbidden taste
you are his you are god’s
more than i can hold
your hair in my hand
the slow heat
of the watching moon
go to the root
to the root
you the original
the first sin the last sin my kin
you kali tongue red
a garland of hearts at your throat
it must be 3 am you laugh
ancient instruments ache in a farmer’s hands
a photograph of us under the banyan tree
i am for you and you are for me
what have i ever lost
how have i ever loved
i had a husband who beat me under that tree
i want to axe it
you won’t let me
i yearn to sprout inside you
you yearn to carve me out
like a tumor
put me on the operating table
and say you’re malignant
you are the one i prayed to
the one who disappeared
goodbye again
a seed again
```

### 28. the jungle

- Address: `#the-jungle`
- Drawings: `28-the-jungle-1.webp`, `28-the-jungle-2.webp`
- Reading: none yet
- Song: **Youth**, Daughter. A quiet voice for the boy who didn't talk.
- Find it: https://www.youtube.com/results?search_query=Youth+Daughter

```text
i was the boy who didn't talk for years,
playing with green army men under my father's desk,
carving faces into jelly beans with a pocket knife.
the jungle behind my house,
its tar pits, its thick forestry, the texture of ferns
was my home.
and i did not have the words to evoke you.
i was the boy who learned to watch before he learned to speak.
i never knew how to say the word god in english,
but i spoke no other language.
why do i take the wounds and make them poetry, you ask?
why do i use my lips to suck the venom of pain from your neck,
dripping down mine?
and why are you my exclamation?
am i your question mark?
in kitchens of memories that never were ours,
i called you my wife,
and you laughed at me.
what burdens your heart, you said.
i'll build an altar for you, you said.
don't burn it down, you warned.
and i caught fire too.
every time we speak,
i fear it's the last time i'll talk to you.
and one day it will be.
grandfather clocks and moonlight.
what is right?
dear god, make me a bird,
send my life far, far, far away from me.
a bird cannot carry another bird.
so we flew anyway,
into the window.
you ask what it means to be a lover.
it means to never look away.
```

### 29. why is touch

- Address: `#why-is-touch`
- Drawings: `29-why-is-touch-1.webp`, `29-why-is-touch-2.webp`, `29-why-is-touch-3.webp`
- Reading: none yet
- Song: **Into the Mystic**, Van Morrison. He's already in the poem: Van Morrison plays as the light goes.
- Find it: https://www.youtube.com/results?search_query=Into+the+Mystic+Van+Morrison

```text
why is touch more impactful than smell, than sound, than language, than song? a hand on a heart: the heart hums against the hand, vibrates, shines, and shakes the soul of each finger. why are fingertips more intimate than lips, and locked eyes deeper than intertwined thighs? the remembrance of skin, the hint of flesh brushed against my chest, the song of woman, soothing and ancient, sings in touch. every touch a circle i am running towards, returning again to origin.

why do green eyes hold the unsaid word, the verb, the temptation to awaken through the scene? where does the color of mother's eyes live in memory? when does the child see the eyes of mother? when i first saw her eyes, the eyes of my mother, did i know they were green? what did green mean when i didn't have language? did i know that the forest was green, the plants green, her green eyes, green? her: weepless, tearless, tearless, tearless green: a kaleidoscope of dancing green gods: fragments of my life reflected on fragments of hers.

unanswer these questions, unanswer, the way skin holds warmth after the hand is gone, an unanswered touch: the heat of the touch with me long after the flame has gone, long after the word is gone, long after all that was green is green again.

ever held a healer, she says, black boots crunching dead leaves as she walks, climbs over trees. she asks me, she asks me, she asks me: if i hate haikus too, and why i lift her closer to me than close. she walks fast to arrive before the sun leaves.

on the hill, a man plays the shofar; my fate is sealed, and i follow her green eyes to the hill and the city appears like a drive-in movie, like a make-out spot, like a dream. hold me, she doesn't say, but i will, i will, and the ancient song sings against the city, the sun gone now, the lights of the city bright, the forest dark, the shofar blows. so engulf me, hold me, see what the heart feels like when the city shines and the light goes away away away as van morrison plays and the gypsy soul becomes a nightingale.

the man on the hill hands me a bible. she is afraid now, curious now, heartfelt now; i remind the man of someone he knew. the world is ending, he says, in march, so if you love her say the words, he implores me, make right with god.

in the dark we fly in the forest, not falling or rising but searching for something, a path or a reason to fall into each other or fall for each other: this is as close as i've come to singing, she says, as we arrive. i'm a pessimist, she says, eyes glowing, i mean, she says, i mean, and i lost her words.

the shofar blows and closer i am to her, closer still, over dead trees and dry leaves, and i'll make a reason to be closer to her still, so close i can't breathe, so close i won't need to.
```

### 30. breath most holy

- Address: `#breath-most-holy`
- Drawings: `30-breath-most-holy-1.webp`
- Reading: none yet
- Song: **Chasing Cars**, Snow Patrol. Lying still, nearly nothing happening, everything felt.
- Find it: https://www.youtube.com/results?search_query=Chasing+Cars+Snow+Patrol

```text
breath most holy, breath most pure;
a step closer, a step nearer;
in the weeping body, a prayer yearns to grow;
half asleep i slumber, a broken man made whole.
```

### 31. when you sing

- Address: `#when-you-sing`
- Drawings: `31-when-you-sing-1.webp`
- Reading: none yet
- Song: **The Promise**, Tracy Chapman. One voice, very little else. Five lines need the room.
- Find it: https://www.youtube.com/results?search_query=The+Promise+Tracy+Chapman

```text
when you sing
the sea remembers
why it's lonely
and the moon
forgets its shame.
```

### 32. the feeling type

- Address: `#the-feeling-type`
- Drawings: `32-the-feeling-type-1.webp`
- Reading: none yet
- Song: **Man in the Mirror**, Michael Jackson. She asks the mirror a question. So does he.
- Find it: https://www.youtube.com/results?search_query=Man+in+the+Mirror+Michael+Jackson

```text
jazz and books and all that's sad
doesn't interest you;
you insist on a newspaper.
i want to feel the pages, you say,
feel the ink.
i've never known you
as the feeling type.
you borrowed my quarter for the phone.
gotta date, can't be late,
you'd say,
the girl of my day.
standing naked, hair up,
humming,
asking the mirror
am i beautiful
and knowing the answer.
silk looks good off me,
you'd say.
love me harder,
you'd say.
and here i am at the typewriter,
ancestors from detroit,
of immigrants,
of brick builders,
of ruined cities rebuilt,
and you
in the next room, singing,
ink still on your hands.
```

### 33. how she became wind

- Address: `#how-she-became-wind`
- Drawings: `33-how-she-became-wind-1.webp`
- Reading: none yet
- Song: **Please Forgive Me**, David Gray. Helplessly in love with someone who never asked to be the poem.
- Find it: https://www.youtube.com/results?search_query=Please+Forgive+Me+David+Gray

```text
it's just a little light, right?
i mean, a little light can't be all that.
the unread mark, the blue mark i crave,
delights me. i look in the dark.
and i look again.
some part of me still hopes
it'll be you greeting me:
i'd rather be an oak tree
than the subject of your poem, she says,
and goes back to peeling her kinnow,
as if the tree had more choice than the poem,
as if roots could make a home of elsewhere
even the wildflower won't stay,
so how could you,
the indelicate, the indestructible,
settle for a gaze,
settle for mine,
settle for seen
settle? she thinks not.
in the days before the years change
she's learned that even the moon can make a rainbow,
and if she's still enough, long enough,
to let the little light go,
the wind will blow through her:
an ever-present lover
who never pursues
```

import streamlit as st

@st.cache_data
def get_timeline_data():
    return {
        "Prehistory": {
            "period": "Before 3000 BCE",
            "color": "#8B4513",
            "events": [
                {"year": "50,000 BCE", "title": "Divje Babe Bone Flute", "desc": "Perforated cave bear femur — possibly Neanderthal music-making", "icon": "🦴"},
                {"year": "40,000 BCE", "title": "Geißenklösterle Flutes", "desc": "Vulture bone & mammoth ivory flutes — earliest definitive instruments", "icon": "🎶"},
                {"year": "35,000 BCE", "title": "Cave Acoustics", "desc": "Decorated chambers at Lascaux, Chauvet correlate with resonant zones", "icon": "🏔️"},
                {"year": "60,000 BCE", "title": "Hyoid Bone Evidence", "desc": "Kebara 2 Neanderthal hyoid indicates complex vocalization capacity", "icon": "🗣️"}
            ],
            "instruments": ["Voice", "Bone flutes", "Percussion stones", "Shell trumpets"],
            "economy": "Gift economy — music as social bonding, no monetary value",
            "neuroscience": "Oxytocin release during group singing strengthens tribal cohesion"
        },
        "Ancient Civilizations": {
            "period": "3000 BCE – 500 CE",
            "color": "#CD853F",
            "events": [
                {"year": "2600 BCE", "title": "Standard of Ur", "desc": "Pictograms depict musicians playing lyres in Sumerian culture", "icon": "🏛️"},
                {"year": "2300 BCE", "title": "Enheduanna", "desc": "First known named composer — Akkadian priestess of moon god hymns", "icon": "👑"},
                {"year": "1450 BCE", "title": "Hurrian Songs", "desc": "Oldest decipherable melody — hymn to Nikkal with detailed notation", "icon": "📜"},
                {"year": "500 BCE", "title": "Pythagorean Harmonics", "desc": "Mathematical relationships between pitch and string length discovered", "icon": "🔢"},
                {"year": "200 BCE", "title": "Hydraulis Organ", "desc": "Water-powered pipe organ entertains Roman amphitheater audiences", "icon": "🎹"}
            ],
            "instruments": ["Lyre", "Aulos", "Kithara", "Hydraulis", "Sistrum"],
            "economy": "Temple & palace patronage — professional musicians as court servants",
            "neuroscience": "Music-ethos doctrine: different modes believed to morally influence listeners"
        },
        "Medieval Era": {
            "period": "500–1400 CE",
            "color": "#4A0080",
            "events": [
                {"year": "600 CE", "title": "Gregorian Chant Codification", "desc": "Pope Gregory I systematizes liturgical plainsong", "icon": "⛪"},
                {"year": "900 CE", "title": "Organum Birth", "desc": "First polyphony — simultaneous independent melodic lines", "icon": "🎼"},
                {"year": "1025 CE", "title": "Guido of Arezzo", "desc": "Staff notation, solmization (ut-re-mi), mensural rhythm invented", "icon": "📝"},
                {"year": "1160 CE", "title": "Notre Dame School", "desc": "Léonin & Pérotin elevate polyphonic complexity", "icon": "🕍"},
                {"year": "1320 CE", "title": "Ars Nova", "desc": "Guillaume de Machaut introduces proportional notation & isorhythm", "icon": "⚜️"}
            ],
            "instruments": ["Organ", "Vielle", "Rebec", "Lute", "Hurdy-gurdy"],
            "economy": "Church monopoly on music education; wandering minstrels (jongleurs) perform for coins",
            "neuroscience": "Chant induces alpha brain waves — meditative states conducive to prayer"
        },
        "Renaissance": {
            "period": "1400–1600 CE",
            "color": "#DAA520",
            "events": [
                {"year": "1450", "title": "Gutenberg's Press", "desc": "Printing revolution begins — music will soon be mass-disseminated", "icon": "📚"},
                {"year": "1501", "title": "Petrucci's Odhecaton", "desc": "First printed collection of polyphonic music — democratization begins", "icon": "📖"},
                {"year": "1550", "title": "Madrigal Explosion", "desc": "Secular polyphonic form spreads across Italy and England", "icon": "🎭"},
                {"year": "1580", "title": "Venetian Polychoral", "desc": "Multiple choirs in St. Mark's Basilica create spatial sound", "icon": "🏰"}
            ],
            "instruments": ["Lute", "Harpsichord", "Violin family", "Recorder", "Crumhorn"],
            "economy": "Sheet music publishing emerges; amateur music-making marks social status",
            "neuroscience": "Word painting activates language and music networks simultaneously"
        },
        "Baroque Era": {
            "period": "1600–1750 CE",
            "color": "#8B0000",
            "events": [
                {"year": "1607", "title": "Monteverdi's L'Orfeo", "desc": "First masterpiece of opera — stile rappresentativo", "icon": "🎭"},
                {"year": "1685", "title": "Bach & Handel Born", "desc": "Two giants of the era transform Western music", "icon": "👶"},
                {"year": "1700", "title": "Cristofori's Piano", "desc": "Bartolomeo Cristofori invents the fortepiano in Florence", "icon": "🎹"},
                {"year": "1722", "title": "The Well-Tempered Clavier", "desc": "Bach demonstrates equal temperament across all 24 keys", "icon": "🎹"},
                {"year": "1741", "title": "Messiah Premiere", "desc": "Handel's oratorio becomes instant classic in Dublin", "icon": "🎼"}
            ],
            "instruments": ["Harpsichord", "Baroque violin", "Traverso flute", "Natural trumpet", "Viola da gamba"],
            "economy": "Public concerts emerge; opera as commercial enterprise; music publishing grows",
            "neuroscience": "Baroque tempo (~60 BPM) matches resting heart rate — induces relaxation"
        },
        "Classical Era": {
            "period": "1750–1827 CE",
            "color": "#4169E1",
            "events": [
                {"year": "1759", "title": "Haydn's Symphony No. 1", "desc": "Father of the symphony establishes four-movement form", "icon": "🎵"},
                {"year": "1787", "title": "Mozart's Don Giovanni", "desc": "Opera buffa reaches perfection in Prague", "icon": "🎭"},
                {"year": "1804", "title": "Beethoven's Eroica", "desc": "Symphony No. 3 breaks classical conventions, launches Romanticism", "icon": "⚡"},
                {"year": "1814", "title": "Metronome Invented", "desc": "Maelzel's device standardizes tempo markings", "icon": "⏱️"},
                {"year": "1824", "title": "Ninth Symphony", "desc": "Beethoven's 'Ode to Joy' — choral symphony revolution", "icon": "🌟"}
            ],
            "instruments": ["Fortepiano", "Classical guitar", "Clarinet", "French horn", "Timpani"],
            "economy": "Concert halls as public institutions; sheet music sales boom; music teachers in demand",
            "neuroscience": "Sonata form creates expectation-reward cycles activating dopamine pathways"
        },
        "Romantic Era": {
            "period": "1827–1900 CE",
            "color": "#DC143C",
            "events": [
                {"year": "1830", "title": "Berlioz's Symphonie Fantastique", "desc": "Programmatic symphony with opium dream narrative", "icon": "💭"},
                {"year": "1842", "title": "Vienna Philharmonic Founded", "desc": "First self-governing orchestra — musicians as stakeholders", "icon": "🎻"},
                {"year": "1859", "title": "Wagner's Tristan Chord", "desc": "Harmonic revolution dissolves traditional tonality", "icon": "🎼"},
                {"year": "1877", "title": "Edison's Phonograph", "desc": "'Mary Had a Little Lamb' — first recorded sound", "icon": "📻"},
                {"year": "1888", "title": "Berliner's Gramophone", "desc": "Flat discs replace cylinders — mass production possible", "icon": "💿"}
            ],
            "instruments": ["Modern piano", "Valve brass", "Saxophone", "Wagner tuba", "Concert harp"],
            "economy": "Star virtuoso system (Liszt, Paganini); piano manufacturing industry; global sheet music trade",
            "neuroscience": "Romantic chromaticism creates prolonged tension-resolution — heightened emotional arousal"
        },
        "Recording Age": {
            "period": "1900–2000 CE",
            "color": "#2F4F4F",
            "events": [
                {"year": "1925", "title": "Electrical Recording", "desc": "Microphone-based recording reveals full frequency spectrum", "icon": "🎙️"},
                {"year": "1948", "title": "LP Record", "desc": "Columbia introduces 33⅓ RPM long-playing vinyl", "icon": "💿"},
                {"year": "1963", "title": "Cassette Tape", "desc": "Philips compact cassette enables home recording", "icon": "📼"},
                {"year": "1982", "title": "Compact Disc", "desc": "Digital audio promises 'perfect sound forever'", "icon": "💿"},
                {"year": "1999", "title": "Napster", "desc": "Peer-to-peer sharing decimates $14B CD industry", "icon": "💻"},
                {"year": "2001", "title": "iPod & iTunes", "desc": "Apple legitimizes digital music consumption", "icon": "🍎"}
            ],
            "instruments": ["Electric guitar", "Synthesizer", "Drum machine", "Sampler", "MIDI controller"],
            "economy": "Recorded music peaks at $14.6B (1999), collapses to $6.3B (2009); live music rises",
            "neuroscience": "Multi-track recording enables impossible acoustic experiences — brain processes as 'hyper-real'"
        },
        "Streaming Era": {
            "period": "2006–Present",
            "color": "#00CED1",
            "events": [
                {"year": "2006", "title": "Spotify Founded", "desc": "Freemium streaming model pioneered in Sweden", "icon": "🎧"},
                {"year": "2015", "title": "Streaming Dominance", "desc": "Streaming becomes primary revenue source globally", "icon": "📊"},
                {"year": "2020", "title": "Pandemic Pivot", "desc": "Virtual concerts and livestreaming explode", "icon": "🏠"},
                {"year": "2022", "title": "Suno AI Launched", "desc": "Text-to-music generation democratizes creation", "icon": "🤖"},
                {"year": "2024", "title": "RIAA vs. Suno/Udio", "desc": "Landmark AI copyright lawsuits filed", "icon": "⚖️"},
                {"year": "2025", "title": "$31.7B Global Revenue", "desc": "11th consecutive year of growth; 837M subscribers", "icon": "💰"}
            ],
            "instruments": ["DAW software", "Virtual instruments", "AI generators", "Spatial audio", "Blockchain"],
            "economy": "Access over ownership; $22B streaming revenue (69.6% of total); vinyl resurgence (+13.7%)",
            "neuroscience": "Algorithmic curation creates personalized dopamine loops; infinite scroll of musical discovery"
        },
        "AI Future": {
            "period": "2025–2035+",
            "color": "#FF1493",
            "events": [
                {"year": "2026", "title": "Licensed AI Partnerships", "desc": "Warner/Universal settle with Suno/Udio for legal AI music", "icon": "🤝"},
                {"year": "2028", "title": "Neural Music Interfaces", "desc": "Brain-computer links enable thought-to-melody composition", "icon": "🧠"},
                {"year": "2030", "title": "1.15B Subscribers", "desc": "Goldman Sachs projects global streaming saturation", "icon": "📈"},
                {"year": "2032", "title": "Holographic Concerts", "desc": "Photorealistic AI performers tour globally", "icon": "👤"},
                {"year": "2035", "title": "$200B Industry", "desc": "Total music economy doubles from current $105B", "icon": "🚀"}
            ],
            "instruments": ["Neural synthesizers", "Quantum audio", "Biometric composers", "Holographic stages", "Emotion-responsive AI"],
            "economy": "AI-augmented creation; superfan monetization; emerging markets (68% of new subscribers)",
            "neuroscience": "Gamma-band stimulation paired with music for cognitive enhancement; music as clinical prescription"
        }
    }

@st.cache_data
def get_economic_data():
    return {
        "Year": [1999, 2005, 2010, 2015, 2020, 2022, 2023, 2024, 2025, 2030, 2035],
        "Recorded Music ($B)": [14.6, 12.0, 15.0, 15.0, 21.6, 26.2, 28.6, 29.8, 31.7, 45.0, 65.0],
        "Live Music ($B)": [8.0, 12.0, 18.0, 25.0, 15.0, 35.0, 42.0, 55.0, 65.0, 85.0, 120.0],
        "Publishing ($B)": [4.0, 4.5, 5.0, 6.0, 7.0, 8.0, 8.5, 9.0, 9.5, 13.0, 18.9],
        "Total Industry ($B)": [26.6, 28.5, 38.0, 46.0, 43.6, 69.2, 79.1, 93.8, 106.2, 143.0, 203.9]
    }

@st.cache_data
def get_regional_data():
    return {
        "Region": ["North America", "Europe", "Asia", "Latin America", "MENA", "Sub-Saharan Africa", "Oceania"],
        "2025 Revenue ($B)": [11.2, 8.5, 6.8, 2.8, 0.9, 0.6, 0.9],
        "Growth Rate (%)": [4.2, 5.1, 10.9, 17.1, 15.2, 15.2, 3.8],
        "Subscribers (M)": [185, 142, 280, 95, 35, 28, 72]
    }

@st.cache_data
def get_neuro_data():
    return {
        "Condition": ["Alzheimer's", "Parkinson's", "Depression", "Stroke Recovery", "Autism", "Chronic Pain", "Anxiety"],
        "Effectiveness Score": [0.72, 0.68, 0.65, 0.61, 0.58, 0.55, 0.70],
        "Studies Count": [45, 38, 52, 29, 33, 41, 48],
        "Mechanism": ["Memory network preservation", "Rhythmic entrainment", "Dopamine modulation", 
                      "Neuroplasticity enhancement", "Social engagement", "Endorphin release", "Cortisol reduction"]
    }

@st.cache_data
def get_ai_timeline():
    return {
        "Event": ["Suno Founded", "Udio Launched", "RIAA Lawsuits", "UMG-Udio Settlement", 
                  "Warner-Suno Deal", "EU AI Act Enforcement", "Sony Litigation Active"],
        "Date": ["2022-08", "2023-04", "2024-06", "2025-10", "2025-11", "2025-08", "2025-12"],
        "Type": ["Launch", "Launch", "Legal", "Settlement", "Partnership", "Regulation", "Litigation"],
        "Impact": [8, 7, 10, 9, 9, 8, 7]
    }

import json
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "data" / "movies.json"

extra_movies = [
    {
        "id": 65,
        "title": "Love Actually",
        "year": 2003,
        "genre": "Romance / Comedy / Rom-Com",
        "rating": 7.6,
        "runtime": "2h 15m",
        "director": "Richard Curtis",
        "cast": "Hugh Grant, Martine McCutcheon, Liam Neeson, Keira Knightley",
        "poster": "https://image.tmdb.org/t/p/w500/7QPeVf0Qnph27fggn280wB1B4s3.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/8Z0p0yE8dGq3D4fQjP7L9B1a2z4.jpg",
        "overview": "Follows the lives of eight very different couples in dealing with their love lives in various loosely interrelated tales all set during a frantic month before Christmas in London.",
        "tags": "romance rom-com Christmas London holiday love cue cards airport reunion ensemble comedy Richard Curtis"
    },
    {
        "id": 66,
        "title": "The Holiday",
        "year": 2006,
        "genre": "Romance / Comedy / Rom-Com",
        "rating": 6.9,
        "runtime": "2h 16m",
        "director": "Nancy Meyers",
        "cast": "Cameron Diaz, Kate Winslet, Jude Law, Jack Black",
        "poster": "https://image.tmdb.org/t/p/w500/5Wv0Y4tQ1F6t3a1s0u9w8v7x6y5.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg",
        "overview": "Two women troubled with guy-problems swap homes in each other's countries, where they each meet a local guy and fall in love.",
        "tags": "romance rom-com house swap cottage snowy England Los Angeles Jack Black Jude Law cozy Christmas cozy Meyers"
    },
    {
        "id": 67,
        "title": "Midnight in Paris",
        "year": 2011,
        "genre": "Romance / Comedy / Fantasy",
        "rating": 7.7,
        "runtime": "1h 34m",
        "director": "Woody Allen",
        "cast": "Owen Wilson, Rachel McAdams, Marion Cotillard",
        "poster": "https://image.tmdb.org/t/p/w500/4wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/xJHokMbljvjADYdit5fK5VQsXEG.jpg",
        "overview": "While on a trip to Paris with his fiancée's family, a nostalgic screenwriter finds himself mysteriously going back to the 1920s every day at midnight.",
        "tags": "romance comedy time travel Paris 1920s Hemingway Fitzgerald nostalgic charming art writers"
    },
    {
        "id": 68,
        "title": "Bridget Jones's Diary",
        "year": 2001,
        "genre": "Romance / Comedy / Rom-Com",
        "rating": 6.8,
        "runtime": "1h 37m",
        "director": "Sharon Maguire",
        "cast": "Renée Zellweger, Colin Firth, Hugh Grant",
        "poster": "https://image.tmdb.org/t/p/w500/6wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/s3TBrRGB1iav7gFOCNx3H31MoES.jpg",
        "overview": "A British woman is determined to improve herself while she looks for love in a year in which she keeps a personal diary.",
        "tags": "romance rom-com diary London Mark Darcy Colin Firth Hugh Grant blue soup Christmas jumper hilarious"
    },
    {
        "id": 69,
        "title": "Amélie",
        "year": 2001,
        "genre": "Romance / Comedy / Whimsical",
        "rating": 8.3,
        "runtime": "2h 02m",
        "director": "Jean-Pierre Jeunet",
        "cast": "Audrey Tautou, Mathieu Kassovitz, Rufus",
        "poster": "https://image.tmdb.org/t/p/w500/kKVc8fH6m0a9s8d7f6g5h4j3k2.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/7u3fhRwF6Nt8vY87WfG3L6L0xX9.jpg",
        "overview": "Amélie is an innocent and naive girl in Paris with her own sense of justice. She decides to help those around her and, along the way, discovers love.",
        "tags": "romance whimsical Paris Montmartre photo booth skipping stones French Audrey Tautou eccentric sweet heart"
    },
    {
        "id": 70,
        "title": "Always Be My Maybe",
        "year": 2019,
        "genre": "Romance / Comedy / Rom-Com",
        "rating": 6.8,
        "runtime": "1h 41m",
        "director": "Nahnatchka Khan",
        "cast": "Ali Wong, Randall Park, Keanu Reeves",
        "poster": "https://image.tmdb.org/t/p/w500/8wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/ilRyAZwNpHCUyqNOflSdnZeaLMi.jpg",
        "overview": "Childhood sweethearts Sasha and Marcus have a falling out and don't speak for 15 years. But when Sasha reconnects with Marcus in San Francisco, sparks fly.",
        "tags": "romance rom-com childhood sweethearts chef San Francisco Keanu Reeves cameo food music funny"
    },
    {
        "id": 71,
        "title": "To All the Boys I've Loved Before",
        "year": 2018,
        "genre": "Romance / Comedy / Teen Rom-Com",
        "rating": 7.1,
        "runtime": "1h 39m",
        "director": "Susan Johnson",
        "cast": "Lana Condor, Noah Centineo, Janel Parrish",
        "poster": "https://image.tmdb.org/t/p/w500/9wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/y2A01e23z4Ksf0d4fQjP7L9B1.jpg",
        "overview": "A teenage girl's secret love letters are exposed and wreak havoc on her love life when they are mailed out to her former crushes.",
        "tags": "romance rom-com fake dating high school love letters Peter Kavinsky sweet charming teen romance"
    },
    {
        "id": 72,
        "title": "Rye Lane",
        "year": 2023,
        "genre": "Romance / Comedy / Rom-Com",
        "rating": 7.2,
        "runtime": "1h 22m",
        "director": "Raine Allen-Miller",
        "cast": "David Jonsson, Vivian Oparah, Poppy Allen-Quarmby",
        "poster": "https://image.tmdb.org/t/p/w500/1wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/e2D1kF0p0Z3r5e2R2z4J7K7L9M1.jpg",
        "overview": "Two twenty-somethings reeling from bad breakups connect over the course of an eventful day in South London.",
        "tags": "romance rom-com London walk and talk vibrant visual style breakup healing charming modern love"
    },
    {
        "id": 73,
        "title": "Game Night",
        "year": 2018,
        "genre": "Comedy / Mystery / Action",
        "rating": 7.0,
        "runtime": "1h 40m",
        "director": "John Francis Daley, Jonathan Goldstein",
        "cast": "Jason Bateman, Rachel McAdams, Kyle Chandler, Jesse Plemons",
        "poster": "https://image.tmdb.org/t/p/w500/2wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/fm6K9vYI7vdEN39HaAY2HaZ2Te8.jpg",
        "overview": "A group of friends who meet regularly for game nights find themselves entangled in a real-life mystery when the shady brother of one is kidnapped.",
        "tags": "comedy game night mystery kidnapping Jesse Plemons dog hilarious action Rachel McAdams witty"
    },
    {
        "id": 74,
        "title": "Tropic Thunder",
        "year": 2008,
        "genre": "Comedy / Action / Satire",
        "rating": 7.1,
        "runtime": "1h 47m",
        "director": "Ben Stiller",
        "cast": "Ben Stiller, Jack Black, Robert Downey Jr., Tom Cruise",
        "poster": "https://image.tmdb.org/t/p/w500/3wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/wzJRB4MKi3yK138b053ssjQIxm9.jpg",
        "overview": "Through a series of freak occurrences, a group of actors shooting a big-budget war movie are forced to become the soldiers they are portraying.",
        "tags": "comedy Hollywood satire jungle war movie Les Grossman Tom Cruise Robert Downey Jr Ben Stiller hilarious"
    },
    {
        "id": 75,
        "title": "Ferris Bueller's Day Off",
        "year": 1986,
        "genre": "Comedy / Cult Classic",
        "rating": 7.8,
        "runtime": "1h 43m",
        "director": "John Hughes",
        "cast": "Matthew Broderick, Alan Ruck, Mia Sara",
        "poster": "https://image.tmdb.org/t/p/w500/4wBVgV9m1w0a8s7d6f5g4h3j2k2.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/xOMo8BRK7PfcJv9JCnx7s5hj0x2.jpg",
        "overview": "A high school wise guy is determined to have a day off from school, despite what the Principal thinks, accompanied by his best friend and girlfriend.",
        "tags": "comedy ditching school Chicago parade Ferrari Matthew Broderick 80s classic John Hughes fun"
    },
    {
        "id": 76,
        "title": "The Conjuring",
        "year": 2013,
        "genre": "Horror / Supernatural / Mystery",
        "rating": 7.5,
        "runtime": "1h 52m",
        "director": "James Wan",
        "cast": "Vera Farmiga, Patrick Wilson, Lili Taylor",
        "poster": "https://image.tmdb.org/t/p/w500/5wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/dqK9Hag1054tghRQSqLSfrkvQnA.jpg",
        "overview": "Paranormal investigators Ed and Lorraine Warren work to help a family terrorized by a dark presence in their farmhouse.",
        "tags": "horror haunted house paranormal Warrens demon possession exorcism clap clap game James Wan"
    },
    {
        "id": 77,
        "title": "Midsommar",
        "year": 2019,
        "genre": "Horror / Folk Horror / Psychological",
        "rating": 7.1,
        "runtime": "2h 28m",
        "director": "Ari Aster",
        "cast": "Florence Pugh, Jack Reynor, Vilhelm Blomgren",
        "poster": "https://image.tmdb.org/t/p/w500/6wBVgV9m1w0a8s7d6f5g4h3j2k2.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/suaEOtk1N1sgg2MTM7oZd2cfVp3.jpg",
        "overview": "A couple travels to Northern Europe to visit a rural hometown's fabled Swedish mid-summer festival, which quickly devolves into an increasingly violent pagan cult.",
        "tags": "horror folk horror daylight cult Sweden May Queen flowers ritual psychological grief Ari Aster"
    },
    {
        "id": 78,
        "title": "Nightcrawler",
        "year": 2014,
        "genre": "Crime / Drama / Psychological Thriller",
        "rating": 7.8,
        "runtime": "1h 57m",
        "director": "Dan Gilroy",
        "cast": "Jake Gyllenhaal, Rene Russo, Riz Ahmed",
        "poster": "https://image.tmdb.org/t/p/w500/7wBVgV9m1w0a8s7d6f5g4h3j2k1.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/hZkgoQYus5vegHoetLkCJzb17zJ.jpg",
        "overview": "When Louis Bloom, a con man desperate for work, muscles into the world of L.A. crime journalism, he blurs the line between observer and participant.",
        "tags": "crime psychological thriller nocturnal Los Angeles freelance crime journalism sociopath Jake Gyllenhaal"
    },
    {
        "id": 79,
        "title": "Sicario",
        "year": 2015,
        "genre": "Crime / Action / Thriller",
        "rating": 7.7,
        "runtime": "2h 01m",
        "director": "Denis Villeneuve",
        "cast": "Emily Blunt, Benicio del Toro, Josh Brolin",
        "poster": "https://image.tmdb.org/t/p/w500/8wBVgV9m1w0a8s7d6f5g4h3j2k2.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/ba4Vu0mKspv9d0m1W0yM5aXF71l.jpg",
        "overview": "An idealistic FBI agent is enlisted by a government task force to aid in the escalating war against drugs at the border between the U.S. and Mexico.",
        "tags": "crime cartel drug war border Juarez Alejandro Benicio del Toro tension FBI tactical Villeneuve"
    },
    {
        "id": 80,
        "title": "Spider-Man: Into the Spider-Verse",
        "year": 2018,
        "genre": "Animation / Action / Sci-Fi",
        "rating": 8.4,
        "runtime": "1h 57m",
        "director": "Bob Persichetti, Peter Ramsey, Rodney Rothman",
        "cast": "Shameik Moore, Jake Johnson, Hailee Steinfeld",
        "poster": "https://image.tmdb.org/t/p/w500/iiZZdoQBEYBv6id8su7ImL0oCbD.jpg",
        "backdrop": "https://image.tmdb.org/t/p/w1280/tmU7GeKVybMWF92vGZSDTMKhit3.jpg",
        "overview": "Teen Miles Morales becomes the new Spider-Man and must join other Spider-Heroes from different parallel dimensions to stop a threat to all reality.",
        "tags": "animation superhero multiverse Miles Morales leap of faith comic book style hip hop Brooklyn"
    }
]

with open(DATASET, 'r', encoding='utf-8') as f:
    existing = json.load(f)

existing_ids = set(m['id'] for m in existing)
for m in extra_movies:
    if m['id'] not in existing_ids:
        existing.append(m)

with open(DATASET, 'w', encoding='utf-8') as f:
    json.dump(existing, f, indent=2)

print(f"Total movies now in movies.json: {len(existing)}")


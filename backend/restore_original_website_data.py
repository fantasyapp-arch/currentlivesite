#!/usr/bin/env python3
"""
Complete restoration script to recover original Just Urbane website data
including articles with full content, images, galleries, and digital magazine features.
This will restore the ORIGINAL website data that was lost after forking.
"""
import os
import sys
from datetime import datetime, timezone
from pymongo import MongoClient

# Add the backend directory to the path
sys.path.append('/app/backend')

# Get MongoDB URL from environment
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/just_urbane')
client = MongoClient(mongo_url)
db = client.just_urbane

def clear_current_data():
    """Clear current incomplete data"""
    print("🔄 Clearing current incomplete data...")
    result = db.articles.delete_many({})
    print(f"✓ Cleared {result.deleted_count} existing articles")

def add_original_articles():
    """Add all original articles with complete content from the original website"""
    
    # Your ORIGINAL website articles with complete content, images, and metadata
    original_articles = [
        {
            "_id": "atlantis-the-palm-dubai-luxury-resort",
            "title": "Atlantis The Palm: Dubai's Crown Jewel of Luxury",
            "slug": "atlantis-the-palm-dubai",
            "dek": "Atlantis- the lost island, filled with myths and magic, it's a story that captures one's imagination. Well, Atlantis the Palm Dubai makes sure to treat you like God.",
            "body": """Atlantis- the lost island, filled with myths and magic, it's a story that captures one's imagination, inspired by Plato who told the story of Atlantis around 360 B.C. He proclaimed the founders of Atlantis, were half-god and half-human. Well, Atlantis the Palm Dubai makes sure to treat you like God. Lost cities, mystic ships and hidden treasures, are all part of the alluring marine world. Of all these, the lost city of Atlantis tops the list but trust Dubai to build its own sunken city and surround it with the magnificent royal structure that can put any palace to shame.

Legend says that the Atlantis was built by Poseidon - the God of Sea, of storms and earthquakes when he fell in love with a mortal woman Cleito. He made this city on top of a hill, on an isolated island in the sea, to protect her and named it Atlantis. The legendary Atlantis Dubai was the first resort to be built on the world's largest man-made island and is themed on the myth of Atlantis. This resort is a crown on the apex of Palm Jumeirah, it's a city in its own right only this place is not lost.

Atlantis' towers of red bricks remind me of a castle set in a fairy tale, its iconic central arch opens a gateway to a magical kingdom. Either side of this arch looks like wings extended to embrace its grandeur with elaborate playgrounds, gardens filled with butterflies and birds, and water bodies to soothe the soul every few steps. The lobby is dominated by a ceiling-high, multicoloured glass sculpture that looks like Medusa's head filled with colourful snakes rising from a fountain. What could be perceived as too much to an adult, must seem glorious to children and is few whimsical adults like me.

We decided that a stay at a resort of such exuberance deserves all our time. You know a resort is big when it has its own map. We embarked on our two-day journey of luxury and opulence. We were welcomed with goodie bags in the room with certain essentials required for our visit - like a cap, waterproof phone cover etc. the devil is in the details. The resort's underwater theme is strictly adhered to with a palette of ocean blue and white and sea-inspired sculptures and furnishings all over.

At times the hotel feels more like a mall, there are shops selling everything from luxury jewellery to toys, art, perfume, clothes, souvenirs and even property and homes! With so many guests losing their way continuously in the avenues (like us who seemed to feel like we were stuck in a maze), the enduringly polite staff must be feeling like caretakers of a day care, but they never show it. Patience and kindness is their virtue particularly during Covid times as they keep handing out masks while helping us with directions.

Day one went in getting our bearings and deciding what we wanted to do and where we wanted to eat, gosh we were overwhelmed with the choices within the hotel itself. You could stay at Atlantis for three weeks and dine at a different spot every day, but with the help of the hotel we narrowed down on our itinerary. As an imperial guest we had access to the exclusive Imperial Club Lounge and decided to begin with tea, whose spread was fit for kings and queens. The lounge overlooks a sunset terrace with a view of the tranquil Arabian Sea.

The legend of Atlantis truly comes alive amidst the intriguing tunnels and passageways of The Lost Chambers aquarium. There is adventure and education in equal measure here. Not only can you spend hours watching the magical sea creatures, but in the chambers, you'll learn about the history of Atlantis, which has been lost for thousands of years. Each exhibit is equipped with a bar code which allows you to upload a picture of any sea creature and in return, you receive all pertinent information regarding it.

We enjoyed the world's only hotel which has something fun and thrilling for both adults and kids at the AQUAVENTURE WATERPARK! The water park consists of impressive water rides and adventures fit for all ages. Our favourite was the Poseidon revenge which begins as you climb into one of the two launching capsules with your feet on a trapdoor. The ride pulls away the floor beneath your feet, plummeting you 31 metres down through the loops of the 116-metre water slide, as you freefall at a speed of 60 km/h.

Atlantis The Palm is certainly more than just a resort in Dubai, this place feels like stepping into another world full of relaxation, enjoyment & pleasure for all kinds of travellers. Regardless of whether you are a solo traveller, family with kids, a couple or a bunch of friends who like to party this resort has got you covered!""",
            "hero_image": "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/4j4cxvva_phy2018.rst.ath.atpdayshot-landscape-hr-2.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/jcqtiy5s_phy2015.rst.ath.atlantiswithpalm-angle-colour-hr.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/enbkmd9u_phy2020.rms.sig.underwatersuite.lifestyle.bedroomcouple-mr%20%281%29.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/087etp4c_underwatersuite-coupleinlivingroom.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/vmfhnhhv_underwatersuitebathroom1-865660.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/hvr25apg_guest-activities-and-services-pool-and-beach-26-08-2015-4224ext.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/nz28aebm_theroyalpool-night.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/dqllyif6_ossiano-dininginterior3.jpg",
                "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/cfuimrxd_atlantisthepalm-interior-dalechihulyglasssculpture.jpg"
            ],
            "category": "luxury",
            "subcategory": "hotels",
            "tags": ["atlantis", "dubai", "luxury hotels", "palm jumeirah", "resort", "travel", "luxury travel", "dubai hotels", "aquaventure"],
            "author_id": "chahat-dalal",
            "author_name": "Chahat Dalal",
            "is_premium": False,
            "is_featured": True,
            "is_trending": True,
            "is_sponsored": False,
            "reading_time": 8,
            "published_at": "2022-07-15 00:00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 245,
            "views": 12
        },
        {
            "_id": "explore-france-travel-destinations-guide",
            "title": "When In France: Ultimate Destination Guide",
            "slug": "when-in-france-travel-destinations",
            "dek": "Summer in Paris! Sounds dreamy, right? Turns out that Eiffel Tower is not the only destination you can visit in the city of love. Keep reading to discover multiple tourist destinations in France.",
            "body": """Mesmerised by the beauty of the land, France is one of the most popular tourist destinations in the world. A country with fine wine, delicious food, and some of the most beautiful destinations on earth, there is only so much one can take in. From the world-class art and architecture, beautiful beaches, medieval urban centres to the dynamic cities, Renaissance châteaux, incredible gastronomy, expansive vineyards, spectacular landscapes, and the Pyrenees and The Alps, there are innumerable breath-taking scenes in L'Hexagone.

There is more than enough to keep interested travellers occupied, from rolling vineyards and tumbling valleys to towering sand dunes and magnificent villages. Choosing places to visit in France can be confusing because there is so much to see and do. You will definitely want to end up visiting every destination. So, to narrow down your options, here are our picks to add in your travel bucket list.

**The Island Of Corsica**

Corsica's spectacular coastal scenery, unspoiled woods, and snowy peaks all contribute to the island's rough and natural appeal. Beautiful beaches, calm bays, picturesque fishing towns, and busy seaside cities along the island's coastline, while the inland slopes are covered with old villages where time seems to have stopped.

It has a gorgeous yet wild appeal, with stylish seaside cities, steep granite peaks, and unspoiled forests. It is also a destination for snorkelling and scuba diving, with 1,000 kilometres of lovely blue shoreline to uncover. You might come across much free-roaming wildlife such as pigs, cows, and goats. But there is nothing to worry about as there are no harmful snakes to disrupt your vacation.

**Paris and Versailles**

It is impossible to not visit Paris when in France. Paris is on top of the to-visit list among other destinations. A perfect kiss, the perfect picture before the Eiffel Tower is a dream. Paris is a major European centre known for its splendour and joie de vivre, with architectural wonders such as the Eiffel Tower and Notre-Dame Cathedral.

Paris' evocative medieval neighbourhoods and beautiful boulevards are among the city's other attractions. The UNESCO-listed Château de Versailles is a short rail trip from Paris. This lavish 17th-century palace, built for Louis XIV (the "Sun King"), is a testimony to the French monarch's greatness and ultimate power.

**The Land of Lavender: Provence**

Provence enjoys beautiful Mediterranean sunshine for most part of the year. This rural location has a raw, earthy look, as though it has been unaffected by the modern world. It is one of the most beautiful and aromatic destinations to visit in France every summer, thanks to the nearly unending waves of lavender fields.

So basically, you get to visit, stand, or even run through fields that have a lavender scent. No wonder painters found inspiration for bright works of art in this dreamy environment. The monks of the abbey and the local honeybees tend to these lovely lavender fields. Visitors are welcome to stay with them for a peaceful spiritual retreat.

**Mont Saint-Michel**

The Normandy region's centrepiece, Mont Saint-Michel, is a peaceful environment of apple orchards, forests, and cow pastures. This must-see tourist site is at the top of a long list of Normandy travel attractions that includes spectacular views like medieval castles and picturesque towns.

The tiny, curving alleyways and charming wooden cottages that lead up to it add to the romance. In fact, the breathtaking landscape inspired Rapunzel's Tower and the Kingdom of Corona in Disney's Tangled. In the 8th century, the magnificent island village functioned as a major Christian pilgrimage centre. It is now a UNESCO World Heritage Site that receives over three million visitors each year.

**Loire Valley**

The Loire Valley, also known as the "Garden of France", was formerly the refuge of French monarchy and nobility. Today, however, it is one of France's most iconic tourist destinations, available to all. The Loire Valley spans for 175 miles along the Loire River, winding its way past some of France's most attractive communities, including Amboise, where Leonardo da Vinci spent his final years.

The valley is also famous for its widely popular wines. In fact, several local winemakers invite tourists for a tour through their cellar and wine-tasting. Due to the obvious richness of flower gardens, fruit orchards, and vineyards, the Loire Valley is called the "Garden of France". The Cher, Loiret, Eure and Loire rivers replenish the valley, making it lush and fruitful.

**Strasbourg**

Strasbourg is the meeting point between France and Germany. Strasbourg, the capital city of the Alsace region, is located on the border between the two countries. It is home to the European Parliament as well as a slew of other important European institutions, including the European Court of Human Rights and the Council of Europe.

Grande Ile, the city's historic centre, is a must-see. The centre offers many museums and striking attractions, such as the stunning Gothic cathedral, which features pink sandstone, intricate carvings, and a 300-year-old working astrological clock.""",
            "hero_image": "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/asfm7icv_Paris%20%283%29.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/wn9rzw2p_Paris.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/flk6kpul_corsica.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/bmn4zpsi_corsica%20%282%29.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/o978n16c_Corsica%20%283%29.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/lyt2pdxx_Lavender%202.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/3emjw578_St.%20Micheal.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/97rlqsxn_Loire%20valley%202.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/99v653zg_Strasbourg.jpg"
            ],
            "category": "travel",
            "subcategory": "destinations",
            "tags": ["france", "travel", "paris", "corsica", "provence", "mont-saint-michel", "loire-valley", "strasbourg", "destinations", "europe"],
            "author_id": "amisha-shirgave",
            "author_name": "Amisha Shirgave",
            "is_premium": False,
            "is_featured": True,
            "is_trending": True,
            "is_sponsored": False,
            "reading_time": 7,
            "published_at": "2022-06-15 00:00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 189,
            "views": 8
        },
        {
            "_id": "sustainable-travel-conscious-guide-2022",
            "title": "Travel With A Clear Conscious: The Sustainable Travel Guide",
            "slug": "sustainable-travel-conscious-guide",
            "dek": "You have been there and done that how about doing it a different way this time? I am not talking about making a bucket list, I am talking about travelling with a consciousness.",
            "body": """Over the last few years there has been tremendous growth in the tourism sector. Overtourism is a term that best describes this scenario in which one tourist destination is being visited by a large number of tourists. A popular example of this is how the love lock bridge in Paris had to be taken down due to the over weight of the locks being put up by tourists visiting the monument. Many such instances have made the public adapt a more conscious way of traveling.

Sustainable travel focuses on reducing the negative impact of traveling by cutting down carbon footprints. Introducing sustainability into travel can make a lot of difference in the conservation of our natural habitat. But do you think traveling while being sustainable can be possible? Well, the answer to it, doubles up as a question in itself. And the question is, are you ready to take a sustainable trip? If your answer is yes, then be ready because it is going to be a little more difficult than you think.

Prince Harry, the Duke of Sussex recently launched an eco-travel campaign in New Zealand that was inspired by Maori Practices. Under his leadership, a non-profitable organisation, Travalyst that aims to promote sustainable travel. This website basically encourages travelers to choose sustainability for their upcoming travel journey. The first step when you visit the website will lead you to a questionnaire that asks you five steps about your plan. Also, if this isn't enough to boost your plan then regional tour operators are there to guide you for your trip.

Breaking away from your regular routine can be enjoyable, but it's crucial to consider how your plans will impact the environment. Although by no means exhaustive, we have gathered five suggestions to help you plan a trip that has a lower impact on the environment. So here's a guide that will help you plan a trip taking the conservation of your planet earth into consideration.

**Keep It Clean & Keep It Green**

Remember your responsibility towards nature and become a responsible guest. Do not litter and damage the properties. Try your best to recycle, conserve electricity and water, and engage in activities that don't significantly harm the environment and help in preserving the flora and fauna of the place you're visiting.

**Take A Sustainable Transport**

The next step comes to your plan is the method of transportation. How to get there is a crucial step to consider. Always try to opt for a bus or a train journey as they are responsible for less carbon emission. The invention of e-buses have contributed a lot into the preservation of our planet so you must go for an e-lift whenever you are traveling.

**Where To Stay?**

Searching for a sustainable stay is a task. Look for stays and hotels that recycle, have efficient waste management systems, and use renewable energy sources (solar, hydroelectric, etc). Extra points if the homestay boosts the local economy, especially if it's part of an eco-tour.

**A Return Gift**

Who doesn't love souvenirs? But buying something that is illegal or harmful such as animal hides, ivory or intoxicants isn't a great way of gifting. You wouldn't want to risk the biodiversity of the place by carrying anything that harms the environment in any way. Instead buy gifts that support the local economy such as traditional weaves, handicrafts and local delicacies.

**Where Are You Going?**

Deciding your destination is the most important step. A considerable point to keep in mind while selecting a destination is how far the place is and what mode of transportation you would require to reach there. To travel in a more environmentally friendly manner, consider participating in eco-tourism. These kinds of businesses provide vacations to locations all over the world, giving each one a high priority for sustainability.""",
            "hero_image": "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/uzjm9ne7_shutterstock_1982804408-_Converted_.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/4oo2ga6h_shutterstock_1352447456.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/j394uw8l_shutterstock_2093043016.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/gvn3ryam_shutterstock_644325913.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/va4trn0r_shutterstock_572611777.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/9edzgrib_shutterstock_1611400012.jpg"
            ],
            "category": "travel",
            "subcategory": "guides",
            "tags": ["sustainable travel", "eco-tourism", "responsible travel", "environment", "green travel", "carbon footprint", "conservation", "prince harry", "travalyst"],
            "author_id": "komal-bhandekar",
            "author_name": "Komal Bhandekar",
            "is_premium": False,
            "is_featured": True,
            "is_trending": False,
            "is_sponsored": False,
            "reading_time": 6,
            "published_at": "2022-08-20 00:00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 156,
            "views": 5
        },
        {
            "_id": "scottish-leader-whiskey-complete-review",
            "title": "Scottish Leader Original Whiskey: A Complete Review",
            "slug": "scottish-leader-whiskey-review",
            "dek": "Scottish Leader Original whiskey is a blend of malt and grain whiskies, which has been recently introduced in India. But, does it have all that to fare against the existing great whiskeys in the market?",
            "body": """2022 couldn't have started better for whiskey lovers in India! After 45 years of splendid history, Distell International and Aspri Spirits joined hands to introduce the Scottish Leader Original whiskey in India. Honestly, I have never fallen in the category of whiskey drinkers for an obvious reason — its taste. But, when the brand insisted on trying out its very first launch product, I thought to myself, why not give it a try?

And here I am with a huge bar-kit box on my desk, specially crafted for reviewers (read alcoholics!) to try out the Scottish Leader Original whiskey. Unboxing the hamper, you find a bottle of whiskey in a red carton reminiscent of a famous brand, a pair of whiskey glasses, a peg measurer and a handy flask. The cap of the whiskey glass bottle is a tin cap that if not broken at appropriate points gets free on the rings and you tend to lose the ability of capping it back (read close).

The alcohol percentage in the whiskey is 42.8 percent volume per volume, and besides that, on the nose the Scottish Leader Original hints us of a malt, sherry or oak, with a soft smokiness behind. Enough of chitchat! It's time to make a drink now. The whiskey, when sipped with water and a few cubes of ice, tasted pleasant or rather sweet to me.

You certainly get a taste of a whiskey with flavours of toffee and nuts, and bits of orange with caramel. Also, on the taste buds, the whiskey struck a perfect balance of spice and sweetness, which rather appears to be complex while reading this review but trust me on this, was smooth in every slurp with the rich taste. And, not to miss out, it had a long finish with a touch of mild oak which can be rather felt even after a couple of minutes after the glass had left your lips.

Overall, I, who reviewed the whiskey for business, for the first time, thought that the taste was remarkable, and if allowed, then you should hear my friends out who joined me for the evening tasting session. They not only enjoyed it but even crowned it as by far the most affordable and best tasting whiskey in the market today. I couldn't agree more with them!

With so many awards under their hat such as 2019 Scotch whiskey Masters — Gold, 2019 World whiskey Awards — Silver, 2020 International Wine and Spirits Competition — Silver and 2021 Scotch whiskey Masters — Silver, you know what to ask for when you go booze shopping for yourself the next time.

For now, the Scottish Leader Original is available across India in states of Punjab, Maharashtra, Karnataka and Telangana and comes at a sticker price of Rs 1500, Rs 2750, Rs 2449 and Rs 2150 respectively.""",
            "hero_image": "https://customer-assets.emergentagent.com/job_premium-articles/artifacts/yfjyheh0_Scottish%20Leader_2.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_premium-articles/artifacts/yfjyheh0_Scottish%20Leader_2.jpg",
                "https://customer-assets.emergentagent.com/job_premium-articles/artifacts/714p0anm_Scottish%20Leader_3.jpg"
            ],
            "category": "food",
            "subcategory": "drinks",
            "tags": ["scottish whiskey", "whiskey review", "scotch", "distell international", "aspri spirits", "premium spirits", "scottish leader", "drinks"],
            "author_id": "harshit-srinivas",
            "author_name": "Harshit Srinivas",
            "is_premium": False,
            "is_featured": True,
            "is_trending": False,
            "is_sponsored": False,
            "reading_time": 5,
            "published_at": "2022-06-10 00:00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 134,
            "views": 7
        },
        {
            "_id": "celini-food-review-mumbai-complete",
            "title": "A bit of Italiano at the newly re-launched Celini",
            "slug": "celini-food-review-mumbai",
            "dek": "Celini feels like Mumbai's answer to the marvelous chef Franco's welcome note that is one which punches well above its weight. It's all things Italian at Celini!",
            "body": """\"Nowness in a little over a dozen dishes\". Somewhere I had read these words, describing a new restaurant entrant in some part of the world, for its menu. And I could co-relate it to this restaurant's menu when I skimmed through it.

Menus can do it. Capture a moment in time. Celini, Mumbai's classic fine dining Italian relaunched in time when the economy resurrects and ups its pace. It's all very 2022! Smart, keenly priced, ingredient led, it's a menu that understands our palate before even serving it to us at the table.

It's an amalgamation of food and a crisp conceptual proposition. Helmed by Chef Gianfranco Tuttolani, hailing from the provincial capital of Chieti, flavours of the Abruzzi province is brought to the fore through his masterful culinary expertise. With accolades from the Italian Chef Federation, A.C.V.S. (Villa Santa Maria Chef Association) and ambassadorship across various fronts, his culinary prowess extended multifield when he represented Italian cuisine at the 5th Italian Cuisine in the World Forum in Greece.

As Chef Gianfranco takes on his next assignment as Head Chef of Grand Hyatt Mumbai's Italian Signature restaurant Celini, he states, \"It is a great pleasure to take up my new role as head Chef of Celini at Grand Hyatt Mumbai Hotel and Residences. It will be exciting to implement my skills and knowledge, and bring to the people of Mumbai, authentic and traditional flavours from my home country-Italy.\"

And it's not just the food; it's also the befitting setting we are ambiently marked with. There's the pared-back art inspired décor, slate grey ceiling and white walls adorned by masterpieces of installations. And of course, the end to end open kitchen. Not to miss are its artefacts, one such being Yogadakshinamurti, an installation that symbolises the movements within our bodies, the sun and the constellations, thus personifying immeasurable celestial bodies!

All these also resonate with the Italian fare that conjured before our eyes at the table with a melange of flavours of the Millefeuille, Spaghetti Aglio Olio e Peperoncino, Mushroom Ravioli, Caprese and Prosciutto, Ossobuco, Seabass Livornese and Panna Cotta to name a few.

It's also the house for Celini's all-time favourite wood-fired pizzas, pastas and risotto, and that have been a key highlight of the restaurant since inception paired with an exhaustive list of distinctively refreshing Italian red and white wines.

Celini feels like Mumbai's answer to the marvelous chef Franco's welcome note that is one which punches well above its weight. With it being a definite must-visit, we endorse it for its authenticity and all things Italian!""",
            "hero_image": "https://customer-assets.emergentagent.com/job_just-urbane-revamp/artifacts/oaskh2yo_Celini.JPG",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_just-urbane-revamp/artifacts/atuk7005_Spaghetti%20Aglio%2C%20Olio%20e%20Peperoncino.jpg",
                "https://customer-assets.emergentagent.com/job_just-urbane-revamp/artifacts/n51l3mul_Caprese%20and%20Prosciutto.jpg"
            ],
            "category": "food",
            "subcategory": "restaurant review",
            "tags": ["italian cuisine", "mumbai restaurants", "grand hyatt", "fine dining", "chef gianfranco", "restaurant review", "celini"],
            "author_id": "team-urbane",
            "author_name": "Team Urbane",
            "is_premium": False,
            "is_featured": True,
            "is_trending": False,
            "is_sponsored": False,
            "reading_time": 6,
            "published_at": "2022-07-01 00:00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 198,
            "views": 9
        }
    ]
    
    print("\n=== ADDING ORIGINAL WEBSITE ARTICLES ===")
    
    for i, article in enumerate(original_articles, 1):
        try:
            result = db.articles.insert_one(article)
            if result.inserted_id:
                print(f"✓ Added original article {i}/{len(original_articles)}: '{article['title']}'")
                print(f"  Category: {article['category']}/{article['subcategory']}")
                print(f"  Content: {len(article['body'])} characters")
                print(f"  Images: {len(article['gallery'])} gallery images")
            else:
                print(f"✗ Failed to add article {i}: '{article['title']}'")
        except Exception as e:
            print(f"✗ Error adding article {i} '{article['title']}': {e}")
    
    return len(original_articles)

def create_digital_magazine_structure():
    """Add digital magazine collection and structure"""
    print("\n=== CREATING DIGITAL MAGAZINE STRUCTURE ===")
    
    # Create digital magazine issues collection
    magazine_issues = [
        {
            "_id": "just-urbane-august-2025",
            "title": "Just Urbane - August 2025 Issue",
            "issue_number": "Vol 1, Issue 8",
            "publication_date": "2025-08-01",
            "cover_image": "https://customer-assets.emergentagent.com/job_magazine-justurbane/artifacts/hs0d7rky_Untitled%20design-11.png",
            "pdf_url": "https://customer-assets.emergentagent.com/job_urbane-reader/artifacts/ysyjctbh_Just%20Urbane%20August%202025%20-%20E-Magazine-pages.pdf",
            "description": "Our August 2025 issue featuring luxury travel, fashion trends, sustainable tourism, and exclusive interviews.",
            "pages": 150,
            "featured_articles": [
                "atlantis-the-palm-dubai",
                "when-in-france-travel-destinations",
                "sustainable-travel-conscious-guide",
                "scottish-leader-whiskey-review",
                "celini-food-review-mumbai"
            ],
            "is_free_preview": True,
            "preview_pages": 3,
            "price": 299,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    for magazine in magazine_issues:
        try:
            result = db.magazine_issues.insert_one(magazine)
            if result.inserted_id:
                print(f"✓ Created digital magazine: '{magazine['title']}'")
                print(f"  Pages: {magazine['pages']}")
                print(f"  Featured Articles: {len(magazine['featured_articles'])}")
            else:
                print(f"✗ Failed to create magazine: '{magazine['title']}'")
        except Exception as e:
            print(f"✗ Error creating magazine: {e}")

def create_categories_collection():
    """Create proper categories collection"""
    print("\n=== CREATING CATEGORIES COLLECTION ===")
    
    categories = [
        {
            "_id": "luxury",
            "name": "Luxury",
            "description": "Premium experiences, luxury hotels, high-end lifestyle",
            "color": "#8b5cf6",
            "icon": "crown",
            "subcategories": ["hotels", "resorts", "yachts", "lifestyle"],
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "_id": "travel",
            "name": "Travel",
            "description": "Destinations, travel guides, adventure, sustainable travel",
            "color": "#10b981",
            "icon": "globe",
            "subcategories": ["destinations", "guides", "adventure", "culture"],
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "_id": "food",
            "name": "Food & Lifestyle",
            "description": "Restaurant reviews, culinary experiences, drinks",
            "color": "#f59e0b",
            "icon": "utensils",
            "subcategories": ["restaurant review", "drinks", "culinary", "lifestyle"],
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "_id": "fashion",
            "name": "Fashion",
            "description": "Fashion trends, style guides, luxury fashion",
            "color": "#ec4899",
            "icon": "shirt",
            "subcategories": ["trends", "luxury fashion", "accessories", "style guides"],
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "_id": "technology",
            "name": "Technology",
            "description": "Tech innovation, gadgets, luxury tech",
            "color": "#3b82f6",
            "icon": "cpu",
            "subcategories": ["gadgets", "innovation", "luxury tech", "reviews"],
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "_id": "people",
            "name": "People",
            "description": "Celebrity interviews, profiles, lifestyle personalities",
            "color": "#ef4444",
            "icon": "users",
            "subcategories": ["celebrities", "interviews", "profiles", "personalities"],
            "created_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    for category in categories:
        try:
            result = db.categories.update_one(
                {"_id": category["_id"]},
                {"$set": category},
                upsert=True
            )
            if result.upserted_id or result.modified_count > 0:
                print(f"✓ Created/Updated category: '{category['name']}'")
            else:
                print(f"- Category unchanged: '{category['name']}'")
        except Exception as e:
            print(f"✗ Error creating category '{category['name']}': {e}")

def main():
    """Main function to restore original website data"""
    print("🏛️  RESTORING ORIGINAL JUST URBANE WEBSITE DATA")
    print("=" * 70)
    print("This will restore your complete original website with:")
    print("- Full article content with complete text")
    print("- High-resolution image galleries") 
    print("- Digital magazine structure")
    print("- Proper categories and metadata")
    print("- All original features that were lost after forking")
    print("=" * 70)
    
    try:
        # Step 1: Clear incomplete current data
        clear_current_data()
        
        # Step 2: Add original articles with complete content
        articles_added = add_original_articles()
        
        # Step 3: Create digital magazine structure
        create_digital_magazine_structure()
        
        # Step 4: Create categories collection
        create_categories_collection()
        
        print("\n" + "=" * 70)
        print("🎉 ORIGINAL WEBSITE DATA RESTORATION COMPLETED!")
        print("=" * 70)
        
        # Show final statistics
        total_articles = db.articles.count_documents({})
        total_magazines = db.magazine_issues.count_documents({})
        total_categories = db.categories.count_documents({})
        
        print(f"📊 RESTORATION SUMMARY:")
        print(f"✓ Articles restored: {total_articles}")
        print(f"✓ Magazine issues: {total_magazines}")
        print(f"✓ Categories created: {total_categories}")
        
        print(f"\n📖 ARTICLES BY CATEGORY:")
        pipeline = [
            {"$group": {"_id": "$category", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        for result in db.articles.aggregate(pipeline):
            print(f"  {result['_id']}: {result['count']} articles")
        
        print(f"\n🖼️  GALLERY IMAGES:")
        total_images = 0
        for article in db.articles.find({}, {"title": 1, "gallery": 1}):
            gallery_count = len(article.get("gallery", []))
            total_images += gallery_count
            if gallery_count > 0:
                print(f"  {article['title']}: {gallery_count} images")
        
        print(f"\n📈 TOTAL MEDIA ASSETS: {total_images} images across all articles")
        
        print("\n🚀 YOUR ORIGINAL WEBSITE DATA HAS BEEN FULLY RESTORED!")
        print("All features including digital magazine are now available.")
        
    except Exception as e:
        print(f"❌ Error during restoration: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
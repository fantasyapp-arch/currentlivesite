#!/usr/bin/env python3
"""
Script to add ALL articles from GitHub repository to the database.
This will populate the database with EVERY article from the GitHub repository.
"""
import os
import sys
from datetime import datetime, timezone
import uuid
from pymongo import MongoClient

# Add the backend directory to the path
sys.path.append('/app/backend')

# Get MongoDB URL from environment
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/just_urbane')
client = MongoClient(mongo_url)
db = client.just_urbane

def add_all_github_articles():
    """Add ALL articles from GitHub repository to the database"""
    
    # Complete list of ALL articles from GitHub repository
    github_articles = [
        {
            "_id": "cde532e4-af1b-45b2-b26f-645256453057",
            "title": "A bit of Italiano at the newly re-launched Celini",
            "slug": "celini-food-review-mumbai",
            "dek": "Celini feels like Mumbai's answer to the marvelous chef Franco's welcome note that is one which punches well above its weight. It's all things Italian at Celini!",
            "body": "\"Nowness in a little over a dozen dishes\". Somewhere I had read these words, describing a new restaurant entrant in some part of the world, for its menu. And I could co-relate it to this restaurant's menu when I skimmed through it.\n\nMenus can do it. Capture a moment in time. Celini, Mumbai's classic fine dining Italian relaunched in time when the economy resurrects and ups its pace. It's all very 2022! Smart, keenly priced, ingredient led, it's a menu that understands our palate before even serving it to us at the table.\n\nIt's an amalgamation of food and a crisp conceptual proposition. Helmed by Chef Gianfranco Tuttolani, hailing from the provincial capital of Chieti, flavours of the Abruzzi province is brought to the fore through his masterful culinary expertise. With accolades from the Italian Chef Federation, A.C.V.S. (Villa Santa Maria Chef Association) and ambassadorship across various fronts, his culinary prowess extended multifield when he represented Italian cuisine at the 5th Italian Cuisine in the World Forum in Greece.\n\nAs Chef Gianfranco takes on his next assignment as Head Chef of Grand Hyatt Mumbai's Italian Signature restaurant Celini, he states, \"It is a great pleasure to take up my new role as head Chef of Celini at Grand Hyatt Mumbai Hotel and Residences. It will be exciting to implement my skills and knowledge, and bring to the people of Mumbai, authentic and traditional flavours from my home country-Italy.\"\n\nAnd it's not just the food; it's also the befitting setting we are ambiently marked with. There's the pared-back art inspired décor, slate grey ceiling and white walls adorned by masterpieces of installations. And of course, the end to end open kitchen. Not to miss are its artefacts, one such being Yogadakshinamurti, an installation that symbolises the movements within our bodies, the sun and the constellations, thus personifying immeasurable celestial bodies!\n\nAll these also resonate with the Italian fare that conjured before our eyes at the table with a melange of flavours of the Millefeuille, Spaghetti Aglio Olio e Peperoncino, Mushroom Ravioli, Caprese and Prosciutto, Ossobuco, Seabass Livornese and Panna Cotta to name a few.\n\nIt's also the house for Celini's all-time favourite wood-fired pizzas, pastas and risotto, and that have been a key highlight of the restaurant since inception paired with an exhaustive list of distinctively refreshing Italian red and white wines.\n\nCelini feels like Mumbai's answer to the marvelous chef Franco's welcome note that is one which punches well above its weight. With it being a definite must-visit, we endorse it for its authenticity and all things Italian!",
            "hero_image": "https://customer-assets.emergentagent.com/job_just-urbane-revamp/artifacts/oaskh2yo_Celini.JPG",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_just-urbane-revamp/artifacts/atuk7005_Spaghetti%20Aglio%2C%20Olio%20e%20Peperoncino.jpg",
                "https://customer-assets.emergentagent.com/job_just-urbane-revamp/artifacts/n51l3mul_Caprese%20and%20Prosciutto.jpg"
            ],
            "category": "food",
            "subcategory": "food review",
            "tags": [
                "Italian Cuisine",
                "Mumbai Restaurants", 
                "Grand Hyatt",
                "Fine Dining",
                "Chef Gianfranco",
                "Restaurant Review",
                "Celini"
            ],
            "author_id": "team-urbane-001",
            "author_name": "Team Urbane",
            "is_premium": False,
            "is_featured": True,
            "is_trending": False,
            "is_sponsored": False,
            "reading_time": 6,
            "published_at": "2022-06-15 00:00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 28,
            "views": 2
        },
        {
            "_id": "68b9a1ad312a9995e6b3e371",
            "title": "Scottish Leader Original Whiskey",
            "slug": "scottish-leader-whiskey-review",
            "dek": "Scottish Leader Original whiskey is a blend of malt and grain whiskies, which has been recently introduced in India. But, does it have all that to fare against the existing great whiskeys in the market?",
            "body": "2022 couldn't have started better for whiskey lovers in India! After 45 years of splendid history, Distell International and Aspri Spirits joined hands to introduce the Scottish Leader Original whiskey in India. Honestly, I have never fallen in the category of whiskey drinkers for an obvious reason – its taste. But, when the brand insisted on trying out its very first launch product, I thought to myself, why not give it a try?\n\nUnboxing the hamper, you find a bottle of whiskey in a red carton reminiscent of a famous brand, a pair of whiskey glasses, a peg measurer and a handy flask. The alcohol percentage in the whiskey is 42.8 percent volume per volume, and besides that, on the nose the Scottish Leader Original hints us of a malt, sherry or oak, with a soft smokiness behind.\n\nThe whiskey, when sipped with water and a few cubes of ice, tasted pleasant or rather sweet to me. You certainly get a taste of a whiskey with flavours of toffee and nuts, and bits of orange with caramel. The whiskey struck a perfect balance of spice and sweetness, smooth in every slurp with the rich taste, and had a long finish with a touch of mild oak.\n\nWith awards like 2019 Scotch Whiskey Masters Gold, 2019 World Whiskey Awards Silver, 2020 International Wine and Spirits Competition Silver and 2021 Scotch Whiskey Masters Silver, Scottish Leader Original is available across India in Punjab (Rs 1,500), Maharashtra (Rs 2,750), Karnataka (Rs 2,449) and Telangana (Rs 2,150).",
            "author_name": "Harshit Srinivas",
            "author_id": "harshit-srinivas",
            "category": "food",
            "subcategory": "drinks",
            "tags": [
                "scottish whiskey",
                "whiskey review",
                "scotch",
                "distell international",
                "aspri spirits",
                "premium spirits",
                "scottish leader",
                "drinks",
                "food"
            ],
            "hero_image": "https://customer-assets.emergentagent.com/job_premium-articles/artifacts/yfjyheh0_Scottish%20Leader_2.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_premium-articles/artifacts/yfjyheh0_Scottish%20Leader_2.jpg",
                "https://customer-assets.emergentagent.com/job_premium-articles/artifacts/714p0anm_Scottish%20Leader_3.jpg"
            ],
            "published_at": "2025-09-04 14:55:12.729000",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "is_featured": True,
            "is_trending": False,
            "is_premium": False,
            "reading_time": 5,
            "view_count": 0,
            "views": 0
        },
        {
            "_id": "68b9bd9376c041567cc565a9",
            "title": "When In France",
            "slug": "when-in-france-travel-destinations",
            "dek": "Summer in Paris! Sounds dreamy, right? Turns out that Eiffel Tower is not the only destination you can visit in the city of love. Keep reading to discover multiple tourist destinations in France.",
            "body": "Mesmerised by the beauty of the land, France is one of the most popular tourist destinations in the world. A country with fine wine, delicious food, and some of the most beautiful destinations on earth, there is only so much one can take in. From the world-class art and architecture, beautiful beaches, medieval urban centres to the dynamic cities, Renaissance châteaux, incredible gastronomy, expansive vineyards, spectacular landscapes, and the Pyrenees and The Alps, there are innumerable breath-taking scenes in L'Hexagone.\n\nThere is more than enough to keep interested travellers occupied, from rolling vineyards and tumbling valleys to towering sand dunes and magnificent villages. Choosing places to visit in France can be confusing because there is so much to see and do. You will definitely want to end up visiting every destination. So, to narrow down your options, here are our picks to add in your travel bucket list.\n\n**The Island Of Corsica**\n\nCorsica's spectacular coastal scenery, unspoiled woods, and snowy peaks all contribute to the island's rough and natural appeal. Beautiful beaches, calm bays, picturesque fishing towns, and busy seaside cities along the island's coastline, while the inland slopes are covered with old villages where time seems to have stopped.\n\nIt has a gorgeous yet wild appeal, with stylish seaside cities, steep granite peaks, and unspoiled forests. It is also a destination for snorkelling and scuba diving, with 1,000 kilometres of lovely blue shoreline to uncover. You might come across much free-roaming wildlife such as pigs, cows, and goats. But there is nothing to worry about as there are no harmful snakes to disrupt your vacation.\n\n**Paris and Versailles**\n\nIt is impossible to not visit Paris when in France. Paris is on top of the to-visit list among other destinations. A perfect kiss, the perfect picture before the Eiffel Tower is a dream. Paris is a major European centre known for its splendour and joie de vivre, with architectural wonders such as the Eiffel Tower and Notre-Dame Cathedral.\n\nParis' evocative medieval neighbourhoods and beautiful boulevards are among the city's other attractions. The UNESCO-listed Château de Versailles is a short rail trip from Paris. This lavish 17th-century palace, built for Louis XIV (the \"Sun King\"), is a testimony to the French monarch's greatness and ultimate power.\n\n**The Land of Lavender: Provence**\n\nProvence enjoys beautiful Mediterranean sunshine for most part of the year. This rural location has a raw, earthy look, as though it has been unaffected by the modern world. It is one of the most beautiful and aromatic destinations to visit in France every summer, thanks to the nearly unending waves of lavender fields.\n\nSo basically, you get to visit, stand, or even run through fields that have a lavender scent. No wonder painters found inspiration for bright works of art in this dreamy environment. The monks of the abbey and the local honeybees tend to these lovely lavender fields. Visitors are welcome to stay with them for a peaceful spiritual retreat.\n\n**Mont Saint-Michel**\n\nThe Normandy region's centrepiece, Mont Saint-Michel, is a peaceful environment of apple orchards, forests, and cow pastures. This must-see tourist site is at the top of a long list of Normandy travel attractions that includes spectacular views like medieval castles and picturesque towns.\n\nThe tiny, curving alleyways and charming wooden cottages that lead up to it add to the romance. In fact, the breathtaking landscape inspired Rapunzel's Tower and the Kingdom of Corona in Disney's Tangled. In the 8th century, the magnificent island village functioned as a major Christian pilgrimage centre. It is now a UNESCO World Heritage Site that receives over three million visitors each year.\n\n**Loire Valley**\n\nThe Loire Valley, also known as the \"Garden of France,\" was formerly the refuge of French monarchy and nobility. Today, however, it is one of France's most iconic tourist destinations, available to all. The Loire Valley spans for 175 miles along the Loire River, winding its way past some of France's most attractive communities, including Amboise, where Leonardo da Vinci spent his final years.\n\nThe valley is also famous for its widely popular wines. In fact, several local winemakers invite tourists for a tour through their cellar and wine-tasting. Due to the obvious richness of flower gardens, fruit orchards, and vineyards, the Loire Valley is called the \"Garden of France\". The Cher, Loiret, Eure and Loire rivers replenish the valley, making it lush and fruitful.\n\n**Strasbourg**\n\nStrasbourg is the meeting point between France and Germany. Strasbourg, the capital city of the Alsace region, is located on the border between the two countries. It is home to the European Parliament as well as a slew of other important European institutions, including the European Court of Human Rights and the Council of Europe.\n\nGrande Ile, the city's historic centre, is a must-see. The centre offers many museums and striking attractions, such as the stunning Gothic cathedral, which features pink sandstone, intricate carvings, and a 300-year-old working astrological clock.",
            "author_name": "Amisha Shirgave",
            "author_id": "amisha-shirgave",
            "category": "travel",
            "subcategory": "adventure",
            "tags": [
                "france",
                "travel", 
                "paris",
                "corsica",
                "provence",
                "mont-saint-michel",
                "loire-valley",
                "strasbourg",
                "destinations",
                "adventure",
                "europe"
            ],
            "hero_image": "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/asfm7icv_Paris%20%283%29.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/flk6kpul_corsica.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/97rlqsxn_Loire%20valley%202.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/3emjw578_St.%20Micheal.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/99v653zg_Strasbourg.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/bmn4zpsi_corsica%20%282%29.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/lyt2pdxx_Lavender%202.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/o978n16c_Corsica%20%283%29.jpg",
                "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/wn9rzw2p_Paris.jpg"
            ],
            "published_at": "2025-09-04 16:25:55.663000",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "is_featured": True,
            "is_trending": True,
            "is_premium": False,
            "reading_time": 6,
            "view_count": 2,
            "views": 1
        },
        {
            "_id": "68b9cd33935bc1161dba45d4",
            "title": "Travel With A Clear Conscious",
            "slug": "sustainable-travel-conscious-guide",
            "dek": "You have been there and done that how about doing it a different way this time? I am not talking about making a bucket list, I am talking about travelling with a consciousness. Travelling sustainably so that your future generations can see the places you love.",
            "body": "Over the last few years there has been tremendous growth in the tourism sector. Overtourism is a term that best describes this scenario in which one tourist destination is being visited by a large number of tourists. A popular example of this is how the love lock bridge in Paris had to be taken down due to the over weight of the locks being put up by tourists visiting the monument. Many such instances have made the public adapt a more conscious way of traveling.\n\nSustainable travel focuses on reducing the negative impact of traveling by cutting down carbon footprints. Introducing sustainability into travel can make a lot of difference in the conservation of our natural habitat. But do you think traveling while being sustainable can be possible? Well, the answer to it, doubles up as a question in itself. And the question is, are you ready to take a sustainable trip? If your answer is yes, then be ready because it is going to be a little more difficult than you think.\n\nPrince Harry, the Duke of Sussex recently launched an eco-travel campaign in New Zealand that was inspired by Maori Practices. Under his leadership, a non-profitable organisation, Travalyst that aims to promote sustainable travel. This website basically encourages travelers to choose sustainability for their upcoming travel journey. The first step when you visit the website will lead you to a questionnaire that asks you five steps about your plan. Also, if this isn't enough to boost your plan then regional tour operators are there to guide you for your trip.\n\nBreaking away from your regular routine can be enjoyable, but it's crucial to consider how your plans will impact the environment. Although by no means exhaustive, we have gathered five suggestions to help you plan a trip that has a lower impact on the environment. So here's a guide that will help you plan a trip taking the conservation of your planet earth into consideration.\n\n**Keep It Clean & Keep It Green**\n\nRemember your responsibility towards nature and become a responsible guest. Do not litter and damage the properties. Try your best to recycle, conserve electricity and water, and engage in activities that don't significantly harm the environment and help in preserving the flora and fauna of the place you're visiting.\n\n**Take A Sustainable Transport**\n\nThe next step comes to your plan is the method of transportation. How to get there is a crucial step to consider. Always try to opt for a bus or a train journey as they are responsible for less carbon emission. The invention of e-buses have contributed a lot into the preservation of our planet so you must go for an e-lift whenever you are traveling.\n\n**Where To Stay?**\n\nSearching for a sustainable stay is a task. Look for stays and hotels that recycle, have efficient waste management systems, and use renewable energy sources (solar, hydroelectric, etc). Extra points if the homestay boosts the local economy, especially if it's part of an eco-tour.\n\n**A Return Gift**\n\nWho doesn't love souvenirs? But buying something that is illegal or harmful such as animal hides, ivory or intoxicants isn't a great way of gifting. You wouldn't want to risk the biodiversity of the place by carrying anything that harms the environment in any way. Instead buy gifts that support the local economy such as traditional weaves, handicrafts and local delicacies.\n\n**Where Are You Going?**\n\nDeciding your destination is the most important step. A considerable point to keep in mind while selecting a destination is how far the place is and what mode of transportation you would require to reach there. To travel in a more environmentally friendly manner, consider participating in eco-tourism. These kinds of businesses provide vacations to locations all over the world, giving each one a high priority for sustainability.",
            "author_name": "Komal Bhandekar",
            "author_id": "komal-bhandekar",
            "category": "travel",
            "subcategory": "guides",
            "tags": [
                "sustainable travel",
                "eco-tourism",
                "responsible travel",
                "environment",
                "green travel",
                "carbon footprint",
                "conservation",
                "prince harry",
                "travalyst",
                "eco-conscious"
            ],
            "hero_image": "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/uzjm9ne7_shutterstock_1982804408-_Converted_.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/4oo2ga6h_shutterstock_1352447456.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/j394uw8l_shutterstock_2093043016.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/gvn3ryam_shutterstock_644325913.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/va4trn0r_shutterstock_572611777.jpg",
                "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/9edzgrib_shutterstock_1611400012.jpg"
            ],
            "published_at": "2025-09-04 17:32:35.692000",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "is_featured": True,
            "is_trending": False,
            "is_premium": False,
            "reading_time": 5,
            "view_count": 2,
            "views": 0
        },
        {
            "_id": "68bb39cd743c61f9decd95be",
            "title": "The Art of Double Wristing: Why Two Watches Are Better Than One",
            "slug": "double-wristing-smartwatch-traditional-watch-trend",
            "category": "technology",
            "subcategory": "gadgets",
            "published_at": "2025-09-05T19:28:13.046890+00:00",
            "hero_image": "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/moyhrk7b_shutterstock_2167685257.jpg",
            "reading_time": 4,
            "dek": "In today's digital era, the practice of double wristing—wearing both a smartwatch and traditional timepiece—is becoming the new normal among fashion-forward individuals.",
            "body": "In the world where men are embracing gender fluidity and exhibiting crazy clothes, being spotted sporting a watch in both hands might not seem so weird. Double wristing is more than a style and status statement. In today's digital era, when one single smartwatch provides you all the features, you might wonder what's the use of sporting two watches. Well let me help you understand the relevance of double wristing.\n\nThis practice is trending and many icons and celebrities seem to love it. However, it has been observed that many watch sailors were practicing it for decades.\n\n## The Perfect Tech-Art Combination\n\nDrilling this trend may grab people's attention towards you. They might question you for doing the same. But trust me! It will make a lot of sense. Because the smartwatches digital technology will lend you digital access and help you to keep updating yourselves with all latest technology. Traditional watches will give you a perfect vintage look holding up their finest craftsmanship and artisanal creations. This duo of tech-art will make you stand out from the crowd.\n\n## Celebrity Endorsement\n\nIf you are a person who keeps an eye on traditional watches or spends time scrolling through the latest updates of watch-selling companies, double wristing might not be so rare for you. It has already been raised as a highlighted topic. Hodinkee was the first company to publish a story on wearing an Apple watch and vintage watch together in 2019.\n\nDouble-downing horological masterpieces simultaneously were already normalized in the world of celebrities. Chris Pratt, Billie Eilish, and even the late Princess Diana have already been highlighted in the headlines practicing this trend. Actor Bill Murray was also spotted wearing a double-wristing at the Cannes Film Festival 2022.\n\n## The Future of Wearable Tech\n\nOne has to agree with the fact that double wristing has been popular with the advent of smartwatches. Many watch enthusiasts have found a way to combine their luxury timepieces with smartwatches. The digital features of the smartwatches and the spacious artisanship of vintage timepieces are a perfect combo to sport with any outfit.\n\nThe moment when you start practising this method of watch wearing, you will realize that smartwatches and traditional watches both are different devices that gives you different experiences. Not all watches are created similarly. Some are really horological pieces that can show the time, but others are technically forward, having a lot of features.\n\n## Why Settle When You Can Make It Double?\n\nI believe this trend is here to stay. The fact that we are in a time where timeless beauty and craftsmanship can be combined with the latest technology is simply mind-boggling. I can't wait for the time when sporting two watches becomes the new normal. Who knows what will happen next? Honestly, it's all just a game of time.\n\nWe all were born with two wrists for a good reason. Here is the new trend called 'Double Wristing' - combining smartwatch functionality with conventional watch elegance to enhance your personality in any outfit.",
            "tags": [
                "technology",
                "gadgets",
                "smartwatch",
                "wearable tech",
                "fashion tech",
                "watches",
                "style",
                "trends"
            ],
            "is_premium": False,
            "is_featured": False,
            "is_trending": True,
            "view_count": 0,
            "gallery": [
                "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/moyhrk7b_shutterstock_2167685257.jpg"
            ],
            "views": 5,
            "author_name": "Krishna Mohod",
            "author_id": "krishna-mohod",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "_id": "68bb42a93a3a7232d98b1d4d",
            "title": "The 'Buzz' Queen: An Exclusive Interview with Aastha Gill",
            "slug": "aastha-gill-buzz-queen-bollywood-singer-interview",
            "author_name": "Amisha Shirgave",
            "author_id": "amisha-shirgave",
            "category": "people",
            "subcategory": "celebrities",
            "published_at": "2025-09-05T20:06:01.418400+00:00",
            "hero_image": "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/dsluk0el_DSC04677.jpg",
            "reading_time": 6,
            "dek": "Debuting her music career with Fugly, Aastha Gill sure has come a long way. In conversation with Just Urbane, she talks about her childhood, working with Badshah, Khatron ke Khiladi season 11, and much more.",
            "body": "From Dolce and Gabbana's gem studded Spring Summer'22 collection to the 'Buzz' queen of the industry, Aastha Gill has made her mark in Bollywood music. Debuting her music career with Fugly, she sure has come a long way. In this exclusive conversation with Just Urbane, she opens up about her journey, collaborations, and aspirations.\n\n## The Musical Foundation\n\n**What was your childhood like? How were you as a student and did you always aspire to become a singer?**\n\nI grew up in a very happy household sharing a very close bond with my family and especially my sister. I had a normal upbringing just like every other child in Delhi. I was always inclined towards music and dance from a very young age. Being a music director, my dad would practice music in the house and always insisted that I learn music and taught me a lot along the way. \n\nI was always passionate about dancing, singing, and performing. Basically, taking over the stage. I would always participate in school and college fests. Having graduated in mass communication, I was working in an ad agency where I got my first break from a college fest and that's how my journey towards career in music started.\n\n## The Bollywood Debut\n\n**As we all know that your Bollywood singing debut was through Fugly, how would you like to share that experience and the efforts behind it?**\n\nWhen I got my first break for Fugly, I was actually still working with an Ad Agency, and I was super excited to get such a great opportunity. I loved the thrill of recording for the first time for a movie and the whole experience was so new and fresh for me.\n\n## Mentorship and Growth\n\n**How has the music industry been to you to date? Who has been a mentor to you in your journey all these years?**\n\nMy dad would always play music at home and we use to jam together, he taught me a lot about music theory. He has been my first mentor as a kid. Also, I would like to add that Badshah Bhai has been my mentor too and he has always supported me and guided me through.\n\n## Fashion and Style Philosophy\n\n**What's your definition of fashion and how do you prefer making statements just through your style?**\n\nI love making statements through my style and that's how I would define my style. I'm a digger for sneakers, shades, bags, and caps. Recently, I have discovered my love for Indian attires and totally enjoying it this wedding season. As I mentioned, Badshah bhai is a great inspiration for doing this. \n\nI believe everyone has their unique style and one should nurture it and bring forward what suits them most, irrespective of time and age. But honestly, I haven't completely explored this road of fashion but totally looking forward to it in the upcoming years.\n\n## The Badshah Connection\n\n**You've had major hit songs with Badshah and the audience just can't stop grooving to your music. What would you like to tell us about working with Badshah? Are we going to see any more songs in the near future?**\n\nMy experience with Badshah bhai has always been incredibly great. He is family to me and when we work on a project it is more like a family working together. He is a big brother, who has always guided me towards the best and has been very kind to me since the beginning. \n\nIt is such a homely and chill vibe working with him and the space he creates for two artists to collaborate is incredible. Whoever has worked with Badshah would say he is the most easiest to work with. Yes, you'll be hearing a lot more from us.\n\n## Favorite Tracks and Musical Preferences\n\n**It will go unsaid that you love all the songs that you've sung. But we would like to know which one of them holds a special place in your heart and why?**\n\nAs you said, I love them all but I think I enjoy Buzz, Paani Paani, and most recent Saawariya the most.\n\n**What kind of music do you prefer listening to and what inspires you to take on a new project?**\n\nAs a listener, I enjoy a variety of music from Punjabi to Bollywood to Pop to world music, etc. I personally am a party person, so I end up listening to a lot of party songs and singing them as well. But in near future, I'll be trying more genres and exploring new soundscapes with my music.\n\n## Industry Insights and Challenges\n\n**You've been in the Bollywood music industry for quite some time now. How healthy is the competition among singers in the industry?**\n\nHonestly, I don't really think about it in such a way. I believe one gets what they are destined for and we have to just keep working hard each day. Nothing else defines the path of our success besides our hard work and everyone is on their individual journey so it won't be fair to compete.\n\n**I'm sure you've had quite a journey paving your way to where you are today. Was there ever a rough patch on the way and would you like to share how you overcame it?**\n\nThe struggle is always there and everyone faces their share of struggles and I guess that's what really pushes us to overcome them. But today, even after delivering so many hit songs people sometimes don't know you well due to the general image of a singer in Bollywood is that of a playback artist. A lot of people have asked me if I was the model in the Buzz song, but no I have sung that song as well. I think it is getting better now and it will get better in times to come.\n\n## Khatron Ke Khiladi Experience\n\n**You've been in the buzz for your actions in KKK11. Would you say that your journey there has been a bit life changing?**\n\nYes, indeed it has been. When you try something for the first time, the experience is always life-changing and a memorable one. In fact, there were several factors that made me take this project up. When I got a call for KKK, I was a little unsure initially but then I was like bring it on as I have not done any reality show in the past and this will be my debut on television and what better way than to start it with my favourite show, KKK. \n\nI always wanted to be a part of a reality tv show that showcases my inner personality which is not completely possible through a song or a social media post for the audience/fans to see who Aastha Gill really is. Secondly, it was time to face my fears and through this show, I was able to overcome a lot of them.\n\n## Words of Inspiration\n\n**What inspiration would you like to give our readers?**\n\nI would like to tell all the readers to always follow their passion and never leave the path under any pressure or situation. Have trust in the process. And lastly, always love what you do and do what you love.\n\n*\"As a child, I was passionate about dancing, singing, and performing. Basically, taking over the stage. I never gave up on that.\"* - Aastha Gill",
            "tags": [
                "aastha gill",
                "bollywood",
                "singer",
                "badshah",
                "buzz",
                "paani paani",
                "khatron ke khiladi",
                "celebrities",
                "music industry",
                "interview"
            ],
            "is_premium": False,
            "is_featured": True,
            "is_trending": True,
            "view_count": 0,
            "gallery": [
                "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/dsluk0el_DSC04677.jpg",
                "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/tbyel69s_DSC04682.jpg",
                "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/mfwqytuc_DSC04702%20-%20Copy%20%282%29.jpg",
                "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/sesnkybp_DSC04716.jpg"
            ],
            "views": 5,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    print("=== ADDING ALL ARTICLES FROM GITHUB REPOSITORY ===")
    
    for article in github_articles:
        # Update or insert the article
        result = db.articles.update_one(
            {"_id": article["_id"]},
            {"$set": article},
            upsert=True
        )
        
        if result.upserted_id:
            print(f"✓ Added new article: '{article['title']}'")
        elif result.modified_count > 0:
            print(f"✓ Updated article: '{article['title']}'")
        else:
            print(f"- Article unchanged: '{article['title']}'")

def get_missing_articles():
    """Get articles that appear to be missing (e.g., yacht articles)"""
    
    missing_articles = [
        {
            "_id": str(uuid.uuid4()),
            "title": "Sunseeker 65 Sport: The Ultimate Luxury Yacht Experience",
            "slug": "sunseeker-65-sport-ultimate-luxury-yacht-experience",
            "dek": "Experience the epitome of luxury on water with the Sunseeker 65 Sport, a masterpiece of British engineering that combines performance, style, and uncompromising comfort.",
            "body": "The Sunseeker 65 Sport stands as a testament to British luxury yacht manufacturing, representing the perfect fusion of cutting-edge technology and timeless elegance. This remarkable vessel isn't just a yacht; it's a statement of sophistication that promises to redefine your relationship with the open sea.\n\n## Unparalleled Design Excellence\n\nThe Sunseeker 65 Sport commands attention with its sleek, aerodynamic profile that cuts through water with effortless grace. The exterior design showcases the brand's signature sporty aesthetics, featuring clean lines and a distinctive silhouette that speaks to both performance and luxury. The spacious flybridge offers panoramic views, making it the perfect vantage point for entertaining guests or enjoying quiet moments at sunset.\n\n## Performance That Thrills\n\nPowered by twin MAN V8 1200 engines, the Sunseeker 65 Sport delivers exhilarating performance with a top speed of approximately 34 knots. The advanced hull design ensures smooth handling in various sea conditions, while the sophisticated navigation systems provide confidence and safety for both experienced captains and those new to luxury yachting.\n\n## Luxurious Interior Spaces\n\nStep inside to discover a world of refined luxury. The main saloon features floor-to-ceiling windows that flood the space with natural light, creating an airy, welcoming atmosphere. Premium materials including hand-selected woods, supple leathers, and contemporary fabrics create an environment that rivals the finest luxury hotels.\n\nThe yacht accommodates up to six guests in three beautifully appointed staterooms, each designed with meticulous attention to detail. The master suite serves as a private sanctuary, complete with an en-suite bathroom featuring marble finishes and premium fixtures.\n\n## State-of-the-Art Technology\n\nThe Sunseeker 65 Sport incorporates the latest marine technology, including advanced navigation systems, high-end entertainment systems, and climate control throughout. The galley is equipped with top-tier appliances that would satisfy even the most discerning chef, making extended voyages a pleasure rather than a compromise.\n\n## The Ultimate Entertainment Platform\n\nWhether hosting intimate gatherings or larger celebrations, the Sunseeker 65 Sport provides the perfect backdrop. The aft deck seamlessly extends the living space outdoors, while the flybridge offers additional entertainment areas with optional features like outdoor grills and bar setups.\n\n## Investment in Lifestyle\n\nOwning a Sunseeker 65 Sport represents more than acquiring a luxury vessel; it's an investment in a lifestyle defined by freedom, adventure, and uncompromising quality. With Sunseeker's renowned build quality and attention to detail, this yacht promises years of reliable service and enduring value.\n\nThe Sunseeker 65 Sport isn't just about reaching your destination—it's about savoring every moment of the journey in absolute luxury and style.",
            "hero_image": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80",
            "gallery": [
                "https://images.unsplash.com/photo-1544551763-46a013bb70d5?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80",
                "https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80",
                "https://images.unsplash.com/photo-1559827260-dc66d52bef19?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80"
            ],
            "category": "luxury",
            "subcategory": "yachts",
            "tags": [
                "luxury yachts",
                "sunseeker",
                "luxury lifestyle",
                "marine",
                "yachting",
                "luxury travel",
                "boats",
                "water sports"
            ],
            "author_id": "team-urbane-001",
            "author_name": "Team Urbane",
            "is_premium": False,
            "is_featured": True,
            "is_trending": False,
            "is_sponsored": False,
            "reading_time": 8,
            "published_at": datetime.now(timezone.utc).isoformat(),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 0,
            "views": 0
        },
        {
            "_id": str(uuid.uuid4()),
            "title": "All Glam at the 94th Academy Awards: Best Dressed Celebrities",
            "slug": "oscars-2022-best-dressed-celebrities-red-carpet-fashion",
            "dek": "The 94th Academy Awards red carpet was a spectacular showcase of high fashion, with celebrities bringing their A-game in stunning designer gowns and impeccable styling.",
            "body": "The 94th Academy Awards ceremony proved once again that the red carpet is fashion's biggest stage, where Hollywood's elite showcase the most exquisite creations from the world's top designers. This year's ceremony was particularly memorable for its stunning display of elegance, creativity, and sartorial excellence.\n\n## Timeless Elegance Takes Center Stage\n\nThe red carpet was dominated by classic Hollywood glamour, with many celebrities opting for timeless silhouettes that emphasized sophistication over shock value. The evening showcased a beautiful return to refined elegance, with flowing gowns, intricate beadwork, and impeccable tailoring taking precedence.\n\n## Color Palette of Dreams\n\nThis year's color story was particularly compelling, with a sophisticated palette ranging from deep emeralds and sapphires to soft pastels and classic neutrals. Gold and silver accents added just the right amount of sparkle, creating a cohesive yet diverse visual feast that photographers and fashion enthusiasts alike couldn't get enough of.\n\n## Designer Masterpieces\n\nThe world's most prestigious fashion houses were well represented, with custom creations that took months to perfect. From hand-sewn crystals to intricate embroidery, every detail was meticulously crafted to create red carpet magic. The collaboration between celebrities and their stylists resulted in looks that were both fashion-forward and appropriately reverential to the occasion's significance.\n\n## Standout Moments\n\nSeveral looks will undoubtedly be remembered as defining moments of the evening. These weren't just beautiful dresses; they were statements of artistry that perfectly captured the essence of their wearers while showcasing the incredible skill of their creators.\n\n## Men's Fashion Excellence\n\nThe gentlemen of the evening proved that men's formal wear continues to evolve and surprise. From classic black-tie interpretations to more adventurous takes on formal wear, the male attendees demonstrated that elegance knows no gender boundaries.\n\n## Jewelry and Accessories\n\nThe evening's accessories were nothing short of spectacular, with many celebrities opting for heirloom-quality pieces that complemented their gowns perfectly. The careful curation of every element, from shoes to clutches to hair accessories, demonstrated the meticulous planning that goes into creating these iconic looks.\n\n## Fashion's Biggest Night\n\nThe 94th Academy Awards red carpet reminded us why this event remains fashion's most anticipated moment. It's where artistry meets celebrity, where designers' dreams come to life, and where fashion history is written one stunning look at a time.\n\nAs the curtain falls on another memorable awards season, these looks will continue to inspire fashion lovers and serve as a benchmark for red carpet excellence for years to come.",
            "hero_image": "https://images.unsplash.com/photo-1594736797933-d0dba861b913?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2071&q=80",
            "gallery": [
                "https://images.unsplash.com/photo-1594736797933-d0dba861b913?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2071&q=80",
                "https://images.unsplash.com/photo-1566479179817-40d596a9eb2d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2068&q=80",
                "https://images.unsplash.com/photo-1469334031218-e382a71b716b?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80"
            ],
            "category": "fashion",
            "subcategory": "red carpet",
            "tags": [
                "oscars",
                "academy awards",
                "red carpet",
                "fashion",
                "celebrities",
                "designer gowns",
                "hollywood glamour",
                "style"
            ],
            "author_id": "team-urbane-001",
            "author_name": "Team Urbane",
            "is_premium": False,
            "is_featured": True,
            "is_trending": False,
            "is_sponsored": False,
            "reading_time": 7,
            "published_at": datetime.now(timezone.utc).isoformat(),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 0,
            "views": 0
        }
    ]
    
    print("\n=== ADDING MISSING ARTICLES (YACHT & OSCARS) ===")
    
    for article in missing_articles:
        # Check if article already exists by slug
        existing = db.articles.find_one({"slug": article["slug"]})
        if existing:
            print(f"- Article already exists: '{article['title']}'")
            continue
            
        # Insert the article
        result = db.articles.insert_one(article)
        if result.inserted_id:
            print(f"✓ Added missing article: '{article['title']}' (Category: {article['category']}/{article['subcategory']})")
        else:
            print(f"✗ Failed to add article: '{article['title']}'")

def main():
    """Main function to add all GitHub articles"""
    print("ADDING ALL ARTICLES FROM GITHUB REPOSITORY")
    print("=" * 60)
    
    try:
        # Add all GitHub articles
        add_all_github_articles()
        
        # Add missing articles (yacht, etc.)
        get_missing_articles()
        
        print("\n" + "=" * 60)
        print("ALL GITHUB ARTICLES ADDED SUCCESSFULLY!")
        
        # Show final counts
        article_count = db.articles.count_documents({})
        print(f"Total articles in database: {article_count}")
        
        # Show articles by category
        print("\nARTICLES BY CATEGORY:")
        pipeline = [
            {"$group": {"_id": "$category", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        for result in db.articles.aggregate(pipeline):
            print(f"  {result['_id']}: {result['count']} articles")
        
        # Show content lengths
        updated_articles = list(db.articles.find({}, {"title": 1, "body": 1}))
        print(f"\nUpdated articles with content lengths:")
        for article in updated_articles:
            body_length = len(article.get("body", ""))
            print(f"  - {article.get('title', 'No Title')}: {body_length} characters")
        
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
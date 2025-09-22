#!/usr/bin/env python3
"""
Script to update the database with REAL articles from GitHub repository.
This will replace the short/incomplete articles with full detailed content.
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

def update_real_articles():
    """Update database with complete real articles from GitHub repository"""
    
    # Complete articles from GitHub repository
    real_articles = [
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
        }
    ]
    
    print("=== UPDATING DATABASE WITH REAL ARTICLES ===")
    
    for article in real_articles:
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

def main():
    """Main function to update real articles"""
    print("UPDATING DATABASE WITH REAL ARTICLES FROM GITHUB")
    print("=" * 60)
    
    try:
        update_real_articles()
        
        print("\n" + "=" * 60)
        print("REAL ARTICLES UPDATE COMPLETED SUCCESSFULLY!")
        
        # Show final counts
        article_count = db.articles.count_documents({})
        print(f"Total articles in database: {article_count}")
        
        # Show updated articles
        updated_articles = list(db.articles.find({}, {"title": 1, "body": 1}))
        print("\nUpdated articles with content lengths:")
        for article in updated_articles:
            body_length = len(article.get("body", ""))
            print(f"  - {article.get('title', 'No Title')}: {body_length} characters")
        
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
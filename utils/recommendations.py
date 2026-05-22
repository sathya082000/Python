from data.cities_data import CITIES_DATA

def filter_by_category(places, category):
    """Filter places by category"""
    if category == "All" or not category:
        return places
    return [place for place in places if place['category'] == category]

def get_recommendations(city, category, budget):
    """Get personalized recommendations based on criteria"""
    places = CITIES_DATA[city]["places"]
    
    # Filter by category if not all
    if category and category != "All":
        places = [p for p in places if p['category'] == category]
    
    # Filter by budget
    budget_map = {
        "Budget": ["Budget"],
        "Moderate": ["Budget", "Moderate"],
        "Luxury": ["Budget", "Moderate", "Luxury"]
    }
    places = [p for p in places if p['cost'] in budget_map.get(budget, ["Budget", "Moderate", "Luxury"])]
    
    # Sort by rating
    places = sorted(places, key=lambda x: x['rating'], reverse=True)
    
    return places[:5]  # Return top 5 recommendations

def get_temples_by_city(city):
    """Get all temples in a specific city"""
    all_places = CITIES_DATA.get(city, {}).get("places", [])
    return [place for place in all_places if place['category'] == "Spiritual"]

def get_heritage_sites():
    """Get all UNESCO heritage sites"""
    heritage_sites = []
    for city, data in CITIES_DATA.items():
        for place in data["places"]:
            if "UNESCO" in place['description'] or place['category'] in ["Historical", "Architectural"]:
                heritage_sites.append({
                    "name": place['name'],
                    "city": city,
                    "category": place['category'],
                    "rating": place['rating']
                })
    return heritage_sites

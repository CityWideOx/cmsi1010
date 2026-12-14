import csv
from collections import Counter
import matplotlib.pyplot as plt

with open("Export.csv") as f:
    reader = csv.DictReader(f)
    markets = list(reader)

PRODUCT_COLUMNS = [
    "Bakedgoods", "Cheese", "Crafts", "Flowers", "Eggs", "Seafood", "Herbs",
    "Vegetables", "Honey", "Jams", "Maple", "Meat", "Nursery", "Nuts", "Plants",
    "Poultry", "Prepared", "Soap", "Trees", "Wine", "Coffee", "Beans", "Fruits",
    "Grains", "Juices", "Mushrooms", "PetFood", "WildHarvested", "Tofu"
]


def market_counts_by_state():
    return dict(Counter(m['State'] for m in markets))


def cities_with_multiple_markets():
    """Return a dict of 'City, State' -> count for cities with more than one market."""
    counts = Counter((m['city'].strip(), m['State'].strip()) for m in markets)
    return {f"{city}, {state}": count for (city, state), count in counts.items() if count > 1}


def state_with_most_markets():
    """Return the name of the state with the most farmers markets."""
    counts = market_counts_by_state()
    return max(counts, key=counts.get)


def average_markets_per_state():
    """Return the average number of farmers markets per state."""
    counts = market_counts_by_state()
    return sum(counts.values()) / len(counts)


def state_with_highest_snap_percentage():
    """Return the state where the highest percentage of markets accept SNAP."""
    snap_counts = Counter()
    total_counts = Counter()
    for m in markets:
        state = m['State'].strip()
        total_counts[state] += 1
        if m['SNAP'].strip() == 'Y':
            snap_counts[state] += 1
    percentages = {state: snap_counts[state] / total_counts[state] for state in total_counts}
    return max(percentages, key=percentages.get)


def most_common_products(n=10):
    """Return the top n products by number of markets carrying them."""
    counts = Counter()
    for product in PRODUCT_COLUMNS:
        counts[product] = sum(1 for m in markets if m.get(product, '').strip() == 'Y')
    return counts.most_common(n)


def plot_market_histogram():
    state_counts = market_counts_by_state()
    plt.bar(state_counts.keys(), state_counts.values())
    plt.xticks(rotation=90)
    plt.xlabel('State')
    plt.ylabel('Number of Farmers Markets')
    plt.title('Farmers Markets by State')
    plt.tight_layout()
    plt.show()

def states_with_no_snap():
    """Return a list of states where no markets accept SNAP."""
    snap_states = {m['State'].strip() for m in markets if m['SNAP'].strip() == 'Y'}
    all_states = {m['State'].strip() for m in markets}
    return sorted(all_states - snap_states)


def most_common_locations():
    """Return the most common location types (parking lot, church, etc.)."""
    counts = Counter(m['Location'].strip() for m in markets if m['Location'].strip())
    return counts.most_common(10)


def markets_open_year_round():
    """Return markets that appear to be open year round (Jan to Dec)."""
    result = []
    for m in markets:
        season = m.get('Season1Date', '').strip().lower()
        if '01/01' in season or 'january' in season or 'jan' in season:
            if '12/31' in season or 'december' in season or 'dec' in season:
                result.append(m['MarketName'].strip())
    return result



print("State with most markets:", state_with_most_markets())
print(f"Average markets per state: {average_markets_per_state():.1f}")
print("State with highest SNAP %:", state_with_highest_snap_percentage())
print("Top 10 products:", most_common_products())
print("Cities with multiple markets (sample):", list(cities_with_multiple_markets().items())[:5])
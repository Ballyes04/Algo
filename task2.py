import time
from datetime import datetime

def heapsort(arr, key):
    """
    Sorts an array using the heap sort algorithm, a classic example of O(n log n) complexity.
    This function demonstrates a divide-and-conquer strategy by organizing the data into a heap structure.

    Args:
        arr (list of dicts): The list of dictionaries to be sorted.
        key (str): The key in the dictionaries by which to sort.
    """
    def heapify(n, i):
        # Maintains the heap property.
        largest = i
        left = 2 * i + 1    # left child index
        right = 2 * i + 2   # right child index

        # Check if left or right child is larger than root
        if left < n and arr[i][key] < arr[left][key]:
            largest = left
        if right < n and arr[largest][key] < arr[right][key]:
            largest = right

        # Change root if needed and continue heapifying
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(n, largest)

    n = len(arr)
    # Build a maxheap.
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # One by one extract elements
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(i, 0)


def quicksort_total_amounts(total_amounts, reverse=False):
    """
    Sorts an array using the quick sort algorithm iteratively.

    Args:
        total_amounts (list): List of total amounts to sort.
        reverse (bool): Whether to sort in descending order (default is ascending).
    """
    if len(total_amounts) <= 1:
        return total_amounts

    stack = [(0, len(total_amounts) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot = total_amounts[high]
            i = low - 1
            for j in range(low, high):
                if (total_amounts[j] > pivot) ^ reverse:
                    i += 1
                    total_amounts[i], total_amounts[j] = total_amounts[j], total_amounts[i]
            total_amounts[i + 1], total_amounts[high] = total_amounts[high], total_amounts[i + 1]
            stack.append((low, i))
            stack.append((i + 2, high))

    return total_amounts

def calculate_speed(trip):
    """
    Calculates the speed of a taxi trip using the pickup and dropoff times and the trip distance.
    Applies time complexity O(1) for each call, directly calculating speed from input parameters.

    Args:
        trip (dict): A dictionary containing 'tpep_pickup_datetime', 'tpep_dropoff_datetime', and 'trip_distance' keys.

    Returns:
        float: The calculated speed in units per hour.
    """
    pickup_time = datetime.fromisoformat(trip['tpep_pickup_datetime'][:-1])
    dropoff_time = datetime.fromisoformat(trip['tpep_dropoff_datetime'][:-1])
    trip_duration_hours = (dropoff_time - pickup_time).seconds / 3600  # Convert duration to hours
    trip_speed = float(trip['trip_distance']) / trip_duration_hours if trip_duration_hours > 0 else 0
    return trip_speed

def get_sorted_values(data, key):
    """
    Retrieves and sorts values from a list of dictionaries based on a specified key.
    Utilizes heapsort to order the data, demonstrating an application of heap sort in data retrieval.

    Args:
        data (list of dicts): The data to sort.
        key (str): The key in the dictionary to sort by.

    Returns:
        list: A list of values sorted in descending order based on the key.
    """

    # Sort data by the given key
    heapsort(data, key)
    # Extract the top 10 elements based on the key and reverse the list
    top_values = [trip[key] for trip in data]  # Take the last 10 elements
    top_values.reverse()  # Reverse to get descending order
    return top_values


def get_pickups_per_zone(data):
    """
    Counts the number of pickups in each zone using a dictionary to accumulate counts.
    Demonstrates the use of a hashmap (dictionary) for efficient data aggregation.

    Args:
        data (list of dicts): Taxi trip data, each containing a 'PULocationID'.

    Returns:
        dict: A dictionary with keys as zone IDs and values as the count of pickups in each zone.
    """
    zone_pickups = {}
    for trip in data:
        zone = trip['PULocationID']
        zone_pickups[zone] = zone_pickups.get(zone, 0) + 1
    return zone_pickups

def get_speed_stats(data):
    """
    Calculates the minimum, maximum, and average speed from a list of trip data.
    Applies the map function to process each trip, then uses min, max, and sum functions to derive statistics.

    Args:
        data (list of dicts): The trip data.

    Returns:
        tuple: Contains min, average, and max speeds calculated from the data.
    """
    speeds = [calculate_speed(trip) for trip in data]
    min_speed = min(speeds)
    avg_speed = sum(speeds) / len(speeds)
    max_speed = max(speeds)
    return min_speed, avg_speed, max_speed

def load_data(filename):
    """
    Loads data from a CSV file into a list of dictionaries.
    Each row in the CSV becomes a dictionary, with keys derived from the headers.

    Args:
        filename (str): The path to the CSV file.

    Returns:
        list of dicts: Loaded data where each row is a dictionary.
    """
    with open(filename, 'r') as file:
        headers = next(file).strip().split(',')
        data = [dict(zip(headers, line.strip().split(','))) for line in file]
    return data

import time

def main():
    data = load_data('nyc_dataset_small.txt')

    # Convert 'total_amount' and 'tip_amount' to float for sorting
    for trip in data:
        trip['total_amount'] = float(trip['fare_amount']) + float(trip['tip_amount'])
        trip['tip_amount'] = float(trip['tip_amount'])

    # Getting total_amounts in descending order using heapsort
    start_time = time.time()
    top_total_amounts = get_sorted_values(data, 'total_amount')
    end_time = time.time()
    print("Heapsort Execution Time for Total Amounts:", end_time - start_time)
    print("Descending total amounts (Heapsort):", top_total_amounts)

    # Assuming 'data' contains the dataset
    total_amounts = [float(trip['total_amount']) for trip in data]

    # Getting total_amounts in descending order using quicksort
    start_time = time.time()
    sorted_total_amounts = quicksort_total_amounts(total_amounts)
    end_time = time.time()
    print("Quicksort Execution Time for Total Amounts:", end_time - start_time)
    print("Descending total amounts (Quicksort):", sorted_total_amounts)

    # Since data is now sorted, reload it to unsort it for the next sort
    data = load_data('nyc_dataset_small.txt')
    for trip in data:
        trip['tip_amount'] = float(trip['tip_amount'])

    # Getting tip amounts in descending order
    start_time = time.time()
    top_tip_amounts = get_sorted_values(data, 'tip_amount')
    end_time = time.time()
    print("Heapsort Execution Time for Tip Amounts:", end_time - start_time)
    print("Descending tip amounts (Heapsort):", top_tip_amounts)

    # Calculate and display speed statistics
    start_time = time.time()
    min_speed, avg_speed, max_speed = get_speed_stats(data)
    end_time = time.time()
    print("Speed Calculation Execution Time:", end_time - start_time)
    print("Speed Statistics:", {"Min": min_speed, "Avg": avg_speed, "Max": max_speed})

    # Get number of pickups per zone
    start_time = time.time()
    pickups_per_zone = get_pickups_per_zone(data)
    end_time = time.time()
    print("Pickups per Zone Calculation Execution Time:", end_time - start_time)
    print("Pickups per Zone:", pickups_per_zone)

if __name__ == "__main__":
    main()
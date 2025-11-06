# Luiss - Management and Computer Science - Algorithm 2022/2023 
# Please fill the empty parts with your solution
from typing import Tuple, List, Dict
from datetime import datetime
import csv

def read_file(file_path: str) -> Tuple[List[Tuple[int, float, float, float]], List[Tuple[str, str, float]]]:
    """
    Reads and processes a CSV file into structured data formats.
    Demonstrates linear complexity O(n) as each line is processed once.
    
    Args:
        file_path (str): The file path to the CSV data.
        
    Returns:
        Tuple containing two lists: one for trip statistics and another for speed calculations.
    """
    try:
        data = []
        with open(file_path, 'r') as file:
            lines = file.readlines()
            # Skip the header to process only the data entries
            lines = lines[1:]
            data_stats = []
            data_speed = []
            for line in lines:
                values = line.strip().split(',')
                if len(values) < 16:
                    continue  # Ensure all required values are present

                try:
                    # Data conversion from string to appropriate types
                    passenger = int(float(values[3]))
                    fare = float(values[10])
                    total = float(values[15])
                    tip = float(values[13])
                    # Append statistics data
                    data_stats.append((passenger, fare, total, tip))
                except ValueError:
                    continue  # Skip lines with conversion issues

                # Prepare speed data
                pickup_time = values[1]
                dropoff_time = values[2]
                distance = float(values[4])
                data_speed.append((pickup_time, dropoff_time, distance))

        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
            return data_stats, data_speed, data
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return [], []
    try:
        data = []
        with open(file_path, 'r') as file:
            lines = file.readlines()
            # Skip the header line
            lines = lines[1:]
            data_stats = []
            data_speed = []
            for line in lines:
                # Split each line into values
                values = line.strip().split(',')
                # Check if all values are present
                if len(values) < 16:
                    continue
                # Convert string values to appropriate data types for statistics
                try:
                    passenger = int(float(values[3]))
                    fare = float(values[10])
                    total = float(values[15])
                    tip = float(values[13])
                except ValueError:
                    continue  # Skip this line if conversion fails
                # Convert string values to appropriate data types for speed
                pickup_time = values[1]
                dropoff_time = values[2]
                distance = float(values[4])  # Assuming distance is at index 4
                # Append data to the respective lists
                data_stats.append((passenger, fare, total, tip))
                data_speed.append((pickup_time, dropoff_time, distance))
        
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
            return data_stats, data_speed, data
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return [], []

def calculate_stats(data: List[Tuple[int, float, float, float]]) -> Tuple[float, float, float]:
    """
    Calculates minimum, maximum, and average values for given trip statistics.
    Demonstrates use of aggregation functions and conditional logic, reflecting O(n) complexity.
    
    Args:
        data (List[Tuple[int, float, float, float]]): List of tuples containing trip data.
        
    Returns:
        Dictionary of dictionaries containing calculated statistics.
    """
    if not data:
        return 0.0, 0.0, 0.0

    try:
        # Initialize variables to store min, max, and sum for each statistic
        min_passenger = min_fare = min_total = min_tip = float('inf')
        max_passenger = max_fare = max_total = max_tip = 0.0
        sum_passenger = sum_fare = sum_total = sum_tip = 0.0

        # Iterate over each tuple in the data
        for record in data:
            passenger, fare, total, tip = record
            # Update min and max values
            min_passenger = min(min_passenger, passenger)
            min_fare = min(min_fare, fare)
            min_total = min(min_total, total)
            min_tip = min(min_tip, tip)

            max_passenger = max(max_passenger, passenger)
            max_fare = max(max_fare, fare)
            max_total = max(max_total, total)
            max_tip = max(max_tip, tip)

            # Update sum
            sum_passenger += passenger
            sum_fare += fare
            sum_total += total
            sum_tip += tip

        # Calculate averages
        avg_passenger = sum_passenger / len(data)
        avg_fare = sum_fare / len(data)
        avg_total = sum_total / len(data)
        avg_tip = sum_tip / len(data)

        return {"min": min_passenger, "max": max_passenger, "avg": avg_passenger}, {"min": min_fare, "max": max_fare, "avg": avg_fare}, \
               {"min": min_total, "max": max_total, "avg": avg_total}, {"min": min_tip, "max": max_tip, "avg": avg_tip}

    except Exception as e:
        print(f"An error occurred: {e}")
        return 0.0, 0.0, 0.0

#Create a function that calculate the speed of a trip in Kmh and calculate same metrics as before

def calculate_speed(data: List[Tuple[str, str, float]]) -> Tuple[float, float, float]:
    """
    Calculates the speed of each trip and provides min, max, and average speeds.
    Applies datetime parsing and division, showcasing practical use of Python's datetime module.
    
    Args:
        data (List[Tuple[str, str, float]]): List of tuples with pickup, dropoff times and distance.
        
    Returns:
        Dictionary of min, max, and average speed values.
    """
    try:
        speeds = []
        for pickup_time, dropoff_time, distance in data:
            # Calculate trip duration in hours
            pickup_datetime = datetime.strptime(pickup_time, "%Y-%m-%dT%H:%M:%S.%f")
            dropoff_datetime = datetime.strptime(dropoff_time, "%Y-%m-%dT%H:%M:%S.%f")
            trip_duration_hours = (dropoff_datetime - pickup_datetime).total_seconds() / 3600

            # Calculate speed in km/h, handle division by zero
            if trip_duration_hours != 0:
                speed_kmh = distance / trip_duration_hours
                speeds.append(speed_kmh)

        if speeds:
            min_speed = min(speeds)
            max_speed = max(speeds)
            avg_speed = sum(speeds) / len(speeds)
            return min_speed, max_speed, avg_speed
        else:
            return 0.0, 0.0, 0.0
    except Exception as e:
        print(f"An error occurred: {e}")
        return 0.0, 0.0, 0.0

 #Count the number of trips outgoing from the following pickup zones: 1 (Newark), 132 (JFK Airport), 74 (East Harlem Manhattan), 43 (Central Park) the zones should be expressed in plain text rather than their codified version, you will have CSV with all the codes and their respective zone

def count_trips(data: List[Tuple[int, int]], zones: Dict[int, str]) -> Dict[str, int]:
    zone_counts = {zone_name: 0 for zone_name in zones.values()}
    for trip in data:
        zone_id = int(trip['PULocationID'])
        if zone_id in zones:
            zone_counts[zones[zone_id]] += 1
    return zone_counts


def main():
    file_paths = ["nyc_dataset_small.txt", "nyc_dataset_medium.txt"]
    for file_path in file_paths:
        print()
        print("Data for "+file_path)
        data_stats, data_speed, data = read_file(file_path)
        if data_stats and data_speed:
            stats = calculate_stats(data_stats)
            speed_stats = calculate_speed(data_speed)
            print("Statistics:")
            print("Passenger count:", stats[0])
            print("Fare amount:", stats[1])
            print("Total amount:", stats[2])
            print("Tip amount:", stats[3])
            print("Speed:")
            print("Minimum speed:", speed_stats[0], "km/h")
            print("Maximum speed:", speed_stats[1], "km/h")
            print("Average speed:", speed_stats[2], "km/h")

            # Read zone data from a separate file or define it in the code
            zones = {1: "Newark", 132: "JFK Airport", 74: "East Harlem Manhattan", 43: "Central Park"}

            
            trip_counts = count_trips(data, zones)
            print("Trip Counts by Pickup Zone:")
            for zone, count in trip_counts.items():
                print(f"{zone}: {count} trips")

if __name__ == "__main__":
    main()
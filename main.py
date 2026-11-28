from performance import create_performance_chart
# SMART COURIER PLANNING SYSTEM

from parcels import parcels, vehicle_capacity
from sorting import merge_sort
from knapsack import knapsack
from graph import graph, dijkstra
from route import nearest_neighbor
from performance import measure_time, display_performance, test_dataset_sizes


def main():

    print("=" * 50)
    print("       SMART COURIER PLANNING SYSTEM")
    print("=" * 50)

    # PHASE 1: PARCEL SORTING
    sorted_parcels, sort_time = measure_time(
        merge_sort, parcels.copy()
    )

    print("\n1. PARCEL PRIORITY SORTING")

    for parcel in sorted_parcels:
        print(parcel)

    # PHASE 2: DYNAMIC PROGRAMMING
    (selected, total_value), knapsack_time = measure_time(
        knapsack, sorted_parcels, vehicle_capacity
    )

    print("\n2. OPTIMIZED PACKING PLAN")
    print("Vehicle Capacity:", vehicle_capacity)

    total_weight = sum(p["weight"] for p in selected)

    for parcel in selected:
        print(
            "Selected Parcel:", parcel["id"],
            "| Destination:", parcel["destination"],
            "| Weight:", parcel["weight"]
        )

    print("Total Weight:", total_weight)
    print("Total Parcel Value:", total_value)

    # PHASE 3: DIJKSTRA SHORTEST PATH
    distances, dijkstra_time = measure_time(
        dijkstra, graph, "Warehouse"
    )

    print("\n3. SHORTEST PATH FROM WAREHOUSE")

    for location, distance in distances.items():
        print(location, ":", distance)

    # PHASE 4: NEAREST NEIGHBOR ROUTE
    (route, route_distance), route_time = measure_time(
        nearest_neighbor, graph, "Warehouse"
    )

    print("\n4. DELIVERY ROUTE")
    print(" -> ".join(route))
    print("Total Route Distance:", route_distance)

    # PHASE 5: PERFORMANCE REPORT
    results = {
        "Merge Sort": sort_time,
        "Knapsack DP": knapsack_time,
        "Dijkstra": dijkstra_time,
        "Nearest Neighbor": route_time
    }

    display_performance(results)


if __name__ == "__main__":

    main()

    # Test different dataset sizes
    test_dataset_sizes()
if __name__ == "__main__":
    main()
    test_dataset_sizes()
    create_performance_chart()
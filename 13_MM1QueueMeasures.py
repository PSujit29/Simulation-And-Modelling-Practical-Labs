# Write a program to calculate measures of a M/M/1 Queue for a given value of Arrival Rate and Service Rate.1

# M/M/1 Queue Measures
def mm1_queue_measures(arrival_rate, service_rate):
    if service_rate <= arrival_rate:
        return "System is unstable. Service rate must be greater than arrival rate."

    # Calculate measures
    utilization = arrival_rate / service_rate
    average_number_in_system = utilization / (1 - utilization)
    average_time_in_system = 1 / (service_rate - arrival_rate)
    average_number_in_queue = utilization ** 2 / (1 - utilization)
    average_time_in_queue = utilization / (service_rate - arrival_rate)

    return {
        "Utilization": utilization,
        "Average Number in System": average_number_in_system,
        "Average Time in System": average_time_in_system,
        "Average Number in Queue": average_number_in_queue,
        "Average Time in Queue": average_time_in_queue
    }

def main():
    arrival_rate = float(input("Enter the arrival rate (λ): "))
    service_rate = float(input("Enter the service rate (μ): "))

    measures = mm1_queue_measures(arrival_rate, service_rate)
    
    if isinstance(measures, dict):
        print("\nM/M/1 Queue Measures:")
        for key, value in measures.items():
            print(f"{key}: {value:.4f}")
    else:
        print(measures)

if __name__ == "__main__":
    main()
    
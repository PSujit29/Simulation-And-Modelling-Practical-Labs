import random
import matplotlib.pyplot as plt

def visualize_pi(n_points=2000):
    x_inside, y_inside = [], []
    x_outside, y_outside = [], []
    
    for _ in range(n_points):
        x, y = random.uniform(-1, 1), random.uniform(-1, 1)
        
        # Check if point is inside the unit circle
        if x**2 + y**2 <= 1:
            x_inside.append(x)
            y_inside.append(y)
        else:
            x_outside.append(x)
            y_outside.append(y)

    # Setup the plot
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect('equal') # Keep the circle from looking like an oval
    
    # Plot the points
    ax.scatter(x_inside, y_inside, color='blue', s=1, label='Inside')
    ax.scatter(x_outside, y_outside, color='red', s=1, label='Outside')
    
    # Draw the boundary circle for reference
    circle = plt.Circle((0, 0), 1, color='black', fill=False, linewidth=2)
    ax.add_artist(circle)

    pi_estimate = 4 * len(x_inside) / n_points
    plt.title(f"Points: {n_points} | Estimated π: {pi_estimate}")
    plt.legend(loc='upper right')
    plt.show()

visualize_pi(5000) # You can increase this number for better resolution

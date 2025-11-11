import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create figure with better size and DPI
    plt.figure(figsize=(12, 7), dpi=100)

    # Create scatter plot
    # Use matplotlib to create a scatter plot using the Year column as the x-axis and the CSIRO Adjusted Sea Level column as the y-axis.
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], linewidth=0.2, label='Original Data')


    # Create first line of best fit
    # Use the linregress function from scipy.stats to get the slope and y-intercept of the line of best fit. 
    # Plot the line of best fit over the top of the scatter plot. 
    # Make the line go through the year 2050 to predict the sea level rise in 2050.
    reg = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_plus = pd.Series(range(1880, 2051))
    plt.plot(years_plus, reg.intercept + reg.slope * years_plus, 
             color='r', linewidth=2.5, label='Best Fit (1880-2050)', linestyle='-')


    # Create second line of best fit
    # Plot a new line of best fit just using the data from year 2000 through the most recent year in the dataset. 
    # Make the line also go through the year 2050 to predict the sea level rise in 2050 if the rate of rise continues as it has since the year 2000.
    # The x label should be Year, the y label should be Sea Level (inches), and the title should be Rise in Sea Level.
    df_recent_years = df[df['Year'] >= 2000]
    reg2 = linregress(df_recent_years['Year'], df_recent_years['CSIRO Adjusted Sea Level'])
    years_plus2 = pd.Series(range(2000, 2051))
    plt.plot(years_plus2, reg2.intercept + reg2.slope * years_plus2, 
             color='g', linewidth=2.5, label='Best Fit (2000-2050)', linestyle='-')


    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")


    
    # ONA's AI created the following when I told it I did not like the look of the graph I had made
    # Add grid for better readability
    plt.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    
    # Add legend
    plt.legend(loc='upper left', fontsize=10, framealpha=0.9)
    
    # Improve layout
    plt.tight_layout()

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
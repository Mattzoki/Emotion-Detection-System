import pandas
import matplotlib.pyplot as plt
import seaborn as sns

def plot_labels_with_counts(labels, values):
    total = sum(values)  # Sum up the values
    ax = sns.barplot(x=labels, y=values)  # Create a bar plot
    i=0
    # Add values above bars
    for v in values:
        percentage = f"{(v / total) * 100:.2f}%"
        # Adjust the vertical position for the text based on the bar's height
        ax.text(i,  max(values), percentage, ha='center', va='bottom')
        i=i+1

    plt.show()

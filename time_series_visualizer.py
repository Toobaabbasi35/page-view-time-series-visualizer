
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar


# Import and clean the data
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    index_col='date',
    parse_dates=True
)

# Remove the top and bottom 2.5% of page views
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


# 1. Draw the Line Plot
def draw_line_plot():

    # Create a copy of the data
    df_line = df.copy()

    # Create the figure
    fig, ax = plt.subplots(figsize=(12, 6))

    # Draw the line chart
    ax.plot(df_line.index, df_line['value'], color='red')

    # Add title and labels
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save and return the figure
    fig.savefig('line_plot.png')

    return fig


# 2. Draw the Bar Plot
def draw_bar_plot():

    # Create a copy of the data
    df_bar = df.copy()

    # Extract year and month
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # Group by year and month and calculate average page views
    df_bar = df_bar.groupby(
        ['year', 'month']
    )['value'].mean().unstack()

    # Change month numbers to month names
    df_bar.columns = [
        calendar.month_abbr[m] for m in df_bar.columns
    ]

    # Create bar chart
    fig = df_bar.plot(
        kind='bar',
        figsize=(12, 6)
    ).figure

    # Add labels and legend title
    ax = fig.axes[0]
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    # Save and return the figure
    fig.savefig('bar_plot.png')

    return fig


# 3. Draw the Box Plot
def draw_box_plot():

    # Create a copy of the data
    df_box = df.copy()

    # Reset index
    df_box.reset_index(inplace=True)

    # Extract year and month
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.month

    # Convert month numbers to month abbreviations
    df_box['month_name'] = df_box['date'].dt.strftime('%b')

    # Set month order from January to December
    month_order = list(calendar.month_abbr)[1:]

    df_box['month_name'] = pd.Categorical(
        df_box['month_name'],
        categories=month_order,
        ordered=True
    )

    # Create two adjacent box plots
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Year-wise box plot
    sns.boxplot(
        x='year',
        y='value',
        data=df_box,
        ax=axes[0]
    )

    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Month-wise box plot
    sns.boxplot(
        x='month_name',
        y='value',
        data=df_box,
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Save and return the figure
    fig.savefig('box_plot.png')

    return fig

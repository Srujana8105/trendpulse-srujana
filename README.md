# TrendPulse: What's Actually Trending Right Now

This project is a simple data pipeline built using Python. The goal is to collect real-time trending data from the HackerNews API, clean it, analyze it, and visualize the results step by step.

## What this project does

The project is divided into four tasks:

**Task 1: Data Collection**

* Fetches top stories from the HackerNews API
* Extracts useful fields like title, score, comments, author, etc.
* Assigns a category to each story based on keywords
* Saves the collected data into a JSON file

**Task 2: Data Cleaning**

* Loads the JSON data into a Pandas DataFrame
* Removes duplicate entries
* Handles missing values
* Filters out low-quality posts
* Saves the cleaned data as a CSV file

**Task 3: Data Analysis**

* Performs basic analysis using Pandas and NumPy
* Calculates statistics like mean, median, and standard deviation
* Finds highest and lowest scores
* Identifies the most common category
* Adds new columns like engagement and popularity
* Saves the analyzed data as a new CSV file

**Task 4: Data Visualization**

* Creates charts using Matplotlib:

  * Top 10 stories by score
  * Number of stories per category
  * Score vs number of comments
* Saves all charts as image files
* Also creates a combined dashboard

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Requests (for API calls)

## Project Structure

trendpulse-yourname/
│
├── data/
│   ├── trends_YYYYMMDD.json
│   ├── trends_clean.csv
│   └── trends_analysed.csv
│
├── outputs/
│   ├── chart1_top_stories.png
│   ├── chart2_categories.png
│   ├── chart3_scatter.png
│   └── dashboard.png
│
├── task1_data_collection.py
├── task2_data_processing.py
├── task3_analysis.py
├── task4_visualization.py
└── README.md

## Notes

* The project is built step by step, where each task depends on the previous one
* All outputs are saved locally in folders for clarity
* Basic error handling is included in API calls to avoid crashes

## Conclusion

This project helped in understanding how to build a small end-to-end data pipeline — from collecting raw data to cleaning, analyzing, and visualizing it. It also shows how real-world data can be processed and turned into useful insights.

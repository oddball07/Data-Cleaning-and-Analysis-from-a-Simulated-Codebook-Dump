# Data Cleaning and Analysis from a Simulated Codebook Dump

## Overview:
This project focuses on cleaning and analyzing a simulated data dump, assumed to be provided by a platform like Codebook, in JSON format. The dataset represents information about users and pages, and the goal is to process this data to generate friend recommendations and page recommendations for users.

The project is intentionally kept simple and is implemented without using external data-processing libraries such as numpy, pandas, or similar tools. All logic is built using core programming concepts and basic data structures.

## Problem Statement
Given a raw JSON data dump (assumed to be from Codebook) containing users and pages:

- Clean and structure the data
- Analyze relationships and interactions
- Suggest:
    - Friend recommendations for users
    - Page recommendations based on shared interests and activity
- All operations must be performed using basic language features, without relying on third-party data analysis libraries.


## Dataset Description
The dataset is a mock / assumed JSON data dump and includes:
- Users: User name, friends, and liked pages and ID
- Pages: Page ID and name

The data may include redundant, missing, or unstructured entries that need to be handled during the cleaning phase.

**Note**: This dataset is not an actual dump from Codebook. It is a simulated dataset created solely for learning and demonstration purposes.

## Approach
1. Understanding the Data
    - Read and explored the raw JSON data
    - Identified problems such as incomplete records, duplicate entries, and missing values
2. Data Cleaning
    - Removed duplicates and handled missing or inconsistent data
    - Restructured the data into a cleaner and more usable format
3. People You May Know
    - Implemented logic to recommend users based on mutual connections
    - Suggestions are derived from shared relationships between users
4. Pages You Might Like
    - Implemented logic to recommend pages based on user interests, activity and pages followed by the mutual connections
    - Recommendations are derived from similar page interactions among users

## Constraints
- No use of external libraries such as:
    - numpy
    - pandas
    - scikit-learn
- Only built-in language features and data structures are used

## Outcome
- Cleaned and structured dataset
- Working logic for:
    - Friend recommendation
    - Page recommendation
- Demonstrates practical understanding of data handling and basic recommendation systems

## Purpose
This project serves as a learning exercise to strengthen:
- JSON data handling
- Data cleaning technniques
- Logical problem-solving
- Recommendation system fundamentals
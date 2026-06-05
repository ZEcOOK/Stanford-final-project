# Meal Suggestion Generator

## Overview

Meal Suggestion Generator is a Python application developed as a final project for Stanford's CIP 2026

The program helps you estimate the number of calories burned during physical activity and provides meal suggestions based on your food preferences to support recovery after exercise.

The current version supports:

* Cycling
* Running
* Food preference selection
* Calorie estimation using MET (Metabolic Equivalent of Task) values
* Personalized meal recommendations based on selected foods

---

## Features

### Activity Selection

Users can choose from multiple activities:

1. Cycling
2. Running

### Calorie Calculation

The program estimates calories burned based on:

* User weight
* Distance covered
* Time spent exercising
* Activity-specific MET values

### Food Preferences

Users can select foods they are willing to eat from a predefined list.

Examples include:

* Rice
* Potatoes
* Fish
* Meat
* Eggs
* Tomatoes
* Broccoli
* Cheese
* Avocado

The selected foods are used when generating meal recommendations.

### Recovery Meal Suggestions

Based on:

* Calories burned
* Activity performed
* Food preferences

the program generates meal ideas intended to support post-workout recovery.

---

## How It Works

1. Select an activity.
2. Enter your weight.
3. Enter the distance covered.
4. Enter the time spent exercising.
5. The program calculates:

   * Average speed
   * Estimated calories burned
6. Select foods you are willing to eat.
7. Receive personalized meal suggestions.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd meal-suggestion-generator (or however you've named it)
```

Run the program:

```bash
python main.py
```

---

## Requirements

* Python 3.12+ (tested on Python 3.14)
* No additional libraries required for the core functionality

---
============================= !!!!! ============================= 

## AI Integration

All versions of this project include AI-powered meal generation.

Users will need their own API key to access the AI functionality.

API keys are not included in this repository for security reasons.

See the "apikey_template.py" file for detailed instructions on how to generate your own API key.
1. Download the apikey_template.py (should happen when you clone the repo)
2. Rename the copy to apikey.py
3. Paste your API key into OPENAI_API_KEY

The core calorie calculation and food selection features work independently of AI integration.

============================= !!!!! ============================= 

---

## Future Improvements

Future enhancements include (but are not limited to):

* Additional activities (walking, swimming, hiking, strength training)
* New logic for calculating burned calories for activities that don't include time/speed measurements 
* Include elevation factor for activities such as running and cycling
* Include a gender selection option (adjust the calculations accordingly)
* Expanded food database
* Food categories and dietary restrictions
* An additional selection menu for choosing the desired meal effect (i.e muscle recovery, weight loss, muscle build, etc.) which will be taken into consideration by the AI
* Accounting for BMR (Basal Metabolic Rate) when calculating the overall calories burned (will no longer be limited to just the specific activity)
* Graphical User Interface (GUI)
* Nutritional breakdown of meals
* Save user preferences


---

## Educational Purpose

This project was created as part of Stanford's introductory Python programming curriculum and serves as a demonstration of:

* Functions
* Loops
* Conditional logic
* Lists
* User input handling
* Program design and decomposition
* Basic fitness and nutrition calculations

---

## Author

Rado Neshev
Stanford Intro to Python – Final Project

# Hurricane Irma Tracker

A Python data-visualization project built with the `turtle` graphics module to animate the path and wind intensity of Hurricane Irma across the Atlantic using historical 2017 storm data.

## Features
* **Path Animation:** Plots Hurricane Irma's trajectory step-by-step using latitude and longitude coordinates mapped directly onto a background chart of the Atlantic basin.
* **Saffir-Simpson Color Coding:** Dynamically changes the path color to reflect storm strength:
  * **Red:** Category 5 ($\ge 157\text{ mph}$)
  * **Orange:** Category 4 ($130\text{–}156\text{ mph}$)
  * **Yellow:** Category 3 ($111\text{–}129\text{ mph}$)
  * **Green:** Category 2 ($96\text{–}110\text{ mph}$)
  * **Blue:** Category 1 ($74\text{–}95\text{ mph}$)
  * **White:** Non-hurricane strength ($< 74\text{ mph}$)
* **Proportional Line Thickness:** Scales the pen thickness according to the hurricane category so peak intensity phases stand out clearly.
* **Category Labels:** Displays the storm's category label along hurricane-strength points while leaving tropical storm and depression points unlabeled.

## Project Structure
Keep the original directory structure intact, so the script can locate the data and map assets:
```text
├── irma.py
├── data/
│   └── irma.csv
└── images/
    ├── atlantic-basin.png
    └── hurricane.gif

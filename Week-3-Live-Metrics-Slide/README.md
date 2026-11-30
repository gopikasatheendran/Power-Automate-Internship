# Week 3 – Live Metrics Slide

## Task Overview

Week 3 focused on creating a management-level live metrics slide using the existing RFP Deal Tracker.

The required metrics were:

- Total Deals
- Win Ratio
- Lost Ratio
- In Progress

The objective was to use the deal data to calculate these metrics and automatically reflect the updated values in a PowerPoint presentation.

## Approach Taken

I first updated the existing SharePoint RFP Deal Tracker by adding an **Outcome** field with three choices:

- Pending
- Won
- Lost

The overall approach was:

**SharePoint Deal Data → Metric Calculation → Python Script → PowerPoint Template → Updated PPT**

## PowerPoint Template

A PowerPoint template was created with the required management metrics and visual layout.

Instead of creating a new presentation design every time the data changed, the template was used as the base presentation. The Python script updates the relevant metric values while keeping the existing slide design and layout.

The completed presentation is included as:

`Live-Metrics-Slide.pptx`

## Python Script Approach

A Python script was created to automate the PowerPoint generation process.

The script follows these main steps:

1. **Read the source data**
   - The script works with the available deal data and identifies the values required for the four metrics.

2. **Calculate the metrics**
   - Total Deals is calculated from the deal records.
   - Won and Lost deals are identified using the Outcome field.
   - Win Ratio and Lost Ratio are calculated based on the total number of deals.
   - In Progress is calculated using the relevant deal status.

3. **Use the PowerPoint template**
   - The script uses a predefined PowerPoint template as the base.
   - The existing slide design, layout and formatting are retained.

4. **Replace the metric values**
   - The script identifies the relevant text elements in the template.
   - The existing metric values are replaced with the newly calculated values.

5. **Generate a new PowerPoint**
   - After updating the values, the script saves a new PowerPoint presentation rather than modifying the original template.
   - This keeps the template available for generating future versions.

6. **Automatic refresh**
   - The process is configured to run at **300-second intervals (5 minutes)**.
   - This allows the generated PowerPoint to be refreshed periodically so that the displayed metrics can reflect the latest available data.

### Process Flow

```text
SharePoint Deal Tracker
          ↓
     Deal Data
          ↓
   Calculate Metrics
          ↓
     Python Script
          ↓
   PowerPoint Template
          ↓
 Replace Metric Values
          ↓
 Generate Updated PPT
          ↓
     Refresh every
       300 seconds
```

## Challenges Faced

One of the main challenges was making sure that the Python script changed only the required metric values while preserving the original PowerPoint template and formatting.

Another challenge was ensuring that the metric calculations matched the business requirements. For example, the Win Ratio and Lost Ratio needed to use the correct total number of deals as the denominator.

I also had to consider the difference between updating an existing presentation and generating a new presentation from a template. Using the template as the source made the process more repeatable and reduced the need to manually recreate the slide.

## How I Arrived at the Solution

I broke the requirement into separate stages: **data → calculations → template → value replacement → output**.

Instead of manually changing the PowerPoint whenever the deal data changed, I used the PowerPoint as a reusable template and designed the Python script to update the required values automatically.

The script therefore separates the **business logic**, where the metrics are calculated, from the **presentation logic**, where those values are placed into the PowerPoint.

The 300-second refresh interval was then used to periodically run the process and generate an updated presentation based on the latest available values.

## Limitations

The Python-based solution still depends on the environment in which the script is executed.

For the process to work continuously, the machine or execution environment must remain available and have access to the required source data and files.

Other considerations include:

- SharePoint authentication and permissions
- Secure access to the source data
- Availability of the Python execution environment
- Correct location and naming of the PowerPoint template
- Maintaining the template if the slide design changes
- Ensuring that the metric text elements used by the script remain identifiable

The 300-second refresh provides periodic updates, but it is not the same as an event-triggered update immediately after every SharePoint change.

## Key Learning

This task helped me understand how Python can be used to connect **business data, metric calculations and PowerPoint generation**.

I learned how to create a reusable presentation template, programmatically replace values, generate a new presentation and automate the refresh process.

The task also helped me understand the practical limitations of custom automation, particularly around data access, execution environments, authentication and maintaining the template structure.

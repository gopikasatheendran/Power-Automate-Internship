# Week 2 – Approvals, Escalation and Weekly Digest

## Task Overview

In Week 2, the automation was extended from basic notifications to more structured business workflows involving **approvals, overdue escalation and weekly reporting**.

The objective was to make the RFP Deal Tracker more proactive by automatically identifying deals that required action and communicating the relevant information to users.

## 1. Approval Workflow

### Approach Taken

I created an approval workflow that was triggered when a deal was created or modified. The flow used the SharePoint deal information to start an approval process and communicate the approval request through the available Microsoft services.

I tested different approval outcomes to verify that the flow responded correctly to the approval result.

### Challenge

During testing, the approval result initially did not behave as expected. The displayed result appeared inconsistent with the action taken.

### Solution

I reviewed the approval action configuration and the values being returned by the approval connector. By checking the run history and testing the approval again, I identified the configuration issue and corrected the flow.

This helped me understand that troubleshooting should be done by checking the actual output of each action rather than assuming that the displayed result is coming from the expected field.

---

## 2. Overdue Escalation

### Approach Taken

The second workflow was designed to identify deals whose due dates had passed and escalate them.

The flow used:

**Recurrence → Get Items → Apply to each → Condition → Notification / Update**

The SharePoint list was checked for relevant deals, and the flow evaluated the due date and status before deciding whether escalation was required.

### Challenges Faced

The main challenge was working with SharePoint date-time values.

I encountered errors related to date filtering, including an issue where the date value was not recognized correctly by the OData filter.

I also faced situations where actions inside the **Apply to each** or condition branches were skipped.

### How I Arrived at the Solution

I used the Power Automate run history to trace the flow from the beginning rather than treating the skipped action as an isolated problem.

I checked:
- The output of **Get Items**
- The values passed into **Apply to each**
- The condition result
- The True and False branches
- Dependencies between actions

I also tested the flow using different combinations of due dates and deal statuses.

This helped me understand that a skipped action does not necessarily mean that the action itself is broken. It can be caused by the previous condition evaluating differently from what was expected.

---

## 3. Weekly Digest

### Approach Taken

The third workflow was designed to generate a weekly summary of the deals.

The flow retrieved the SharePoint records and used **Data Operations – Select** to map the required fields. The selected data was then passed to **Create HTML Table** to prepare a structured summary that could be included in an email.

### Challenge

The main issue was again related to SharePoint date-time values while retrieving/filtering the required records.

I also had to understand how choice fields and Person fields should be represented when mapping them through the Select action.

### Solution

I inspected the actual output from SharePoint and used the Select action to explicitly map the required properties instead of directly passing the complete SharePoint objects.

This made the data easier to understand and allowed it to be formatted into an HTML table for the weekly digest.

## Key Learning

Week 2 helped me move beyond basic automation and understand **approval workflows, conditional logic, date handling, branching, data transformation, error troubleshooting and automated reporting**.

A major learning was that debugging Power Automate requires following the data through each action and understanding why an action was executed, skipped or failed.

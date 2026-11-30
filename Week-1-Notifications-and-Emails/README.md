# Week 1 – Notifications and Emails

## Task Overview

The first week focused on understanding the basic building blocks of Power Automate and creating automated notifications and emails based on changes in the RFP Deal Tracker.

## Approach Taken

I started by connecting the SharePoint/Microsoft List with Power Automate and used the **When an item is created or modified** trigger.

The flow was then designed to check the relevant deal information and send automated notifications based on the defined conditions. I worked with dynamic content from SharePoint and learned how information from one action can be passed to subsequent actions.

The flow was tested by creating and modifying different deal records to verify whether the expected notifications were generated.

## Challenges Faced

One of the initial challenges was understanding how Power Automate actions are connected and how dynamic content is passed between them. I also had to understand how conditions determine whether an action should execute.

Another challenge was testing the flow correctly because a small change in the SharePoint data could change the path taken by the flow.

## How I Arrived at the Solution

I approached the problems by checking the flow run history and examining each action individually. Instead of changing multiple actions at once, I tested the trigger, conditions and notification actions step by step.

This helped me understand how Power Automate evaluates conditions and how SharePoint data is used inside a workflow.

## Key Learning

This week helped me understand the fundamentals of **triggers, actions, conditions, dynamic content and automated email/notification workflows** in Power Automate.

# Natalie's software engineering internship at ACR

This document covers my internship at the American College of Radiology (ACR): what I worked on, a hard problem I solved, and what I learned. The dates are in my timeline document.

## Why I keep the details about ACR general

This was an internal project, so I keep the technical details general to respect the company's privacy. If you'd like to know more about my work there, please ask me directly, and I'll share what I can.

## What I worked on at ACR

I was a remote Software Engineering Intern. I took over an existing internal portal that helps the company's developers find documentation and coding standards.

It was a full-stack project, so I worked on the frontend, the backend, the cloud infrastructure and the deployment. The main tools I used were .NET, Angular, AWS, CloudFormation, Azure DevOps and Jira.

## What was hard about my first weeks at ACR

The documentation for the project was outdated, so even getting it to run on my own computer was hard. I was also taking over code that other people had written. Most of those developers were no longer with the company, so I didn't have anyone to ask.

## What I fixed and improved in the ACR portal

### 1. Issue Resolution & System Improvements

- Resolved 20+ issues and implemented improvements across the frontend and backend.
- Reconnected components and restored functionality in the portal.
- Investigated issues across the frontend, backend and infrastructure code to identify root causes and implement fixes.

### 2. Collaboration & Project Planning

- Met weekly with two managers to review progress, discuss technical blockers, and receive feedback on completed work.
- Proactively identified areas for improvement and proposed changes, while also incorporating managers' feedback and priorities.
- Translated discussions and improvement ideas into Jira tickets, prioritized tasks, and linked tickets to relevant pull requests and code changes to support future development and follow-up.

### 3. Code Reviews & Quality Assurance

- Submitted pull requests for manager review before merging changes into the main branch.
- Incorporated PR review feedback, made requested code adjustments, and refined implementations before merging.
- Tested completed changes to verify functionality and ensure fixes worked as expected.

### 4. Deployment & CI/CD Improvements

- Deployed updates to a sandbox environment for validation before promoting approved changes to production.
- Managed deployments through Azure DevOps.
- Worked on building a CI/CD pipeline to automate the development and release process, including automated tests.

## How I made the ACR portal load faster

Some parts of the portal kept requesting the same data again and again, which slowed down loading. I changed it so the data is refreshed on a schedule, and the portal reads a saved copy. This cut down the repeated requests and improved the loading.

The tradeoff with a saved copy is that the data can be a little out of date. That was fine here, because this data was only for reference.

## The image-loading problem: my hardest fix at ACR

One of my tasks was to fix a problem where some images weren't displaying in the portal. What initially seemed like a straightforward display issue turned out to require changes across multiple layers of the application: the frontend, the backend and the infrastructure.

I also didn't have the cloud permissions I needed. This is how I handled it:

1. I reported to two managers, and whichever one had time would take care of a request. I asked one of them for the permission, and explained why I needed it and how it would make my work more efficient.
2. He agreed and emailed the other department, and I created a ticket to request the permission.
3. I told him that because of this, I would need an extension to complete the task.

I traced the problem to its root cause, fixed it, and finished before my internship ended. The images displayed again across the portal.

## What I learned from the image-loading problem

A fix that looks small can touch the whole system. Now I know to break a problem down first, and to raise a blocker early instead of waiting.

## How I made the ACR project easier for the next developer

I reviewed the project's code and wrote documentation for it, including how to set it up and test it. I also removed old branches and other things nobody needed anymore. I wanted future developers to have an easier time understanding the project, maintaining it and adding to it.

## Who I worked with at ACR

I worked with several departments and with senior engineers.

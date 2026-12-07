# CS Endorsement: Data Workspace

Your workspace for Course 3 of First District RESA's Computer Science Endorsement. Every Course 3 program runs here, in your own copy of this repository, opened in GitHub Codespaces. There is nothing to install, and it runs on a Chromebook.

This is a second repository, separate from your Course 2 one. Your Course 2 work stays where it is.

## Start here (Lesson 1)

1. Click **Use this template**, then **Create a new repository**. Name it `cs-endorsement-data` and set it to **Public**.
2. In your new repository, click **Code**, open the **Codespaces** tab, and click **Create codespace on main**. The first start takes a few minutes.
3. Lesson 1 has you create a Supabase project and add two Codespaces secrets, `SUPABASE_URL` and `SUPABASE_KEY`. Give both secrets access to this repository.

## How Course 3 uses this repository

Each lesson has its own folder, and the README in each folder lists that lesson's files. The programs are already in each folder. In Lessons 4 to 6, a few marked lines are left for you to finish.

- `lesson1/`: Bridge Refresher and Supabase Setup
- `lesson2/`: Supabase and Advanced Database Concepts
- `lesson3/`: Advanced Internet Fundamentals and Network Hardware
- `lesson4/`: Data Collection and Ethical Storage
- `lesson5/`: Advanced Visualizations
- `lesson6/`: Network Security and Professional API Connections
- `lesson7/`: Industry Sessions and Partnership Implementation

Two Python libraries are installed for you when the codespace starts: `requests`, for talking to Supabase, and `matplotlib`, for the charts in Lesson 5.

## Saving your work

Work in a codespace is not on GitHub until you **commit** and **sync**. Open Source Control in the left sidebar, write a short message, click **Commit**, and then click **Sync Changes**.

A codespace stops after 30 minutes without activity. GitHub deletes a stopped codespace after 30 days. Anything you have committed and synced stays safe in this repository.

## Public means public

Anyone can read a public repository. Never put a key, a password, or student information in it. Your Supabase address and key live in Codespaces secrets, and your programs read them from there.

# A Simple Guide to Our AI Healthcare Team

Welcome to the documentation for our **Agentathon 2026** AI system! If you aren't super technical, don't worry. This guide explains exactly what we built, how our "AI team" functions, and what just happened during our live test run—minus all the complicated computer science jargon.

---

## 🏥 What Did We Build?
We built an autonomous "AI Hospital Administration Team" using a brand-new tool called the **Google Agent Development Kit (ADK)**. 

Instead of having one single ChatGPT-style bot try to do everything (and eventually make mistakes), we created three separate, highly specialized AI "Employees." They pass a task down an assembly line, double-checking each other's work just like a real corporate team. 

### Meet the Team (Our 3 Agents):
1. **The Data Engineer:** This AI doesn't just chat; it *hacks*. We gave it a special tool that allows it to actually write and execute real Python code on the computer. Its only job is to look at messy, human-error-filled hospital spreadsheets, write custom scripts to fix the formatting errors, and output a shiny, clean dataset.
2. **The Medical Analyst:** Once the data is clean, it gets handed to the Analyst. This AI acts as our Chief Medical Officer. It reads the clean data to find hidden hospital trends, odd anomalies, or outbreak patterns, and writes a highly professional medical report. 
3. **The Peer Reviewer (The Critic):** AI is known to sometimes "hallucinate" or make up fake facts. To stop this, the medical report goes to the Critic. The Critic's only job is to rigorously fact-check the Analyst's report. If it passes, it stamps it with **VERDICT: PASS**. If it fails, it sends it back to the Analyst to try again!

### 👔 The Boss (The SequentialAgent)
To make sure these three coordinate perfectly, we didn't write custom heavy software loops. We used Google ADK's native **SequentialAgent**. Think of this as the Office Manager. It takes the user's prompt, gives it to the Engineer, takes the Engineer's output and gives it to the Analyst, and takes the Analyst's output and gives it to the Critic. It handles the entire assembly line effortlessly.

---

## 🚀 What Just Happened in Our Test Run?

We gave the AI team a massive challenge:
> *"There is a file called `messy_patients.csv` filled with horrible errors. Fix it, find a medical trend, and give me a fact-checked report."*

**Here is exactly how the AI team solved it entirely on their own:**
1. **Executing Code:** The Data Engineer woke up, realized it needed to clean a file safely, and **wrote a custom Python program completely out of thin air**. It executed its own code to clean the CSV, creating `clean_patients.csv` without us having to write a single line of logic. 
2. **Analysis:** It handed the summary to the Medical Analyst, who read it and drafted a compelling summary about the hospital's current status.
3. **Quality Assurance:** The Peer Reviewer read the draft, validated that it didn't contain fake data, and printed out `[Peer_Reviewer_Critic]: VERDICT: PASS`. 

You literally sat back and watched three robots do hours of data-science work in about 15 seconds!

---

## ⚡ Behind the Scenes (The Technical Hurdles)
During setup, we hit a few technical roadblocks that we successfully bypassed:
* **The Rate Limit Wall:** Google's free AI endpoints were heavily congested and kept rejecting our API connections (giving us "Resource Exhausted" server errors). 
* **The LiteLLM Pivot:** Instead of upgrading to expensive paid tiers, we hot-wired our pipeline to use **LiteLLM**. This acts as a universal adapter, allowing us to rip out Google's AI models and instantly plug in **Groq's Llama-3.3-70B model**. Groq's servers are incredibly fast and un-congested, allowing our AI team to talk to each other at blistering speeds!
* **The Windows Symlink Patch:** Google ADK had a slight bug on Windows computers where it crashed when trying to create a shortcut to a log file. We went directly into the installed Google source code and hot-patched the vulnerability so our code could run flawlessly without needing special Administrator security clearances.

We are fully configured, resilient, and ready to dominate the Agentathon!

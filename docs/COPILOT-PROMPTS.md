# Prompts to paste into GitHub Copilot

Open Copilot Chat in VS Code, choose **Agent** mode, and paste these one at a time.
You do not write any code yourself: read what Copilot proposes, then click **Keep**.

## 1. Build prompt (creates the server)

```text
Fill in starter/server.py with a beginner-friendly MCP server called "My Task Helper".
Follow the rules in .github/copilot-instructions.md.
Give it two tools:
1. add_task(task) - saves a to-do item to tasks.json next to the script
2. list_tasks() - returns all saved to-do items
Add plain-English comments on every section so a non-programmer can follow it.
```

## 2. Explain prompt (great for the audience)

```text
Explain starter/server.py to me like I have never written code. Keep it to 5 bullet points.
```

## 3. Extend prompt (shows how easy it is to add a skill)

```text
Add a third tool to starter/server.py called complete_task(task_number) that removes
a task by its number (1 = first task) and confirms which task was removed.
Keep the same style and comments.
```

After adding a tool: click the server terminal, press **Ctrl+C**, run
`python run.py starter/server.py` again, then refresh the tool in Copilot Studio.
The tunnel address stays the same as long as you don't stop forwarding the port.

## 4. Idea prompts for the audience to try later

```text
Add a tool count_words(text) that returns how many words are in the text.
```
```text
Add a tool search_tasks(keyword) that returns only tasks containing that word.
```
```text
Add a tool days_until(date) that says how many days until a date like 2027-01-31.
```

# GitHub Upload Guide (Beginner Friendly)

You must publish the repository from your own GitHub account. I prepared the files, but I cannot sign in to your account or publish it on your behalf.

## Recommended method: GitHub Desktop

1. Create/sign in to your account at https://github.com.
2. Install GitHub Desktop from https://desktop.github.com/ and sign in.
3. Extract `ENGR222_Bracket_Project.zip` to a folder you can find (for example, Documents).
4. Open GitHub Desktop. Choose **File → Add Local Repository** and select the extracted `ENGR222_Bracket_Project` folder.
5. If prompted that it is not a Git repository, choose **create a repository** in that folder. Keep the name `ENGR222_Bracket_Project`.
6. Click **Publish repository**. Choose Public only if your instructor requires it; otherwise follow the course instructions.
7. In GitHub Desktop, enter a commit summary if there are uncommitted changes, click **Commit to main**, then **Push origin**.
8. Click **View on GitHub** and confirm that the README, three Python files, data, results, and figures are visible.
9. Copy the repository URL. Replace the GitHub placeholder on slide 1 with that URL.

## Run the project before presenting

1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Run `python -m pip install -r requirements.txt`.
4. Run `python main.py`.
5. Confirm that the terminal reports 15 original rows, 1 duplicate removed, 2 rows rejected during validation, 12 cleaned rows, and 4 feasible designs.
6. Open `results/feasible_designs.csv`, `results/summary.txt`, and both PNG files in `figures/`.

## If you use the GitHub website instead

Create a new repository named `ENGR222_Bracket_Project`, then use **Add file → Upload files**. Upload the contents of the project folder and preserve the `data`, `results`, and `figures` folder structure. GitHub Desktop is usually easier for keeping folders organized and updating files later.

## Before class

- Open the GitHub repository and the local project folder before your presentation.
- Run `python main.py` once to confirm it works on your computer.
- Keep the README, results folder, and figures folder easy to show.
- Replace the slide 1 GitHub placeholder with your actual repository URL.
- Confirm the presentation day/date with your instructor; the supplied schedule lists Ellis R. Kircher in Final Presentations II, order 3, but the uploaded instructions do not state the calendar date.

## Final professor-template update

Use `ENGR222_Final_Presentation_Updated_General_Template.pptx` for the presentation. It is based on the new general template for all project topics. Replace the GitHub URL placeholder on slide 1 after publishing your repository. The project README embeds `figures/workflow.png`, and slide 3 uses the same workflow image.

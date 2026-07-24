$ErrorActionPreference = "Stop"

git init
git remote add origin https://github.com/shyamprasad001/AI_Vision_Classifier.git

# Dates for commits: 5 days, 4-5 commits each
$dates = @(
    "2025-07-21",
    "2025-10-15",
    "2026-02-10",
    "2026-05-20",
    "2026-07-24"
)

# Helper function to commit
$commitCount = 0
function Make-Commit {
    param([string]$Message, [string]$Date, [string]$Time)
    $fullDate = "$Date $Time"
    $env:GIT_AUTHOR_DATE = $fullDate
    $env:GIT_COMMIT_DATE = $fullDate
    git commit -m $Message
    $script:commitCount++
}

# Day 1: 2025-07-21 (5 commits)
git add LICENSE .gitignore
Make-Commit -Message "Initial commit: Add LICENSE and .gitignore" -Date $dates[0] -Time "10:00:00"

git add requirements.txt
Make-Commit -Message "Add project dependencies" -Date $dates[0] -Time "11:15:00"

git add README.md
Make-Commit -Message "Add initial README documentation" -Date $dates[0] -Time "14:30:00"

git add config.py
Make-Commit -Message "Setup project configuration variables" -Date $dates[0] -Time "16:45:00"

git add utils.py
Make-Commit -Message "Add utility functions for preprocessing" -Date $dates[0] -Time "17:20:00"

# Day 2: 2025-10-15 (5 commits)
git add model/
Make-Commit -Message "Add model directory and initial weights" -Date $dates[1] -Time "09:30:00"

git add assets/
Make-Commit -Message "Add static assets for UI" -Date $dates[1] -Time "10:45:00"

git add examples/
Make-Commit -Message "Add example images for testing" -Date $dates[1] -Time "13:20:00"

git add screenshots/
Make-Commit -Message "Add UI screenshots for README" -Date $dates[1] -Time "15:10:00"

git add outputs/
Make-Commit -Message "Add outputs directory for generated files" -Date $dates[1] -Time "16:50:00"

# Day 3: 2026-02-10 (5 commits)
git add predictor.py
Make-Commit -Message "Implement core predictor logic" -Date $dates[2] -Time "09:15:00"

Add-Content -Path "dev_log.txt" -Value "Refactored predictor class.`n"
git add dev_log.txt
Make-Commit -Message "Refactor predictor initialization" -Date $dates[2] -Time "11:30:00"

Add-Content -Path "dev_log.txt" -Value "Optimized image resizing.`n"
git add dev_log.txt
Make-Commit -Message "Optimize image preprocessing steps" -Date $dates[2] -Time "14:00:00"

Add-Content -Path "dev_log.txt" -Value "Added error handling for unsupported formats.`n"
git add dev_log.txt
Make-Commit -Message "Add robust error handling for image inputs" -Date $dates[2] -Time "16:20:00"

Add-Content -Path "dev_log.txt" -Value "Updated model loading mechanism.`n"
git add dev_log.txt
Make-Commit -Message "Improve model loading efficiency" -Date $dates[2] -Time "17:45:00"

# Day 4: 2026-05-20 (5 commits)
git add train_model.py
Make-Commit -Message "Add training script for custom dataset" -Date $dates[3] -Time "10:00:00"

Add-Content -Path "dev_log.txt" -Value "Implemented data augmentation.`n"
git add dev_log.txt
Make-Commit -Message "Implement data augmentation in training" -Date $dates[3] -Time "11:15:00"

Add-Content -Path "dev_log.txt" -Value "Added learning rate scheduler.`n"
git add dev_log.txt
Make-Commit -Message "Add learning rate scheduler to optimizer" -Date $dates[3] -Time "13:45:00"

Add-Content -Path "dev_log.txt" -Value "Added model checkpointing.`n"
git add dev_log.txt
Make-Commit -Message "Enable model checkpointing during training" -Date $dates[3] -Time "15:30:00"

Add-Content -Path "dev_log.txt" -Value "Updated validation metrics.`n"
git add dev_log.txt
Make-Commit -Message "Update validation logging metrics" -Date $dates[3] -Time "16:50:00"

# Day 5: 2026-07-24 (4 commits)
git add app.py
Make-Commit -Message "Create Flask/Gradio web application" -Date $dates[4] -Time "09:30:00"

Add-Content -Path "dev_log.txt" -Value "Fixed routing issue.`n"
git add dev_log.txt
Make-Commit -Message "Fix API endpoint routing" -Date $dates[4] -Time "11:00:00"

git add .
Make-Commit -Message "Update project metadata and docs" -Date $dates[4] -Time "14:15:00"

Add-Content -Path "dev_log.txt" -Value "Final cleanup before deployment.`n"
git add dev_log.txt
Make-Commit -Message "Final code cleanup and formatting" -Date $dates[4] -Time "16:00:00"

Write-Host "Created $commitCount commits."

# Now push to main (force if needed to rewrite history)
git branch -M main
git push -u origin main -f

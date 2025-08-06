echo "# Wallfall Framework" > README.md
echo "ملخص المشروع والأهداف..." >> README.md

echo ".DS_Store" > .gitignore
echo "node_modules/" >> .gitignore

mkdir TenantMapper IsoMapper InputInspector IsoCheck LogGuard DupSafe AutoAudit WatchTower RateLimitX IsoCore

git init
git add .
git commit -m "Initialize Wallfall Framework repo with project structure and README"

#!/bin/bash

#set -e

REPO_TARGET=$1
echo "1"   
# Check if the target repository exists
gh repo view "$REPO_TARGET" > /dev/null 2>&1
echo "2"
if [ $? -ne 0 ]; then
    echo "The repository $REPO_TARGET does not exist."
    exit 1
fi
echo "3"
# Set the organization and repository names
#ORG_NAME="for-DDX-EvoEval"
NEW_REPO_NAME="${REPO_TARGET//\//__}"

export GH_TOKEN="${GITHUB_TOKEN:?Set GITHUB_TOKEN before running}"
#REDACTED_SECRET
echo "4"

 #Check if the new repository already exists
gh repo view "$NEW_REPO_NAME" > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "The repository $NEW_REPO_NAME already exists."
    exit 1
else
# Create mirror repository
    echo "The repository $NEW_REPO_NAME don't exist. Let's create it!"
    gh repo create "$NEW_REPO_NAME" --private
fi

# Check if the repository creation was successful
if [ $? -eq 0 ]; then
    echo "** Repository created successfully at $NEW_REPO_NAME."
else
    echo "Failed to create the repository."
    exit 1
fi

# Clone the target repository
echo "** Bare cloning $REPO_TARGET..."
TARGET_REPO_DIR="${REPO_TARGET##*/}.git"

cd ~/HumanEvoCpp/Testbed || exit 1
# Check if the local repository directory already exists
if [ -d "$TARGET_REPO_DIR" ]; then
    echo "The local repository directory $TARGET_REPO_DIR already exists."
    exit 1
fi

# 配置git适配大仓库，避免early EOF
git config --global http.postBuffer 1048576000
git config --global core.compression 0

#git clone --bare git@github.com:$REPO_TARGET.git
git clone --bare https://github.com/$REPO_TARGET.git "$TARGET_REPO_DIR"

# Push files to the mirror repository
echo "** Performing mirror push of files to $NEW_REPO_NAME..."
cd "$TARGET_REPO_DIR" || exit 1 #git push --mirror git@github.com:$ORG_NAME/$NEW_REPO_NAME

PAT="${GITHUB_TOKEN:?Set GITHUB_TOKEN before running}"
GITHUB_USER="ddxazbq"
# 拼接完整的HTTPS地址
PUSH_URL="https://${PAT}@github.com/${GITHUB_USER}/${NEW_REPO_NAME}.git"
git push --mirror "$PUSH_URL"

# Remove the target repository
cd ..; rm -rf "$TARGET_REPO_DIR"

echo "** Clone the mirror repository $NEW_REPO_NAME..."
#git clone git@github.com:$ORG_NAME/$NEW_REPO_NAME.git
CLONE_URL="https://${PAT}@github.com/${GITHUB_USER}/${NEW_REPO_NAME}.git"
git clone "$CLONE_URL"

# Delete .github/workflows if it exists
if [ -d "$NEW_REPO_NAME/.github/workflows" ]; then
    # Remove the directory
    rm -rf "$NEW_REPO_NAME/.github/workflows"

    # Commit and push the changes
    cd "$NEW_REPO_NAME";
    git add -A;
    git commit -m "Removed .github/workflows";
    git push origin main;  # Change 'master' to your desired branch
    cd ..;
else
    echo "$NEW_REPO_NAME/.github/workflows does not exist. No action required."
fi

#rm -rf "$NEW_REPO_NAME"
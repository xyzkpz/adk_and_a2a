ls
gcloud storage cp -r gs://qwiklabs-gcp-01-aa05325c1479-bucket/* .
export PATH=$PATH:"/home/${USER}/.local/bin"
python3 -m pip install --upgrade google-adk a2a-sdk google-genai
echo "# adk_and_a2a" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M master
git remote add origin https://github.com/xyzkpz/adk_and_a2a.git
git push -u origin master
git status
git add .
git status
git add .
git status
git commit - am "my code"
git commit - am "my-code"
git commit -am "my-code"
git push -u origin master
git remote -v
git status
git add .
git status
git push -u origin master
git commit -m "first commit"
git config --global user.email kkishanppanchal@gmail.com
git config --global user.name xyzkpz
git commit -m "first commit"

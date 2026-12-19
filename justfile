default:
    @just --list

status:
    git status

save msg:
    git status -s
    git add .
    git commit -m "{{msg}}"
    git push

commit msg:
    git add .
    git commit -m "{{msg}}"
    git status -s

push:
    git push

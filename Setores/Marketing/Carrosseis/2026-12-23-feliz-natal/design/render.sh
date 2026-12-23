# post.html -> PNG
cd "$(dirname "$0")/.."; python design/gerar.py
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1350 --virtual-time-budget=4000 --user-data-dir="$TEMP/chrnatal" --screenshot="$(cygpath -w "$PWD/slides/feliz-natal.png")" "file:///$(cygpath -m "$PWD/design/post.html" | sed 's/ /%20/g')"

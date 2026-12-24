# PNG de cada slide no último quadro + prévia lado a lado
cd "$(dirname "$0")/.."; CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
for i in 1 2 3 4 5; do "$CH" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1350 --virtual-time-budget=4000 --user-data-dir="$TEMP/chr$i" --screenshot="$(cygpath -w "$PWD/slides/3-erros-google-maps-0$i.png")" "file:///$(cygpath -m "$PWD/animacao/s0$i.html" | sed 's/ /%20/g')#fim" >/dev/null 2>&1 & done; wait
ffmpeg -y -v error -i slides/3-erros-google-maps-0%d.png -vf "scale=540:-1,tile=3x2:margin=10:padding=10:color=0x999999" -frames:v 1 previa.png

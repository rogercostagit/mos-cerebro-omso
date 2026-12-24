cd "$(dirname "$0")/../animacao"
for i in ${@:-1 2 3 4 5}; do npx -y hyperframes render -c s0$i.html -q delivery -f 30 -o ../slides/3-erros-google-maps-0$i.mp4 2>&1 | tail -2; done

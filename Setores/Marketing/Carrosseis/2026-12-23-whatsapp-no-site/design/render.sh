cd "$(dirname "$0")/../animacao"
for i in ${@:-1 2 3 4 5 6 7}; do npx -y hyperframes render -c s0$i.html -q delivery -f 30 -o ../slides/whatsapp-no-site-0$i.mp4 2>&1 | tail -2; done

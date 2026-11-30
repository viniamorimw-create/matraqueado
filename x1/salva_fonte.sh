# sincroniza o código-fonte com o branch "fonte" do GitHub
set -e
cd /tmp/fonte
rm -rf mq x1 arte bozo && cp -r /home/claude/mq /home/claude/x1 /home/claude/arte ./ && mkdir -p bozo && cp /home/claude/bozo/*.html bozo/ && rm -f bozo/Matraqueado.html
find . -name __pycache__ -prune -exec rm -rf {} +
cp mq/README.md README.md
printf '\n## Histórico\nAs pastas `x1/`, `bozo/` e `arte/` guardam a cadeia antiga de remendos e as artes originais. O jogo hoje é montado só por `mq/`.\n' >> README.md
git add -A
git diff --cached --quiet || git -c user.name="Vinicius" -c user.email="viniamorimw@users.noreply.github.com" commit -qm "${1:-Atualiza código-fonte}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01En7euswnHof5YaDCcf2hee"
git push -q origin fonte

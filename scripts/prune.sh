#!/usr/bin/env bash
# 列出（預設不執行）可清理的 fork。
#
#   ./scripts/prune.sh            只印出指令，讓你自己檢查
#   ./scripts/prune.sh --run      真的執行（需要 delete_repo 權限）
#   ./scripts/prune.sh --run --only 釋放   只刪「釋放」那一批
#
# 建議先跑一次  gh auth refresh -s delete_repo  取得刪除權限。

set -euo pipefail
cd "$(dirname "$0")/.."

RUN=0
ONLY="釋放 可轉星"
args=("$@")
for ((i = 0; i < ${#args[@]}; i++)); do
  case "${args[$i]}" in
    --run) RUN=1 ;;
    --only) ONLY="${args[$((i + 1))]}" ;;
  esac
done

for action in $ONLY; do
  echo "## $action"
  python3 - "$action" <<'PY' | while read -r repo; do
import json, sys
want = sys.argv[1]
data = json.load(open("data/forks.json"))
for f in data["forks"]:
    if f["action"] == want:
        print(f["repo"])
PY
    if [ "$RUN" -eq 1 ]; then
      echo "  刪除 jokersosmart/$repo"
      gh repo delete "jokersosmart/$repo" --yes
    else
      echo "  gh repo delete jokersosmart/$repo --yes"
    fi
  done
done

[ "$RUN" -eq 0 ] && echo -e "\n以上只是預演。確認無誤後加上 --run 執行；刪掉的 fork 在索引裡仍留有記錄。"
exit 0

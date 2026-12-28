#!/usr/bin/env bash
# Everything4Math installer — install full Antigravity plugins or standalone skills
# across Antigravity, workspace .agents/, Claude Code, Codex, or a custom directory.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  cat <<'EOF'
Usage: ./install.sh [OPTIONS]

Actions:
  --list                     List all available plugins and skills in Everything4Math
  --plugin <name>            Install a full Antigravity plugin (e.g., comp-math-writing)
  --skill <name>             Install a single skill (standalone or from inside a plugin,
                             e.g., nsfc-math-proposal, sinum-referee, math-comp-referee)
  --all-plugins              Install all plugins under plugins/

Options:
  --target <preset|path>     Destination for --skill (default: antigravity)
                             Presets:
                               antigravity -> ~/.gemini/config/skills
                               workspace   -> ./.agents/skills
                               claude      -> ~/.claude/skills
                               codex       -> ~/.codex/skills
                             Or pass any custom directory path.
  --plugin-dir <path>        Destination for --plugin (default: ~/.gemini/config/plugins)
  --link                     Create symlinks instead of copying (ideal for repo contributors)
  --force                    Overwrite existing destination directory or symlink
  -h, --help                 Show this help message

Examples:
  ./install.sh --list
  ./install.sh --plugin comp-math-writing              # Copy full plugin for Antigravity
  ./install.sh --plugin comp-math-writing --link       # Symlink (dev mode, live reload)
  ./install.sh --skill sinum-referee --target claude   # Install single skill for Claude Code
  ./install.sh --skill nsfc-math-proposal --target workspace
EOF
}

list_items() {
  echo "Plugins (plugins/):"
  for d in "$REPO_ROOT"/plugins/*/; do
    [ -d "$d" ] || continue
    echo "  - $(basename "$d")"
  done
  echo ""
  echo "Standalone Skills (skills/):"
  for d in "$REPO_ROOT"/skills/*/; do
    [ -d "$d" ] || continue
    echo "  - $(basename "$d")"
  done
  echo ""
  echo "Plugin-Bundled Skills (installable individually via --skill):"
  for p in "$REPO_ROOT"/plugins/*/; do
    [ -d "${p}skills" ] || continue
    pname="$(basename "$p")"
    for s in "${p}"skills/*/; do
      [ -d "$s" ] || continue
      echo "  - $(basename "$s")  (from plugin: $pname)"
    done
  done
}

resolve_skill_src() {
  local name="$1"
  if [ -d "$REPO_ROOT/skills/$name" ]; then
    echo "$REPO_ROOT/skills/$name"
    return 0
  fi
  for p in "$REPO_ROOT"/plugins/*/; do
    if [ -d "${p}skills/$name" ]; then
      echo "${p}skills/$name"
      return 0
    fi
  done
  return 1
}

resolve_skill_dest_root() {
  local target="$1"
  case "$target" in
    antigravity) echo "$HOME/.gemini/config/skills" ;;
    workspace)   echo "$(pwd)/.agents/skills" ;;
    claude)      echo "$HOME/.claude/skills" ;;
    codex)       echo "$HOME/.codex/skills" ;;
    *)           echo "$target" ;;
  esac
}

install_dir() {
  local src="$1"
  local dst="$2"
  local mode="$3"
  local force="$4"

  mkdir -p "$(dirname "$dst")"
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    if [ "$force" != "1" ]; then
      echo "[error] Destination already exists: $dst (re-run with --force to replace)" >&2
      exit 1
    fi
    rm -rf "$dst"
  fi

  if [ "$mode" = "link" ]; then
    ln -s "$src" "$dst"
    echo "[LINKED] $dst -> $src"
  else
    cp -R "$src" "$dst"
    find "$dst" -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    echo "[COPIED] $src -> $dst"
  fi
}

ACTION=""
ITEM_NAME=""
TARGET="antigravity"
PLUGIN_DIR="$HOME/.gemini/config/plugins"
MODE="copy"
FORCE="0"

while [ $# -gt 0 ]; do
  case "$1" in
    --list)
      list_items
      exit 0
      ;;
    --plugin)
      ACTION="plugin"
      ITEM_NAME="${2:?--plugin requires a name}"
      shift 2
      ;;
    --all-plugins)
      ACTION="all-plugins"
      shift
      ;;
    --skill)
      ACTION="skill"
      ITEM_NAME="${2:?--skill requires a name}"
      shift 2
      ;;
    --target)
      TARGET="${2:?--target requires a value}"
      shift 2
      ;;
    --plugin-dir)
      PLUGIN_DIR="${2:?--plugin-dir requires a path}"
      shift 2
      ;;
    --link)
      MODE="link"
      shift
      ;;
    --force)
      FORCE="1"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "[error] Unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [ -z "$ACTION" ]; then
  usage
  exit 1
fi

case "$ACTION" in
  plugin)
    SRC="$REPO_ROOT/plugins/$ITEM_NAME"
    if [ ! -d "$SRC" ]; then
      echo "[error] Plugin not found: $ITEM_NAME" >&2
      exit 1
    fi
    install_dir "$SRC" "$PLUGIN_DIR/$ITEM_NAME" "$MODE" "$FORCE"
    ;;
  all-plugins)
    for d in "$REPO_ROOT"/plugins/*/; do
      [ -d "$d" ] || continue
      pname="$(basename "$d")"
      install_dir "${d%/}" "$PLUGIN_DIR/$pname" "$MODE" "$FORCE"
    done
    ;;
  skill)
    if ! SRC="$(resolve_skill_src "$ITEM_NAME")"; then
      echo "[error] Skill not found: $ITEM_NAME (run ./install.sh --list)" >&2
      exit 1
    fi
    DEST_ROOT="$(resolve_skill_dest_root "$TARGET")"
    install_dir "$SRC" "$DEST_ROOT/$ITEM_NAME" "$MODE" "$FORCE"
    ;;
esac

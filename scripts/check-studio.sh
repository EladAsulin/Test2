#!/bin/bash
# Checks what the Mac Studio needs for the orchestration pipeline
# (Claude Code + Codex workers + Blender + DaVinci Resolve). Read-only: installs nothing.

ok()   { printf "  [OK]   %s\n" "$1"; }
miss() { printf "  [MISS] %s  ->  %s\n" "$1" "$2"; }

echo "== Base tools =="
command -v brew   >/dev/null && ok "Homebrew"          || miss "Homebrew" "https://brew.sh"
command -v git    >/dev/null && ok "git"               || miss "git" "xcode-select --install"
command -v node   >/dev/null && ok "Node $(node -v)"   || miss "Node.js" "brew install node"
command -v python3 >/dev/null && ok "Python $(python3 -V 2>&1 | cut -d' ' -f2)" || miss "Python 3" "brew install python"
command -v ffmpeg >/dev/null && ok "ffmpeg"            || miss "ffmpeg" "brew install ffmpeg"
command -v gh     >/dev/null && ok "GitHub CLI"        || miss "GitHub CLI" "brew install gh && gh auth login"

echo "== Agents =="
command -v claude >/dev/null && ok "Claude Code $(claude --version 2>/dev/null)" || miss "Claude Code" "npm i -g @anthropic-ai/claude-code"
if command -v codex >/dev/null; then
  ok "Codex CLI $(codex --version 2>/dev/null)"
  codex login status >/dev/null 2>&1 && ok "Codex signed in" || miss "Codex sign-in" "codex login  (ChatGPT Plus/Pro)"
else
  miss "Codex CLI" "npm i -g @openai/codex && codex login"
fi

echo "== Blender =="
BL=/Applications/Blender.app/Contents/MacOS/Blender
if [ -x "$BL" ]; then
  ok "$("$BL" -b --version 2>/dev/null | head -1)"
else
  miss "Blender" "brew install --cask blender"
fi

echo "== DaVinci Resolve =="
RAPP=$(ls -d "/Applications/DaVinci Resolve"/DaVinci\ Resolve*.app 2>/dev/null | head -1)
[ -n "$RAPP" ] && ok "Resolve app: $(basename "$RAPP")" || miss "DaVinci Resolve Studio" "install from Blackmagic"
RAPI="/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting"
if [ -d "$RAPI" ]; then
  ok "Resolve scripting API folder"
  export RESOLVE_SCRIPT_API="$RAPI"
  export RESOLVE_SCRIPT_LIB="/Applications/DaVinci Resolve/DaVinci Resolve.app/Contents/Libraries/Fusion/fusionscript.so"
  export PYTHONPATH="$PYTHONPATH:$RAPI/Modules/"
  if pgrep -xq "Resolve"; then
    python3 -c "import DaVinciResolveScript as d; r=d.scriptapp('Resolve'); print('ok' if r else '')" 2>/dev/null | grep -q ok \
      && ok "Resolve answers scripts" \
      || miss "Resolve scripting" "Resolve > Preferences > System > General > External scripting using: Local"
  else
    miss "Resolve not running" "open Resolve, then run this again"
  fi
else
  miss "Resolve scripting API" "comes with Resolve Studio"
fi

echo "== Disk =="
df -h ~ | tail -1 | awk '{print "  Free on home volume: " $4}'

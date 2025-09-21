export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-8uxHU9gky4C3WUtuTfCWkz"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
source /home/ubuntu/.user_env && cd /home/ubuntu && manus-create-react-app frontend
source /home/ubuntu/.user_env && cd /home/ubuntu && cd frontend && npx shadcn@latest add toast scroll-area select dialog
source /home/ubuntu/.user_env && cd /home/ubuntu/frontend && npx shadcn@latest add toaster
source /home/ubuntu/.user_env && cd /home/ubuntu/frontend && ls -la src/components/ui/
source /home/ubuntu/.user_env && cd /home/ubuntu/frontend && pnpm add @radix-ui/react-toast class-variance-authority
source /home/ubuntu/.user_env && cd /home/ubuntu/frontend && pnpm add axios
source /home/ubuntu/.user_env && cd /home/ubuntu && find . -type f -name "*.py" -o -name "*.jsx" -o -name "*.js" -o -name "*.json" -o -name "*.yml" -o -name "*.md" -o -name "*.txt" -o -name "*.conf" -o -name "Dockerfile" -o -name "Makefile" | grep -v node_modules | grep -v __pycache__ | sort
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
source /home/ubuntu/.user_env && cd /home/ubuntu && tree -I 'node_modules|__pycache__|.cache|.git' -a
export TERM=xterm-256color
export OPENAI_API_KEY="sk-8uxHU9gky4C3WUtuTfCWkz"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
source /home/ubuntu/.user_env && cd /home/ubuntu && zip -r ai-campus-admin-agent.zip . -x "./.cache/*" -x "./.browser_data_dir/*" -x "./.config/*" -x "./.npm/*" -x "./.nvm/*" -x "./.pki/*" -x "./.secrets/*" -x "./.vscode/*" -x "./.logs/*" -x "./upload/*" -x "./screenshots/*" -x "./frontend/node_modules/*"

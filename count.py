"""Count commits signed by AI tools.

Usage: python3 count.py history.log [more.log ...]

Make a history file inside a clone:

  git log --no-merges --since=2025-01-01 --format='%x1e%H%x1f%aN%x1f%aE%x1f%cN%x1f%cs%x1f%as%x1f%B' > history.log

To save time, clone only the commits, without files:

  git clone --bare --single-branch --filter=tree:0 --shallow-since=2024-12-01 https://github.com/OWNER/REPO
"""
import re
import sys
from collections import defaultdict

BOT=re.compile(r'\[bot\]|^angular robot$|(^|[ -])bot$|^dependabot|^renovate|^github.actions|^babel bot|^storybook.?bot|^remix run bot|^expo bot|^expo-bot$|^styleci|^react native bot|^eslint bot|^eslintbot|^sveltebot|^react-native-bot|^latest.changes|^pytestbot|^webpack-bot|^docker-?bot|^gitlocalize|^weblate|^hosted weblate|^k8s-ci|^transifex|^web infra bot|^autofix',re.I)
AI=r'claude|anthropic|copilot|cursor|codex|openai|chatgpt|gpt-?\d|gemini|devin\b|aider|\bamp\b|opencode|windsurf|jules|kiro|droid|junie|\bllm\b|\bai\b|grok|qwen|deepseek|warp|cline|roo code|kilo|goose|mythos|agent'
def tool(s):
    s=s.lower()
    for k,r in (('Claude','claude|anthropic|mythos'),('Cursor','cursor'),('Copilot','copilot'),('Codex or GPT','codex|openai|gpt'),('Gemini','gemini|jules'),('Devin','devin'),('Amp',r'\bamp\b|ampcode'),('OpenCode','opencode'),('Aider','aider'),('Obvious',r'^obvious|obvious\.ai')):
        if re.search(r,s): return k
    return 'Other or unnamed'
MAIL=re.compile(r'noreply@anthropic\.com|claude@anthropic\.com|ai@anthropic\.com|\+claude@users|\+claude\[bot\]|cursoragent@cursor\.com|ai@cursor\.sh|\+cursor\[bot\]|198982749\+copilot|223556219\+copilot|copilot@github\.com|noreply@openai\.com|codex@openai\.com|chatgpt-codex|\+gemini-cli|gemini-cli@|jules\[bot\]|google-labs-jules|devin-ai-integration|devin@cognition|noreply@opencode\.ai|amp@ampcode\.com|aider@aider|noreply@aider|windsurf|factory-droid|kiro(-agent|-noreply)?@(aws\.)?amazon|junie|pullfrog\[bot\]|openhands@|all-hands\.dev|noreply@warp\.dev|noreply@continue\.dev|roomote|claude-code-action|openai-codex|amazon-q-developer\[bot\]|copilot-swe-agent|167198135\+copilot|obvious@obvious\.ai|agent@perfloop\.ai',re.I)
NAME=re.compile(r'^(claude(\b.*)?|cursor( agent)?|copilot|github copilot|codex(\b.*)?|openai codex|chatgpt.*|gemini( cli.*)?|devin ai.*|aider.*|amp|opencode|windsurf|gpt-.*)$',re.I)
REVIEW=re.compile(r'175728472\+copilot|gemini-code-assist|coderabbit|greptile|cubic-dev|sourcery-ai|ellipsis|qodo|graphite-app',re.I)
def sig(p):
    an,ae,body=p[1],p[2],p[6]
    if MAIL.search(ae) or MAIL.search(an) or an.lower().endswith('(aider)'): return tool(an+ae),'author'
    out=None
    for l in body.split('\n'):
        l=l.strip()
        m=re.match(r'co-?authored-by:\s*(.*?)\s*(?:<([^>]*)>?)?\s*$',l,re.I)
        if m:
            nm,em=m.group(1),m.group(2) or ''
            if REVIEW.search(em) or REVIEW.search(nm): continue
            if MAIL.search(em) or (NAME.match(nm) and not re.search(r'@(gmail|outlook|hotmail|icloud)',em)): return tool(nm+em),l
            continue
        m=re.match(r'(assisted[- ]by|ai-used-for|ai-assisted(?:-by)?|ai-assistant|generated-by|co-developed-by|co-written-by|written-by|ai-agent|ai-model|ai-tool|ai-generated(?:-by)?|ai-disclosure)\s*(?::|(?<=assisted by)\s)\s*(.*)$',l,re.I)
        if m:
            v=m.group(2)
            if re.match(r'(no|none|n/a|false)\b',v,re.I): continue
            if m.group(1).lower().startswith('ai-') or re.search(AI,v,re.I): return tool(v),l
            continue
        if re.match(r'claude-session:\s*http',l,re.I): return 'Claude',l
        if re.match(r'agent-logs-url:\s*http',l,re.I): return 'Copilot',l
        if re.match(r'(🤖\s*)?generated (with|by|using)\s.*('+AI+')',l,re.I): return tool(l),l
    return None


def count(path):
    months = defaultdict(lambda: [0, 0])
    text = open(path, encoding='utf8', errors='replace', newline='\n').read()
    for record in text.split('\x1e')[1:]:
        p = record.split('\x1f')
        if len(p) < 7:
            continue
        found = sig(p)
        if found is None and (BOT.search(p[1]) or '[bot]@' in p[2]):
            continue
        months[p[4][:7]][0] += 1
        months[p[4][:7]][1] += bool(found)
    return months


for path in sys.argv[1:]:
    print(path)
    for month, (n, signed) in sorted(count(path).items()):
        print(f'{month}  {signed:5} of {n:5}  {100 * signed / n:5.1f}%')

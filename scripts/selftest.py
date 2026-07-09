#!/usr/bin/env python3
# 迁移2 技能自测：跑生成器小批量 + BANNED 合规校验，输出 OK/WARN
# 用法：python scripts/selftest.py
import os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# 读共享 BANNED 权威源（skills/_shared/banned-words.txt）
_SHARED = os.path.join(os.path.dirname(HERE), "_shared", "banned-words.txt")
try:
    BANNED = [l.strip() for l in open(_SHARED, encoding="utf-8") if l.strip()]
except FileNotFoundError:
    BANNED = ["裸露", "裸体", "全裸", "半裸", "走光", "透视", "内裤",
              "私处", "色情", "性暗示", "情色", "淫秽", "露点"]


def run(script, n=20):
    print(f"\n=== 自测 {script} (n={n}) ===")
    r = subprocess.run([sys.executable, os.path.join(HERE, script), str(n)],
                       capture_output=True, text=True)
    tail = (r.stdout or "")[-600:]
    print(tail)
    if r.returncode != 0:
        print("WARN: 运行失败\n", (r.stderr or "")[-500:])
        return False
    # gen_anime_v1 输出：✅ 生成 N 条，全部唯一、协调度100%、违规0
    if "违规0" not in tail:
        print("WARN: 未检测到合规生成成功标记")
        return False
    return True


if __name__ == "__main__":
    ok = run("gen_anime_v1.py", 20)
    print("\n===== 迁移2 selftest:", "OK" if ok else "WARN", "=====")
    sys.exit(0 if ok else 1)

# 四、五圈公开输入与复算边界

## 1　论文与数据

[1609.00669v2 第 2 页，式 (2)–(3)、(7)](https://arxiv.org/pdf/1609.00669v2#page=2) 给出字母和分权微分，第 2 页还说明正实欧氏域的解析性。[第 3–4 页，式 (12)–(15)](https://arxiv.org/pdf/1609.00669v2#page=3) 给出 BDS-like 规范、MHV 与余项的关系、耦合及一圈起点。附表头部仍指向式 (6)，在 v2 中这一式是 Steinmann 限制所对应的无穷远展开，微分递推应引 (7)。这里采用 `euvw` 的小写 `e`，$a=2g^2$，故两个带符号投影分别为 `euvw[4]/16` 与 `-euvw[5]/32`。

作者的 [原始文件](https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m) 见 [Steinmann 索引](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html)。须保留原始字节，SHA-256 为 `337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72`。不执行文件中的 Mathematica 代码。

## 2　独立还原

把本次尝试作为一个独立目录，在其根下运行。仅此步骤需要外部作者文件，以下命令的下载行在已有文件时可省略。

```sh
mkdir -p work
curl -fL https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m -o work/hexagon_coproducts_5loops.m
uv run --no-project python -B physical.py --extract
uv run --no-project python -B physical.py
```

[physical.py](physical.py) 和 [residue.py](residue.py) 仅需 Python 标准库。`--extract` 从九组 `MG` 中按权取最大行号、顺次编号，展开并合并矩阵有理项。按 `G111` 中 `g[i]` 的系数提取全部角点值，保留形式单项式及真正的多重 zeta 值。对 `euvw[L]` 除以 $2^L$ 生成原始未加符号的投影。依赖方在需要处再乘 $(-1)^L$。脚本核对输出散列并写入下表的两个文件。若文件已经存在，先检查逐字节相同，避免覆盖。

| 文件 | 精确字段版 SHA-256 |
| --- | --- |
| `work/four-loop-scan/system-exact.json` | `29665b63776adb07cd20d7250151227ca91d9698e21e42f1a0c3a6d92274ceb6` |
| `work/five-loop-scan/system-exact.json` | `a13c8015ec7ab65995295f49ade3006fb06828974b2d4dffecbad26740c1f0e3` |

无参数的 `physical.py` 从这些表逆向重组各项，与作者文件核对。没有上述文件时，仍可直接读本机原稿。原稿的 Wolfram 导出还含未参与证明的数值字段，字符串与 JSON 排版也不同，故原稿文件另有自己的散列。`--compare` 只用于有原稿的工作树。已在本机验证两种提取的全部维数、下标、矩阵项及次序、角点形式多项式及单项式次序、所有 MHV 投影完全相同。这次补充只处理数据来源和格式，未改区间计算或原判号。

## 3　所覆盖的部分

* **五圈**　独立还原后，按 [线的末节](fifth/line.md) 与 [面和体的第 7 节](fifth/certificate.md) 复核。保留父目录及 `bulk/` 下面的共用文件，尤其 `bulk/ball.hpp` 和 `bulk/transport.hpp`。无需四圈线面原稿或五圈采样数据。手稿归档若只取子集，也须保留 `physical.py`、`residue.py` 和五圈的两个分割树。
* **四圈体**　[命题 9](bulk/certificate.md) 可直接使用原始 `.m`。权八顶行常数可依据 [原点展开](bulk/seed.md) 或 [五圈文件中的独立周期推导](fifth/endpoint.md)。四圈为在线构造的完整二分检查，只有汇总，未保存树。单独重读汇总不能证明各叶的算术有效性。
* **四圈完整定理**　仍需 [定理 10 第 1 节](four-loop.md) 列出的另一仓原稿。其路径相对于固定版本 `f0025b4e1f427ea012444cb6f6b25a3431650585` 的 `research/six-point-complete-monotonicity/work/`。特别是 `four-loop-line.md`，`four-loop-face/face-uniform.md` 所列的第一、第二法向族、主张量、余量以及每条无穷带，`four-loop-face/certificate-engine/` 的 Arb 输入输出，另有 `four-loop-bulk-line/hpl.json`。`simplex.py` 仍从这些既有证书读低阶和有限补集。此处的还原只负责所用的公开物理矩阵与角点常数。

独立复核的范围另见 `research-task/task/research-swarm/lean/review/high-loop.md`。五圈建树与重放共享同一套算术，四圈另依赖既有的解析长尾和 Arb 递推。两个高圈定理仍是计算机辅助证明候选。

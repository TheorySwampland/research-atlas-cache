# Atlas #92 · 三点 Ward 恒等式与诱导模下降

* 目标　对[原题](../../problem.md)每个单 ADE 相互作用 $(2,0)$ SCFT，在保留后裔、除去物理零态的真空局域算符 $Q_{\rm hol}$ 上同调上，给出指定残余作用的光滑正则 $E(3|6)$ 延拓。
* 路线　一次球面积分只取三点矩阵元，用常数奇元与一次奇元的混合 Ward 关系检验诱导模的关系核，再把例外作用下降至物理商模。
* 状态　**atlas-92 · 正向纸面证明完成，建议按题设通常的幺正局域 SCFT 框架登记为 Proof。** 2026-12-11 洛杉矶晚启动，UTC 为 12 日。先前登记与稿件只读。未作 Lean 形式化、Comparator 验收或外部发表。
* 一句话结论　[主证明](proof.md)对全部单 ADE 在同一个物理代数直和上给出保宇称、湮灭真空、逐向量 Taylor 光滑且限制为原残余作用的表示，无须四点缝合、能层有限重数或中心局域态稠密。

## 判定范围

题设给定实际的局域超共形理论。证明使用正能量、物理紧致群、径向伴随、原超共形荷在物理局域态域上的分离点三点 Ward 作用，以及总 $R$ 流的一次普通通量归一化。这些是原有局域幺正 SCFT 的结构。[平移补证](translation.md)还可将最后一项换成应力张量实施平移的 Ward 恒等式。未另作 ADE 动力学、谱重数、特殊算符生成性或例外流存在性假设。若删去“局域 SCFT”只给一份抽象残余表示，则缺少得到三点 Ward 配对的输入。

构造只证明存在性。跨不同最低次数分量的所有应力多重态矩阵元未必由所得表示实现。未构造完整量子流、因子化代数作用、穿孔模或普通 OPE 的额外相容性。没有把 #91、自由理论或猜想性全息空间当作原题。

## 证明入口

1. [主证明第 1–2 节](proof.md)给生成性和配对判据。对每个 $d$ 令 $F_d=M_d\cap\ker\mathfrak s_{>0}$，$L(d)=U(\mathfrak s_{<0})F_d$。这些子模的代数直和就是物理空间。只对单个循环模的有限维次数片作正交分解。
2. 对残余模满射 $\pi:\operatorname{Ind}_{E_{\ge0,{\rm pol}}}^{E_{\rm pol}} F_d\to L(d)$，取同一块上位移 $-1/2$ 的奇配对 $\beta_y$。若 $q$ 为常奇元、$y$ 为一次奇元，关键的两个等式是

    $$
    \begin{aligned}
    \beta_y(q^\dagger l,b)+\beta_y(l,qb)&=\langle l,\rho(\{q,y\})b\rangle,\\
    \langle l,\pi(ym)\rangle&=\beta_y(l,\pi(m)).
    \end{aligned}
    $$

    第一式由原理论给出。第二式从顶层两边为零开始，按 $q$ 字长归纳。取 $m\in\ker\pi$ 和 $l=\pi(ym)$，得到 $\pi(ym)=0$。这检验了所有关系，不要求把三点泛函先实现为可复合算符。$\mathfrak s$ 与全部一次奇元生成 $E_{\rm pol}$，故整个作用下降。
3. 第 3–6 节核算物理荷、总流及混合括号。式 (8a)–(8c) 先在完整局域态域上投影总流，保持其通量。正性和二次 Casimir 将底层唯一筛为能量四的 $\mathbf{14}$ 标量。两次下降给出半通量与梯度之和，恰好补为完整荷。只用一次测试函数及常数，通过特殊超荷认出反对称部分，继而得到全部混合括号。
4. 第 7 节按 Euler 权有限求和。检查双输入括号时截到 $d+1$，单个向量的 Taylor 阈值可取 $\lfloor d_{\max}\rfloor+2$。真空湮灭与保宇称在同一构造内成立。

## 缝合与原稿

* [分次缝合复核](sewing.md)单独处理 `cc9f507` 的双球面论证。以标准物理反射配对、分离四点函数及有限范数能量本征态的局域识别为输入，式 (S2)–(S4) 给强极限，式 (S5)–(S6) 使含奇旁观态的**完整积分**在同一调和态完备化内配对。不能由反射正性单独推出每个未积分两插入态都可按中心态展开。主证明不依赖这个加强。
* [版本、查重与复用记录](source.md)列出 Atlas `a722fedb` 及题面 blob、同址改稿、勘误、OpenAI、Anthropic、Google DeepMind、Hexagon、Palomar 与其他作者。核对范围内未见解决同一命题的外部结果。
* [旧单元 ba5abea](https://github.com/TheorySwampland/sixd-chiral-algebra/tree/ba5abeafa97e73d44df94899c013d0d6796f4dd6/research/sixd-exceptional-cohomology-symmetry) 提供共用负部、PBW 诱导和形式截断。[审阅稿 cc9f507](https://github.com/TheorySwampland/sixd-chiral-algebra/tree/cc9f50773060efcb7ea2f7845cab4495b26e9ac3/sidecar/regular-exceptional-symmetry) 提供一次下降、总流补全和混合括号计算。本端将二者接在三点配对层次，另行证明分块、关系核稳定和物理输入的缩减。未将原稿的自由到相互作用比较用作已证结论。

## 验证与接续

* 有限代数复算命令为 `uv run --no-project python -B check.py`。以自然表示的半超迹定标，二次 Casimir 在全部 70 个伴随基元上为四，普通共形 Casimir 在 10 个 $R$ 生成元上为零。对 $0\le h\le6$ 的 792 组候选紧致最高权作精确检查，唯一相符者为 $h=4$ 标量 $\mathbf{14}$。由三点约束另建 360 行有理线性系统，秩 108，全部 108 个混合括号与 (1) 相同。[程序](check.py)仅核有限代数，物理 Ward 作用、无限维下降和缝合使用纸面论证。
* 最初入口 `243d925c`，初版三点证明 `b24b0b93`。Lacia 主端与只读独立子审阅分别得到同一核归纳。协调侧的两份独立复核记录见 `research-task/task/research-swarm/lean/review/exceptional-update.md` 与 `exceptional-descent.md`，范围为初稿。其后增加 Casimir 选择、平移补证和缝合分析，另作只读反向审阅。已补明抽象逆向所需的宇称正交、PBW 形式中的 $u\in U(\mathfrak n)$ 和权格依据。补充文件已随本端提交。
* 核定原题只需阅读 [proof.md](proof.md)。若要进一步缩小原有局域通量的输入，可一并阅读 [translation.md](translation.md)。无需把积分后缝合结论提升为未经积分的完整 OPE 完备性。

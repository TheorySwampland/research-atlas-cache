# 距所选站一个壳宽的第二次访问

沿用[选点报告](stopped-weight.md)。下文 $g(s,t)=G_\Lambda(s,t)$ 始终取原自由盒。写 $H_S=\{N_S>0\}$，$S$ 是外壳内要读的站集。先取一个固定内站 $u$，最后再付实际选中 $u$ 的费用。

## 带着原远端读下一站

以 $P_a$ 表示两组分别为 $(ay_i,\varnothing)$、从 $a$ 读根的独立增广电流律，故 $P=P_0$。在 $Q_u$ 中每组为 $(0u,uy_i)$。固定另一组的根，将它与 $S$ 的交当作确定靶。去掉本组的向内磁腿 $u0$、以真空代之，只会降低从 $u$ 命中该靶的概率。先对第一组做，再固定已经替换的第一组对第二组做。由此得到

$$
 P(H_S\mid u\in T)=Q_u(H_S)\ \ge\ P_u(H_S).
                                                                    \tag{5}
$$

这里的比较律仍有两枚原远端 $x,z$。这个不等式在固定 $u$ 的换源和上使用；给定首中点 $U=u$ 时，左边的权还要乘 (3) 的逆重数。对确定单站 $w$ 使用同一比较，可逐项下盖 $E_{Q_u}N_S$。所用确定靶比较及固定站换源见 [Aizenman–Duminil-Copin，附录 A.2 的 (A.10)–(A.18)](https://arxiv.org/html/1912.07973v4#A1.SS2)。

对 $a=0$ 或 $a=u$，设 $f(v)=g(a,v)$，$b_i(v)=g(v,y_i)/g(a,y_i)$，$\lambda_i(a,S)=\min_{v\in S} b_i(v)$，$D(S)=\max_{v\in S}\sum_{w\in S}g(v,w)^2$。取 $S$ 非空，定义

$$
 k(a,S)=\frac{\lambda_1(a,S)\lambda_2(a,S)}{4D(S)}
                 \sum_{v\in S}g(a,v)^2 .
$$

有下列有限盒不等式，对确定的非负内站权 $a_u$ 也成立（$a_u$ 与根 $a$ 是不同的量）。令 $Z_A=\sum_{u\in A}a_u\mathbf1_{\{u\in T\}}$。则

$$
\begin{aligned}
 P_a(H_S)&\ge k(a,S),\\
 \frac{E_P[Z_A\mathbf1_{H_S}]}{E_P Z_A}
    &\ge \frac{\sum_{u\in A}a_u p(u) k(u,S)}
                 {\sum_{u\in A}a_u p(u)},\\
 P(H_A\cap H_S)&\ge
       \frac{\big(\sum_{u\in A}a_u p(u) k(u,S)\big)^2}{E_P Z_A^2}.
                                                                    \tag{6}
\end{aligned}
$$

中式按内壳实际访站的磁权计，末式按原构形计一次。后两式由 (5) 与 Cauchy–Schwarz 得到，分母取正。第一式的二矩计算可以同时看见重复访问。令 $Y=\sum_{v\in S}\mathbf1_{\{v\in T\}}/[b_1(v)b_2(v)]$，此段的 $T$ 从 $a$ 读。一次访问给 $E_aY=\sum_{v\in S}f(v)^2$。对一组的 $v,w$ 两访，条件于到 $v$ 再留 $vy_i$ 腿，得下界 $f(v)g(v,w)b_i(w)$。两访链上界为此项加上交换 $v,w$ 的一项。因此

$$
\begin{aligned}
 \sum_{v\in S}\frac{f(v)^2}{b_1(v)b_2(v)}
                         \sum_{w\in S}g(v,w)^2
 &\le E_aY^2\\
 &\le \sum_{v,w\in S}g(v,w)^2
    \prod_{i=1}^2\left(\frac{f(v)}{b_i(v)}+\frac{f(w)}{b_i(w)}\right)\\
 &\le \frac{4D(S)}{\lambda_1(a,S)\lambda_2(a,S)}
                       \sum_{v\in S}f(v)^2 .                       \tag{7}
\end{aligned}
$$

左端在两组取同一访问次序，右端保留四种次序。包括 $v=w$。用 $(E_aY)^2/E_aY^2$ 即得 (6)。特别地，同壳两个读点之间的两条中间腿已经在真实二矩的**下界**里形成 $g(v,w)^2$。若 $S$ 有厚度 $\asymp R$，可在其中央取一小盒，再对距 $v$ 至多 $cR$ 的 $w$ 求和。域内两点若与无限体积可比，这笔费用至少是 $B_{cR}$ 的常数倍。这里 $B_s=\sum_{\|h\|_\infty\le s}G(h)^2$，$G$ 是无限体积自由二点。具体选点的余图仍由 (2) 给出。

## 每份原样本只取一个内站

取 $R\ge4$，在外壳内固定 $V=3Re_1+Q_{\lfloor R/4\rfloor}$。$V$ 距整个内壳至少 $3R/4$。以下量级结论有可在同一有限盒核实的假设。存在 $h>0$，使 $g(0,v)\asymp h$ 于 $v\in A\cup V$，$g(u,w)\asymp h$ 于 $u\in A,w\in V$，且两枚原远端各有 $g(v,y_i)/g(0,y_i)\asymp1$ 于 $v\in A\cup V$。比较常数固定。记 $m=R^3 h^2$，$b=D(A\cup V)$。由两窗间的下盖有 $m\le Cb$。此处 $m$ 是一壳的共同访问期望尺度。

用 (5)–(7) 已有 $E_P[N_A\mathbf1_{H_V}]/E_PN_A\ge c m/b$。要把磁权退回一份原样本一次，并要求外壳有至少 $c m$ 个共同站，可进一步得到

$$
 P(U=u,\ N_V\ge c m)\ \ge\ c'\,p(u)\frac{m}{b^2},
 \qquad
 P(H_A,\ N_V\ge c m)\ \ge\ c''\left(\frac{m}{b}\right)^2 .        \tag{8}
$$

这里 $U$ 在全部实际内壳共同站中均匀选择。证明这一步额外接用同题的三站访问链。对一组 $(0y,\varnothing)$，三枚带标签站 $i,j,k$ 同被访问的概率上界，是从 $0$ 经这三站到 $y$ 的六种二点乘积之和乘 $C/g(0,y)$，允许标签重合。该输入用于 (8) 和下文 (10)；(5)–(7) 只用两访。[同题使用的有限图有标访问链](../20261205-scale-polyline/work/height-shell-repair.md) · [逐位置不等式及证明 (2)](../../../../../Topic/ising-model-cache/research/critical-3d-ising-lorentzian/work/conditional-arc-scale.md#每组带固定标签的访问)

逐 $u\in A$，有

$$
 E_{Q_u}N_V\ge c_0 m,\qquad E_{Q_u}N_A\le Cb,\qquad
 E_{Q_u}(N_A N_V)+E_{Q_u}N_V^2\le Cmb .                            \tag{9}
$$

第一式按 $w\in V$ 用 (5) 的单站式相加。其余各式先在原律固定一枚标签 $u$，再除以 $p(u)\asymp h^2$。对第二式，两色两访链给 $P(u,v\in T)\le C h^2 g(u,v)^2$。对三站，把两组的链相乘，用 Cauchy–Schwarz 上盖为各排列的平方链之和。根的首腿平方花 $C h^2$，正好与除数相抵，远端比有界。余下的两条边至少一条跨 $A,V$。若仅一条跨窗，其平方至多 $C h^2$，一个自由站有 $O(R^3)$ 种位置，同窗边按差坐标求和至多 $b$。若两条都跨窗，两枚自由站的费用至多 $C m^2\le C' m b$。这同时处理 $u,v\in A,w\in V$ 和 $u\in A,v,w\in V$，给出 (9)。

令 $X=N_V\mathbf1_{\{N_V\ge c_0m/2\}}$，则 $E_{Q_u}X\ge c_0m/2$。在 $Q_u$ 上以 $X/E_{Q_u}X$ 为密度。正象限上 $(s,t)\mapsto 1/(st)$ 为凸函数，故

$$
 E_{Q_u}\frac{\mathbf1_{\{X>0\}}}{N_A}
 \ge \frac{(E_{Q_u}X)^3}{E_{Q_u}(N_A X)\,E_{Q_u}X^2}.
$$

代入 (9) 及选点等式 (3)，得到逐站下界。再用 $\sum_{u\in A}p(u)\asymp m$ 得 (8)。每个赢家只占自己的原份额。

若希望在一份已揭历史上直接读到条件下界，可在任一预定顺序中，独立以 $\theta=\epsilon_0/b$ 的概率标记每站，取首个既有标记又确实共同访问的站 $U_\theta$。$\epsilon_0$ 取充分小的固定常数。只报告每步两个条件是否同时满足，此前全失败。在 $u\in T$ 的换源律上，赢家 $u$ 的精确选择因子为 $\theta L$，$L=(1-\theta)^{N_{<u}}$，其中 $N_{<u}$ 是此前实际共同站数。由 $1-L\le\theta N_A$ 与 (9)，$E_{Q_u}L\ge1/2$，$E_{Q_u}(L N_V)\ge c_0 m/2$。以 $L/E_{Q_u}L$ 加权的二矩至多 $Cmb$。故

$$
 P(U_\theta\ \text{存在})\asymp m/b,\qquad
 P(N_V\ge c m\mid U_\theta=u)\ge c' m/b .                           \tag{10}
$$

第一式逐 $u$ 相加 $\theta p(u)E_{Q_u}L$，第二式用 Paley–Zygmund。在标点稀释前的每份原构形有 $N_A$ 个候选；若另对扫描顺序均匀化，每个候选恰占 $[1-(1-\theta)^{N_A}]/N_A$。式 (10) 只条件于这里明定的报告。继续公布删掉的边、未成功站的单色访问位或各标点的单独结果，应回到 (1)–(2) 再积分。

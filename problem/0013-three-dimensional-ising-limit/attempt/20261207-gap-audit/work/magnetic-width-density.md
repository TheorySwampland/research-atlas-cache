# 临界原格两点函数在半数二倍宽上的整壳下界

在三维最近邻零场 Ising 的临界点取无限体积两点函数 \(g(x)\)。以下所有宽度均取自同一个原模型。令 \(R_j=2^j\)，
\[
 q(r)=g(re_1),\quad \chi_r=\sum_{|x|_\infty\le r}g(x),\quad
 A_j=R_j^{3/2}q(R_j),\quad H_j=R_j^{-3/2}\chi_{R_j},\quad
 P_j=R_j^{-1/2}\sum_{k=0}^{R_j}(1+k)q(k).
\]
若 \(K_J\ge1\) 满足 \(\log(2+K_J)=o(\log\log J)\)，则有两个原宽密度下界
\[
 \liminf_{J\to\infty}\frac{\#\{1\le j\le J:H_j\ge K_J\}}{J}
       \ge \frac23,\qquad
 \liminf_{J\to\infty}\frac{\#\{1\le j\le J:A_j\ge K_J\}}{J}
       \ge \frac12 .                                                     \tag{1}
\]
若改取 \(K_J=(\log J)^\eta\)，以上两下界分别为 \(2/3-C\eta\) 和 \(1/2-C\eta\)，其中 \(\eta>0\) 足够小，\(C\) 与 \(\eta\) 无关。每枚 \(A_j\ge K_J\) 的好宽在整圈 \(R_j/8\le |x|_\infty<R_j/4\) 上逐点满足
\[
                       g(x)\ge c K_J |x|_\infty^{-3/2}.                 \tag{2}
\]
当轴向下幂指数 \(p_* =\liminf_{n\to\infty}[-\log q(n)]/\log n=3/2\) 时，把 (1) 的窗口改成任意固定 \(0<\theta<1\) 的 \(\theta J\le j\le J\)，用该窗口的长度作分母，同样成立。这覆盖了原问题剩下的平方边际分支。上述有限密度是相对于二倍宽的指标计数。

## 已有原格输入

[MMS、滑动红外估计和临界泡下界](window-bubble-bound.md)给 \(q(3|x|_\infty)\le g(x)\le q(|x|_\infty)\)、轴向 \(q\) 单调及 \(\chi_s/\chi_r\le C(s/r)^2\)（\(s\ge r\ge1\)）。旧的[真实 Coulomb 缺口与低谷间距](coulomb-rate.md)式 (5) 进一步说明，若 \(P_j,P_k\le U\)、\(k>j\)，则 \(2^{k-j}\) 不能落在
\[
  [C(2+U)^4,\ c(1+\log B_{R_j})^{1/130}(2+U)^{-2}],
 \qquad B_R=\sum_{|x|_\infty\le R}g(x)^2\ge c\log R .               \tag{3}
\]
这些输入已含临界四点上盖和删域代价。对 \(\sqrt J\le j\le J\) 有 \(1+\log B_{R_j}\ge c\log J\)。将此段分成长度 \(c_1\log\log J\) 的整数块，取 \(c_1>0\) 足够小。如果 \(1\le U\le(\log J)^{\eta_0}\) 且固定 \(\eta_0>0\) 足够小，每块中所有低 \(P\) 指标的直径至多 \(C(1+\log(2+U))\)，因为两个指标之距的上限已经落实在 (3) 的右端以内。于是
\[
 \#\{1\le j\le J:P_j\le U\}\le C J\frac{1+\log(2+U)}{\log\log J}.     \tag{4}
\]
初段 \(j<\sqrt J\) 由长度支付。

## 从历史轴和回收同宽磁化率

MMS 给 \(q(R_i)\le C\chi_{R_i}/R_i^3\)，将 \(P_j\) 的轴和按二倍宽分组可得
\[
 P_j\le C\sum_{i=0}^j2^{-(j-i)/2}H_i .
\]
另一方面，滑动红外估计和 \(\chi\) 单调分别给
\[
 H_{i-h}\ge c2^{-h/2}H_i\quad(0\le h\le i),\qquad
 H_{i+h}\ge 2^{-3h/2}H_i\quad(h\ge0).                                 \tag{5}
\]
固定 \(0<\epsilon\le1/2\)，令 \(K\ge 2+H_0\)。若 \(P_j>C2^{L_0}K/\epsilon\)，至少有一枚 \(i\le j\) 满足
\[
 h=\log_2(H_i/K)\ge L_0+(1-\epsilon)(j-i)/2 .
\]
这是由互补事件上的几何和 \(\sum_{n\ge0}2^{-\epsilon n/2}\le C/\epsilon\) 得到。\(L_0\) 是下文选取的足够大绝对常数。设 \([a,b]\) 为 \(H\ge K\) 在 \([0,J]\) 内包含 \(i\) 的极大连续区间。因 \(H_0<K\)，有 \(a\ge1\)。若 \(j>b\)，则 \(b<J\)。在 \(a-1,b+1\) 分别使用 (5) 得
\[
 i-a\ge 2h-C,\qquad b-i\ge 2h/3-1,\qquad
 |[a,b]|\ge 8h/3-C .
\]
孤立某一条这样的区间，它能负责的所有 \(j\) 除自身以外，只能在其右侧长度至多
\[
 \Big(\frac{2}{1-\epsilon}-\frac23\Big)h
                -\frac{2L_0}{1-\epsilon}+1
 \ \le\ \frac{(2/(1-\epsilon)-2/3)}{8/3}|[a,b]|
\]
的延长段内。最后一步的取整及 \(C\) 由足够大的固定 \(L_0\) 支付，对 \(\epsilon\le1/2\) 一致。接触 \(J\) 的区间无右侧费用。对互不相交的高 \(H\) 区间求和得到
\[
 \#\{j\le J:P_j>C'K/\epsilon\}
   \le (3/2+C\epsilon)\#\{1\le j\le J:H_j\ge K\}.                    \tag{6}
\]
全部计数对 \(j\ge1\)。较小 \(K\) 先增大到 \(2+H_0\) 得同样下界。以 \(T=\log\log J\)、\(\epsilon=1/T\) 代入 (4)–(6)，在 \(\log(2+K)\le c T\) 内有
\[
  \frac1J\#\{j\le J:H_j\ge K\}
  \ge\frac23-C\frac{1+\log(2+K)+\log T}{T}.                            \tag{7}
\]

## 以磁化率增长回收同宽轴值

取整数 \(L\ge1\)，写
\[
 w_j=\log_2(\chi_{R_{j+L}}/\chi_{R_j}),\qquad
 \phi_j=\big[\log_2(H_j/(K2^{4L}))\big]_+ .
\]
滑动红外给 \(0\le w_j\le 2L+C\)，MMS 及轴向单调则逐站给
\[
 w_j\le\log_2(1+C2^{3L}A_j/H_j).                                        \tag{8}
\]
后一式在环带 \(R_j<|x|_\infty\le R_{j+L}\) 逐点用 \(g(x)\le q(R_j)\)。以下不等式同时追踪轴阈值和窗内的真实磁量：
\[
 (2L+C){\bf1}_{A_j\ge K}+C2^{-L/2}
   \ \ge\ \tfrac32 L\,{\bf1}_{H_j\ge K2^{6L}}+\phi_{j+L}-\phi_j.       \tag{9}
\]
若 \(H_j\ge K2^{6L}\)，单调性保证 \(H_{j+L}\ge2^{-3L/2}H_j>K2^{4L}\)，右边恰为 \(w_j\)。当 \(A_j<K\) 时，(8) 将它上盖为 \(C2^{-3L}\)。在其余情形，仅需处理 \(\phi_{j+L}>\phi_j\)，这时 \(H_{j+L}>K2^{4L}\)，滑动红外给 \(H_j\ge cK2^{7L/2}\)。势增量至多 \(w_j\)，若 \(A_j<K\)，再用 (8) 得 \(w_j\le C2^{-L/2}\)。这证明 (9)。

对 \(1\le j\le J\) 求和，势差只留下尾部 \(L\) 项减去开头 \(L\) 项。尾部非负；初端由 \(H_j\le C2^{j/2}H_0\) 可知在 \(L\) 足够大时均为零。故在 \(K2^{6L}\) 对 (7) 取值，
\[
 \frac{\#\{1\le j\le J:A_j\ge K\}}{J}
  \ge\frac12-C\left[\frac1L+
              \frac{1+\log(2+K)+L+\log T}{T}\right].                    \tag{10}
\]
取 \(L=\lfloor\sqrt T\rfloor\) 得 (1) 对 \(A\) 的两种形式。MMS 下盖直接给出 (2)。


对固定幂还能写出系数。[同一低谷间距证明](coulomb-rate.md)在式 (9) 后将 (3) 的右端提高到 \(c(1+\log B_{R_j})^{1/120}(2+U)^{-31/30}\)。当 \(U=(\log J)^{\eta+o(1)}\)、\(j\ge\sqrt J\)，每个分块可取到 \((1/120-31\eta/30-o(1))\log_2\log J\) 个指标，块内低指标直径至多 \((4\eta+o(1))\log_2\log J\)。因 (6) 只把阈值乘 \(O(T)\)，(9)–(10) 只再乘 \(2^{O(\sqrt T)}\)，均保持指数 \(\eta+o(1)\)。由此对 \(0\le\eta<1/604\)，(1) 中两下密度的显式下界分别是
\[
 \frac23\,\frac{1-604\eta}{1-124\eta},\qquad
 \frac12\,\frac{1-604\eta}{1-124\eta}.
\]

## 平方边际内的局部窗口

若 \(p_*=3/2\)，对每个 \(\xi>0\) 最终 \(q(r)\le r^{-3/2+\xi}\)，MMS 壳和遂给 \(\max_{i\le J}\log^+ H_i=o(J)\)。故在 \(j\ge\theta J\) 重新使用 (6) 时，每条见证的 \(j-i=o(J)\)；因左端 \(a-1\) 至 \(i\) 的高区间可能很长，还需单列支付跨过左端的区间。若某个跨左端区间结束于 \(b\)，其对 \(j>b\) 的总外延长至多 \(O(\max_{i\le J}\log^+ H_i)=o(J)\)；在区间自身，只按落入窗口的部分支付。若整个见证区间早于 \(\theta J\)，其能覆盖的指标也都落在窗口最初 \(o(J)\) 项。其余区间完整落于窗口内，证明 (6) 的计数没有改动。(4) 的分块亦可直接从 \(\lceil\theta J\rceil\) 开始。对 (9) 的和，左端势最多额外支付 \(Lo(J)\)；除以 \(L(1-\theta)J\) 后消失。故两比例和所有整壳下界仍然成立。此密度断言没有给出这些宽的四阶常数下界。

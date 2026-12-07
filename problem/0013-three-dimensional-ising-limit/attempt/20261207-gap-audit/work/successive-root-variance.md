# 在整条真实删根路径上累计原窗四阶

取有限零场自由铁磁图，固定非零非负磁窗。每次在当前余图用该窗的实际二点权抽两端，抽一份两端有源的整数电流和一份独立真空，删去并图中载两端的完整分量。在新图重复，直至磁窗清空。这里每一步都实删一枚根。以起始方差为单位归一窗，记为 \(X\)。若第 \(i\) 步前的余图是 \(D_i\)，置
\[
 x_i=\langle X^2\rangle_{D_i},\qquad u_i=-\kappa_{4,D_i}(X),\qquad
 d=u_0,\quad A_k=\sum_{i<k}u_i .
\]
所以 \(x_0=1\)，各个 \(u_i\) 使用同一原窗方差平方作单位。清空后所有量取零，\(A_k\) 保持最后的值。每次至少删一枚窗内站，试验在有限步内结束。

设 \(w_j\) 为起始窗的 Lee–Yang 零点权，\(\sum w_j=1\)，置
\[
 a=\max_j w_j,\qquad \ell=\frac{\sum_j w_j^3}{\sum_j w_j^2},
 \qquad d/3\le\ell\le a\le\sqrt{d/3}.
\]
当原四阶 \(d\) 很小时，沿一次完整试验就能同时估计每个时刻的累计四阶。有绝对常数使
\[
 E\sup_{k\ge0}|A_k+x_k^2-1|^2\le C a.                           \tag{1}
\]
特别是清空时 \(A_{\rm end}\to1\) 依均方成立，只要求起始图的 \(d\to0\)。原图的分散、余图中两点函数的形状及所需步数都可以变化。

还有对指定损失的下尾估计。给定 \(0<\alpha<1\)，令 \(T_\alpha=\min\{k:x_k\le\alpha\}\)。对所有整数 \(n\ge1\) 满足 \(s=1-\alpha^2-nd>0\)，
\[
 P(T_\alpha\le n)
     \le \exp\!\left[-\frac{c s^2}{nd\ell+sa}\right].         \tag{2}
\]
例如在 \(n\le(1-\alpha^2-\epsilon)/d\) 步内，跌破 \(\alpha\) 的概率至多 \(e^{-c_{\alpha,\epsilon}/a}\le e^{-c_{\alpha,\epsilon}^\prime/\sqrt d}\)。若最大零点权与 \(d\) 同阶，此处已是 \(e^{-c/d}\)。此前对同一试验的一阶估计为 \(nd/(1-\alpha^2)\)，在 \(n\) 与 \(1/d\) 同阶时只给常数。[原试验与保留方差后的几何结论](../../20261205-fk-overlap-growth/work/successive-root.md)

## 条件于当前余图的磁损失

记 \(Z_i=x_i-x_{i+1}\)，以 \(E_i\) 表示给定全部前史的期望。在 \(x_i>0\) 时，单根公式给 \(E_i Z_i=u_i/(2x_i)\)。令 \(w_j(D_i)\) 表示始终以原起始窗 \(X\) 为单位的零点权，\(S_m(D_i)=\sum_j w_j(D_i)^m\)，\(S_1(D_i)=x_i\)。展开 \(\log\langle e^{tX}\rangle_{D_i}\) 可知 \(S_m(D_i)\) 是带符号 \(2m\) 阶累积量的固定正倍数，故 \(S_m(D_i)\le S_m(H)\)。让 \(m\to\infty\) 并取 \(m\) 次根，得 \(\max_j w_j(D_i)\le a\)。未归一四阶亦给 \(0\le u_i\le d\)。

在当前余图应用[按损失取权的指数矩 (2)](root-magnetic-loss.md)。相对窗归一的最大零点权为 \(\max_j w_j(D_i)/x_i\)。将相对损失 \(Z_i/x_i\) 换回原单位，其损失加权的指数尺度至多 \(a\)。于是对每个 \(m\ge2\)，有
\[
 E_i Z_i^m \le m! (Ca)^{m-1}E_i Z_i.                                 \tag{3}
\]
这是展开该损失加权指数矩后逐个取项的直接结果；零余窗时两侧同取零。特别地，\(\sum_i Z_i=1\) 逐样本成立，故
\[
 E\sum_i Z_i^2\le C a\,E\sum_i E_i Z_i=C a.
\]

令 \(L_i=2x_i Z_i\)，有 \(E_i L_i=u_i\)。\(M_k=\sum_{i<k}(L_i-u_i)\) 为鞅，各步的条件方差至多为 \(4E_i Z_i^2\)。Doob 二次最大不等式给 \(E\sup_k|M_k|^2\le C a\)。同时
\[
 1-x_k^2=\sum_{i<k}(L_i-Z_i^2),\qquad
 0\le\sum_i Z_i^2\le1 .
\]
由此 \(A_k+x_k^2-1=\sum_{i<k} Z_i^2-M_k\)，且 \(E(\sum Z_i^2)^2\le E\sum Z_i^2\)。这证明 (1)，包括终点。

## 多少枚实体磁根能删去固定比例

对此处的高阶矩可保留起始窗的六阶信息。将[单根矩上盖 (4)](root-magnetic-loss.md)写回原单位，得
\[
 E_i L_i^m\le m!(2m+1)x_i^{m-1}S_{m+1}(D_i)
       \le m!(2m+1)a^{m-2}S_3(H)\qquad(m\ge2).
\]
第一式用 \(L_i=2x_i Z_i\)，而 \(S_3(H)=d\ell/3\)。对 \(0\le\lambda<(C_1a)^{-1}\) 求指数级数并用 \(1+y\le e^y\)，得到
\[
 E_i e^{\lambda(L_i-u_i)}
   \le \exp\!\left(\frac{C_1\lambda^2 d\ell}{1-C_1\lambda a}\right).
\]
迭代到第 \(n\) 步。\(x_i\) 单调，故 \(T_\alpha\le n\) 等价于 \(x_n\le\alpha\)，而 \(1-x_n^2\le\sum_{i<n}L_i\)。在此事件有 \(M_n\ge s\)。取 \(\lambda=s/[2C_1(nd\ell+sa)]\)，用指数 Markov 不等式即得 (2)，调整普适常数即可。

反过来，若在 \(n\) 步内跌破 \(\alpha\) 的原概率至少为 \(p>0\)，则
\[
       d\ \ge\ c_\alpha\min\left\{\frac1n,
                          \frac1{\log^2(2/p)}\right\}.                  \tag{4}
\]
事实上，若 \(nd<(1-\alpha^2)/2\)，(2) 给 \(p\le e^{-c_\alpha/\sqrt d}\)；其余情形直接用 \(nd\) 的下界。例如当 \(n\to\infty\) 时，若跌破事件的概率至少为 \(n^{-B}\)，其中 \(B\) 固定，最终仍有 \(d\ge c_\alpha/n\)。

在三维精确临界原格，先固定物理宽度 \(W\)，在足够大的自由宿主抽这一整条路径。若 (4) 的事件在耗尽宿主时保有概率下盖，原无限自由态的 \(d_W\) 也满足 (4)，由有限窗二、四阶矩的热力学极限即得。另一方向，若 \(d_W\to0\)，可逐宽取 \(d_H/d_W\to1\) 的自由宿主。在[已有空间估计](../../20261205-fk-overlap-growth/work/successive-root.md)式 (2) 的可用宽度上，只要 \(x_i\ge\alpha\)，下一根以固定条件概率同时有宏观跨度、足够大的窗内站数及二点容量。现在固定 \(0<t<1-\alpha^2\)，取 \(n=\lfloor t/d_H\rfloor\)，用本页 (2) 与条件伯努利下尾可知，以至少 \(1-e^{-c/\sqrt{d_H}}-e^{-c'n}\) 的概率，末端仍有 \(x_n>\alpha\)，且同一余图试验已生成至少 \(c'n\) 枚具有上述性质、两两不交的原磁根。三维临界几何能以多大概率阻止这些根共存，仍是用 (4) 推出原窗常数四阶所需的输入。

# 隐去两轴的次序，只差一个首项常数

## 1　格上实验与结论

采用[同壳远键](far.md)的全部候选输入，另用[分离图样 (2)–(4)][mix]及[全尺度臂假设][arm]、[三壳稿第 2 节](equality.md)的强核和[固定端的出口 (1)][exit]。全篇只在原临界自由态与它的实际切线上工作。两张完整分隔球壳，半径 $r<R$。格上两半径都充分大，间隙大于固定壳厚度的两倍。

取有限群 $G$，由磁翻号、各轴反射、交换一二轴生成。字符 $\chi$ 只在最后一枚生成元上为负。抽一份实际双壳图样 $(\xi,\eta)$，独立均匀抽 $g\in G$，给观察者 $(g\xi,\eta)$。记
$$
                     I(r,R)=I(\chi(g);g\xi,\eta).
$$
也就是猜测内壳一二轴的次序。两壳的边际都不泄漏这一位。对数取自然底。与[两枚近邻键](coin.md)不同，这里没有挑选特定键，不用两份样本。

**结论。** 有统一 $\epsilon>0$，对所有充分大 $R/r$，
$$
           c(r/R)^6\le I(r,R)\le C(r/R)^6.
$$
固定场的一次远距首项是 $\tfrac12(r/R)^6$。判断 C 只缺锐常数，
$$
 \boxed{\quad {\rm C}\quad\Longleftrightarrow\quad
       \liminf_{L\to\infty}\limsup_{N\to\infty}
          2L^6 I(N,\lfloor LN\rfloor)\le 1 .\quad}                 \tag{1}
$$
这里 $N$ 先趋于无穷，倍率只需沿同一无穷列。未证明右端。第 2 节给保留整个净损失的乘法公式，第 3 节说明为何不能漏掉初端随 $L$ 移动的那批场。第 4 节的最大相关版本甚至只需一个固定倍率的非严格上界。

## 2　净损失是中壳的方向差

写 $K$ 为两壳联合律相对边际积 $\pi_r\otimes\pi_R$ 的密度。设
$$
 K_0(\xi,\eta)=\fint_G K(g^{-1}\xi,\eta)\,dg,\qquad
 K_\chi(\xi,\eta)=\fint_G\chi(g) K(g^{-1}\xi,\eta)\,dg,\qquad
 \Gamma(r,R)=\int K_\chi^2\,d\pi_r d\pi_R.
$$
有限群的平均以均匀概率计。给定 $\chi(g)=\pm1$ 后的密度为 $K_0\pm K_\chi$。由[相对混合][mix]及全尺度输入，$\|K-1\|_\infty\le C(r/R)^\alpha$，先将两壳夹入内外两个立方区域。故用[二值熵函数](coin.md)得
$$
  I(r,R)=\int K_0\psi(K_\chi/K_0)\,d\pi_r d\pi_R
      =\tfrac12\Gamma(r,R)\big(1+O((r/R)^\alpha)\big).              \tag{2}
$$
以下记 $T_{r,R}$ 为在字符 $\chi$ 上由内传向外的条件期望。两壳联合律在对角作用下不变，故它的核正是 $K_\chi$，平方 Hilbert–Schmidt 范数为 $\Gamma$。每个中壳 $r<s<R$ 都给精确的复合 $T_{r,R}=T_{s,R}T_{r,s}$，因而
$$
                   \Gamma(r,R)\le\Gamma(r,s)\Gamma(s,R).           \tag{3}
$$
这一步不把 Shannon 信息当作满足同样精确的乘法律。

保留[同壳远键 (4)–(6)](far.md)的 $Y_R,A_r,u_R$，分别是中心 $J$ 在外壳上的预测、内壳的剪切系数代表和 $\|Y_R\|_2$。有
$$
             T_{r,R}=|Y_R\rangle\langle A_r|+E_{r,R},
          \qquad\|E_{r,R}\|_{\rm HS}\le C(r/R)^{3+\epsilon}.        \tag{4}
$$
证明先用该稿 (4) 传到外壳，给同一式的算子范数。为得平方核范数，停在 $R/4$，再过至 $R$。末段的 Hilbert–Schmidt 范数由固定比有界图样密度统一上盖，主项仍恰为右侧，因 $Y_{R/4}$ 传成 $Y_R$。中间半径取整无影响。由 $u_R\asymp R^{-3}$、$u_r\|A_r\|\ge1$ 和 $\|A_r\|\lesssim r^3$，首项两侧均有严格的同阶界。

定义
$$
    q_N=N^6u_N^2,\qquad d_N=\log(u_N^2\|A_N\|^2)\ge0 .
$$
两者一致有界，$q_N$ 还有统一正下盖。减小 $\epsilon$ 后，(2)、(4) 给
$$
 \boxed{\quad
 \log\big(2 (R/r)^6 I(r,R)\big)
       = \log q_R-\log q_r+d_r+O((r/R)^\epsilon).
       \quad}                                                       \tag{5}
$$
把 $2I$ 换成 $\Gamma$ 或 $\|T\|^2$ 均成立。**中壳公式**随即为
$$
 \log\frac{2 I(r,s) I(s,R)}{I(r,R)}
                  = d_s+O((r/s)^\epsilon+(s/R)^\epsilon).
                                                                    \tag{6}
$$
共用两端，$q_r,q_s,q_R$ 全部精确消去。二次核版本把 $2I$ 换成 $\Gamma$，其左边在有限格距已非负。上述两个比例同时趋零，若 $X_s\to X$，右端趋于 $d(X)=\log(1+\mathcal D(X))$，由[远键 (2)、(5)–(7)](far.md)。它恰在固定场为零。仅保留一个壳的预测系数时，可直接用[条件互信息 (3)](coin.md)测同一缺陷。

## 3　一次远距上界推出全部取等

在实际场 $X$ 上记 $X[t]$ 为将长度单位放大 $t$ 后的归一场。$q_N$ 沿每条实际收敛列有唯一连续极限 $q(X)$，由[固定定标][unit]和[球面预测的强连续性][pred]。记 $V=\log q$。$d$ 也是连续函数。若 (1) 右端成立，取共同的 $L_j\to\infty$。先固定 $j$，对任意 $X$ 取实现它的原格列，在 (5) 中令 $r=N,R=\lfloor L_j N\rfloor$，得
$$
         V(X[L_j])-V(X)+d(X)\le o_j(1)
                            \qquad (X\in\mathcal K),                \tag{7}
$$
右端对整个实际紧集 $\mathcal K$ 一致。确实上盖取原格 $\limsup_N$，误差另付 $C L_j^{-\epsilon}$。不需要先交换两次极限。

取 $V$ 在 $\mathcal K$ 上的最小点 $P$。代入 (7) 迫使 $d(P)=0$，所以 $P$ 伸缩固定。若 C 失败，[固定端出口 (1)][exit]给一条非固定实际轨道 $X$，满足 $X[t]\to P$ 当 $t\downarrow0$。在 (7) 改取初端 $X[1/L_j]$，舍去非负的 $d$，即得 $V(X)\le V(P)$。于是 $X$ 也取最小值。再用 (7) 固定初端 $X$，又得 $d(X)=0$，矛盾。这里用的是指定那个最小点的出口。只得存在某个固定点、或仅令不变概率支在固定集上都不够。

反之，C 时实际紧集只有一枚固定场，故 $d_N\to0$、$q_N$ 趋一个正常数。按两重极限次序使用 (5) 给 (1)，而且外层有极限一。整个证明没有用原格磁幅度的纯幂。

## 4　取最大相关时可停在一档

令 $v_{N,L}=\|T_{N,\lfloor LN\rfloor}\|$，与[两壳稿第 1 节][pred]的剪切扇区相同。对任意一个固定 $L>1$ 有
$$
 \boxed{\qquad
       {\rm C}\quad\Longleftrightarrow\quad
            \limsup_{N\to\infty} L^3 v_{N,L}\le1 .
       \qquad}                                                       \tag{8}
$$
直接证明如下。由[球面强核][kernel]，上盖传到每个 $X$，故 $V(X[L])\le V(X)$，因为中心剪切预测确实由内传至外。凡 $X$ 取 $V$ 全局最小值，沿其正向 $L$ 倍列每步的范数比都恰为 $L^{-3}$。正向算子在这枚向量上达到范数，故正规化后的反向预测也完全对齐。沿该列相乘，用[远键 (7)–(8)](far.md)即知该场固定。若 C 失败，再从此最小点取一条非固定出口，沿 $L^{-j}$ 取极限同样迫使这条轨道取最小值，矛盾。

也可直接由算子范数次乘性沿 $L^j$ 迭代，再用 (5)、(7)。反向在固定场上由自伴径向表示及正向余幂得到。具体地，按[一行预测 (2)][one]，在预测自旋二的正交补上，固定场的传递范数至多 $C L^{-3-\delta}$ 于大倍率成立，因自伴性使该补不变。将任意固定倍率升到高次幂再开根，故补上的范数不超过 $L^{-3-\delta}$。在首项正好为 $L^{-3}$。这证明 (8) 而不要求固定端没有低标量。

因此若 C 失败，对每个 $\rho>0$ 还有
$$
       \inf_{L\ge1+\rho}\limsup_{N\to\infty} L^3 v_{N,L}>1 .
$$
否则一列倍率趋于无穷就由 (5)、(7) 矛盾。有界倍率取极限时用[变动球面强核][kernel]，任一固定实际列均可测试这个极限倍率，仍矛盾于 (8)。

**未决。** 目前只知 $v_{N,L}\le C L^{-3}$ 于充分大的倍率。缺少 (1) 或 (8) 中的首项常数。固定点的正贡献已经由 (5)–(6) 精确分开，不能用同阶上盖代替取等。

[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[arm]: ../../20261211-tangent-uniqueness/thermal/rank.md
[unit]: ../../20261212-ising-trace-ward/unit.md
[pred]: ../../20261213-bridge-entropy/work/triangle.md
[one]: ../../20261213-bridge-entropy/work/oneshell.md
[kernel]: ../../20261211-ising-c4-05/globe/kernel.md
[exit]: ../../20261211-c4-01-dilation-order/terminal/exit.md

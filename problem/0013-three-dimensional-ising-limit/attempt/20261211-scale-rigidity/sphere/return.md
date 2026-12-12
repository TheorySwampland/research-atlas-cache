# 将带边严格代价放到原格回归测度

采用[严格代价 (1)–(5)](detect.md)、[实预解比较 (1)](weight.md)、02 [原格平衡 (1)][balance]及所列候选前提。本页只用固定起始切线的大推进。特别不必在跨切线的双楔测试上交换两次取限，也不要求所有首谱小于 $3/2$。

## 单一平均

假设完整 C 失败。令 $m$ 为 02 在非固定集 $\mathcal S$ 上选出的伸缩不变正 Radon 测度，容许 $m(\mathcal S)=\infty$。记 $E(X)=E_X(1)$ 为其[单磁全重数平方][variance]。特别
$$
      0\le E\le C,\qquad
      0<\int E\,dm=\int e_X(1)\,dm<\infty .
$$
按[跨尺度平均稿](detect.md#有限距离的检验)取 $s_n=2^{-n}$，$n\ge2$，$l_n=\sqrt{s_n-s_n^2/2}$，$\lambda=\lambda_Y$，定义
$$
 \begin{aligned}
       R_n(Y)&=\frac{\mathcal D_Y(s_n)+s_n^{2\lambda}}
                  {|B_Y(s_n^\lambda)|^2+s_n^{2\lambda}},\\
       a_n(Y)&=R_n(Y)^p-1,\qquad p>0 .
 \end{aligned}                                                      \tag{1}
$$
两项相同的小量保证全程开管内的分母严格正且在尺度固定点上仍有 $R_n=1$。$\mathcal D_Y$ 的常数见[单边判据](bound.md)。$a_n\ge-1$，在每个固定 $n$ 有界且可测。

任取非负 $W\in L^1(m)$，可依 $m$，记
$$
             A_n(Y)=\max\{a_n(Y),-W(Y_{[l_n]})\}.
$$
有共同常数 $c_p>0$ 使对任意固定 $n_0\ge2$，
$$
 \boxed{\quad
    \liminf_{N\to\infty}\frac1N
          \sum_{n=n_0}^N\int_{\mathcal S} A_n(Y)\,dm(Y)
                       \ \ge\ c_p\int E(X)\,dm(X)>0 .
        \quad}                                                      \tag{2}
$$
每项负部可积，允许左边为正无穷。若有非固定不变概率，可按 02 选有限 $m$，取 $W=1$，此时 (2) **直接是有号读数** $R_n^p-1$ 的平均。一般可取 $W=C E$ 或取 02 的[小幂可积函数][small]的任意常数倍。这里没有对所有切线取上确界。若能对此回归测度证明一次非正的反向上盖，即得 C。仍缺此上盖。

## 零幅度及历史

$W$ 可先截为与一的较小者。记 $\mathcal B_0=\{Y:b(Y)=0\}$。在每枚尺度固定切线上单独使用[反向首态公式][select]的末段，给 $b(Y)=2^{\lambda_Y/2}$。因此 $|b|$ 足够小的集合远离固定点集，有有限 $m$ 测度。若 $m(\mathcal B_0)>0$，则由[径向检验 (2)](sector.md)与 $\mathcal D_Y(s)\ge c s^{\lambda-\alpha}$，$R_n$ 在该集合至少按一致正的指数增长，(2) 立即成立。以下假设 $m(\mathcal B_0)=0$，于是
$$
                      m\{|b|<\eta\}\longrightarrow0
                                      \qquad(\eta\downarrow0).
$$

固定 $0<\kappa<(1-\beta)/2$，令 $h=2p\kappa\log 2$。给定 $D>1$，定义坏项集合
$$
   \mathcal B_n=\{Y:\ \exists n_0\le j\le n,\quad
                              a_j(Y)_+>D e^{h(n-j)}\}.
$$
若 $Y\notin\mathcal B_n$，则由 (1) 的分母一致有界，
$$
           \sup_{s_n\le u\le1/2}
                 (s_n/u)^\kappa L_Y(u)\le C(D,n_0,p).
                                                                    \tag{3}
$$
二幂点之间按[单边判据](bound.md#充分性)补齐。另一方面，Tonelli 和等比级数给
$$
    \sum_{n=n_0}^N m(\mathcal B_n)
           \le\frac1{D(1-e^{-h})}
                      \sum_{j=n_0}^N\int a_j(Y)_+\,dm(Y).           \tag{4}
$$
这里每组历史在同一 $Y$ 上读取。移到 $X=Y_{[l_n]}$ 后各项的 $Y$ 已不同，所以要在 (4) 中先积分。

## 取极限的顺序

令 $Y_n=X_{[1/l_n]}$。对每个固定 $X$，在 $Y_n\notin\mathcal B_n$ 且 $|b(Y_n)|\ge\eta$ 的全部指标上，
$$
         \liminf a_n(Y_n)
                    \ge(1+\Delta_X)^p-1\ge c_p E(X).               \tag{5}
$$
取空列下极限为正无穷。确实，(3) 允许用[磁零点 (1)–(7)](residue.md)，再用[严格代价 (2)](detect.md)和弱下半连续。$B_Y(s_n^\lambda)/b(Y)\to1$ 在该集合一致。末步用[实预解比较 (1)](weight.md)及 $E$ 一致有界，$c_p$ 不随 $D,\eta$ 变化。

设 $C_0=\sup c_p E+1$。将 $(c_p E(X)-A_n(Y_n))_+$ 限在 (5) 所述好项上，以 $c_p E(X)+W(X)$ 支配，故积分趋零。其余两类各用 $C_0$ 上盖，按伸缩不变性得到
$$
  \int A_n\,dm\ge c_p\int E\,dm-o_{D,\eta}(1)
                      -C_0 m\{|b|<\eta\}-C_0 m(\mathcal B_n).
$$
若有任一项正部积分无穷，(2) 自动成立。否则以 $\int a_j{}_+\,dm\le\int A_j\,dm+\int W\,dm$ 代入 (4)。平均后将含 $\sum\int A_j$ 的项移到左侧，其系数成为 $1+C_0/[D(1-e^{-h})]$。先令 $N\to\infty$ 取下极限，再送 $\eta\downarrow0$ 和 $D\to\infty$，即得 (2)。没有把可能无限的总测度乘上一个趋零误差。

## 何时可去掉负部截断

上述证明也允许用原始 $a_n$，条件是其在起始切线单位中的负部
$$
                     X\longmapsto a_n(X_{[1/l_n]})_-
$$
在 $L^1(m)$ 中相对弱紧。例如可用同一非负可积函数支配它们。对一般情形，取有限测度的紧集使集外的该族积分任意小，这是弱紧性对递减余集的一致绝对连续性，也可直接将这条集外条件作假设。因 $a_n\ge-1$，紧集上只须取 $W$ 为其指示，得 (2) 后去掉截断。也允许只有集外积分的上极限平均任意小，证明完全相同。若无此类输入，(2) 的截断不能直接去掉。

[balance]: ../../20261211-ising-c4-02-entropy/front/balance.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[small]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[select]: ../../20261211-tangent-uniqueness/shell/ground/selection.md#回到全律与反向

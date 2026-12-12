# 固定切线上的严格代价与跨尺度平均

沿用[单边判据 (1)–(2)](bound.md)、[带边余量 (1)](stability.md)的候选前提。下文将二幂列的每尺度检验放宽为下极限平均，允许稀疏的坏尺度。不预设首谱的数值上界为 $3/2$，也不要求弱极限在变化的起始切线上收敛。本稿是条件推导，平均不等式本身待证。

## 只在一条切线上计算的代价

固定实际切线 $X$。让 $d$ 在包含所有首谱的固定紧区间 $J\subset(1,\infty)$ 内变化。记 $H=\mathcal H_d(X)$，$w=w_{d,\sqrt2}$，$W_d=\int_0^\infty w(S)\,dS$，$P_T=\mathbf1_{\Lambda\le T}$。$F_S,n_d,A_d$ 见[角平均 (2)–(4)](average.md)。在 $X$ 的内部空间计算
$$
 \begin{aligned}
  U_X(d)&=\frac1{A_d H}\int_0^\infty w(S)
                 \big|\|IF_S\|^2-H n_d(S)\big|\,dS,\\
  V_X(d)&=\frac1{4W_d A_d H}
       \iint_{0<T<S} w(S)w(T)
                    \|P_T IF_S-IF_T\|^2\,dT\,dS,\\
  \Delta_X&=\min_{d\in J}\max\{U_X(d)^2,V_X(d)\}.
 \end{aligned}                                                     \tag{1}
$$
两项都有限且关于 $d$ 连续。具体地，在正紧 $S$ 段上，角平均稿的 Bessel 估计在 $J$ 上可一致使用，或在端点积分中把衰减幂统一略减。因而 $IF_S$ 对 $d,S$ 二次连续。$\int w\|IF_S\|^2=A_d H$ 连续，非负被积函数逐点连续，故以取两份密度的较小者再用支配收敛，得到密度在 $L^1$ 连续。对 $w n_d$ 和 $w$ 同理。于是两端尾一致可删，第二式另用 $2(\|IF_S\|^2+\|IF_T\|^2)$ 上盖。此处 $P_T$ 始终作用在同一 Hilbert 空间。

对满足[磁零点 (1)](residue.md)的任一抽列，若 $b_*\ne0$，则相应弱极限余量 $G$ 满足
$$
               G\ge\Delta_X,\qquad
          X\text{ 非尺度固定}\ \Longrightarrow\ \Delta_X>0 .        \tag{2}
$$
确实，按[余量 (1)](stability.md)及 Cauchy 得 $U_X(d)\le\sqrt G$。又 $P_T C_S=C_T$，所以第二式被积向量为 $P_T E_S-E_T$，平方后分别积分得 $V_X(d)\le G$。这证明前一句，常数不涉及抽列所用的范数上盖。

若 $\Delta_X=0$，取实现极小的 $d$，则 $\|IF_S\|^2=H n_d(S)$ 对所有 $S>0$ 成立。另有 $P_T IF_S=IF_T$ 对所有 $0<T<S$ 成立，可从几乎处处先用 $S$ 连续再用 $T$ 右连续。配合长度支撑，按[角平均稿末节](average.md#一次-cauchy-及其取等)的 Abel 反演和阶梯窗交织即给 $X$ 整场固定。这里却不必先取得一个实现最小值的弱极限。

## 有限距离的检验

对每个实际切线 $Y$，写
$$
    B_Y(v)=(2v-v^2)^{\lambda_Y/2}
             \langle \xi_Y(0),e^{(1-v)P_Y}v_Y\rangle .
$$
令 $s_n=2^{-n}$，$n\ge2$。固定任意 $p>0$，定义
$$
       M_n=\sup_Y
         \left[\frac{\mathcal D_Y(s_n)}
                     {|B_Y(s_n^{\lambda_Y})|^2}\right]^p
$$
如[单边判据](bound.md)定标，零分母记为正无穷。则
$$
 \boxed{\qquad
      \text{完整 C}\quad\Longleftrightarrow\quad
        \exists\, n_0\ge2,\quad
       \liminf_{N\to\infty}\frac1N\sum_{n=n_0}^N M_n\le1 .
       \qquad}                                                      \tag{3}
$$
上确界仍在平均**里面**。从某个固定项开始可避开有限项的零分母。右边只在开管内测，未先除以待定极限。可以把 $s_n^{\lambda_Y}$ 换成 $s_n^h$，只要 $2h(3/2-\beta)>\max J-\alpha$。若已有 $\lambda_Y\le3/2$，可直接用 $s_n$。

有 C 时两者直接恒等，见[单边判据的反向](bound.md#必要性与反向代价)。以下假设 (3) 右边。首先，**每个** $Y$ 都有 $b(Y)\ne0$。否则由[径向检验 (2)](sector.md)，该 $Y$ 的分母至多为 $C s_n^{2\lambda_Y(3/2-\beta)}$。而 $\|e^{(1-s)P_Y}v_Y\|\ge1$，滑动幂给
$$
                   \mathcal D_Y(s)\ge c s^{\lambda_Y-\alpha}.
$$
故 $M_n$ 至少按严格正的指数增长，矛盾。所列两种替代参数同理。现在由连续性和紧性知 $|b|$ 一致离零，$B_Y(s_n^{\lambda_Y})$ 与 $b(Y)$ 的比一致趋一，全部充分大的 $M_n$ 有限。增大 $n_0$ 无妨。

## 坏尺度的代价

任取 $0<\kappa<(1-\beta)/2$。令
$$
             R_n=\max_{n_0\le j\le n} 2^{-2p\kappa(n-j)}M_j,
         \qquad \sum_{n=n_0}^N R_n
                 \le\frac1{1-2^{-2p\kappa}}\sum_{n=n_0}^N M_n .      \tag{4}
$$
对固定有限 $D>0$，若 $R_n\le D$，则对**任何** $Y$，
$$
      \sup_{s_n\le u\le1/2}(s_n/u)^\kappa L_Y(u)\le C(D).
$$
在二幂点这是 $\mathcal D_Y\asymp L_Y^2$ 与 $B$ 有界，中间参数用单边判据稿的单调性与定倍比较，有限初段用[指数矩 (3)](tube.md)。

假如有一条非固定切线 $X$，固定这一条。在所有 $R_n\le D$ 的项上取 $Y_n=X_{[1/l_{s_n}]}$ 检验。若此类项无限，由上述一致上盖可在实现下极限的一列上用[单边判据 (2)](bound.md)、弱下半连续和 (2)，得到
$$
           \liminf_{\substack{n\to\infty\\R_n\le D}} M_n
                      \ge (1+\Delta_X)^p>1.                        \tag{5}
$$
右端与 $D$ 无关，这是先取 (1) 的作用。设 $1<c_0<(1+\Delta_X)^p$。对每个固定 $D$，充分晚的项要么 $M_n\ge c_0$，要么 $R_n>D$。用 (4) 计数，即
$$
     \frac1N\sum_{n=n_0}^N M_n
          \ge c_0\left[1-o_D(1)-
             \frac{\sum_{n=n_0}^N M_n}{N D(1-2^{-2p\kappa})}\right].
$$
先令 $N$ 趋于无穷，再送 $D$ 趋于无穷，得下极限至少为 $c_0$，矛盾。故每条实际切线都固定，按[闭合标准](../HANDOFF.md#闭合标准)给 C。证明还给出，若无零幅度而平均有限，则其下极限至少为 $\sup_X(1+\Delta_X)^p$。

本页排除的是用少数巨大峰值遮住一段不受控的输运历史。仍未给出真实模型中 (3) 的平均上盖。

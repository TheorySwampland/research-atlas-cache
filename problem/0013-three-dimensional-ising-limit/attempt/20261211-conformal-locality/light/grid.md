# 消去真空的算子在整条带上的平方和

固定一枚实际磁切线。用 07 [方片谱隙 (7)][gap]、[分离表及壁臂比较 (3)][wall]、[真面纤维矩阵 (2)][matrix]、[带缓冲条件核 (2)][kernel]、[单侧能带界 (2)][local]及所列候选前提。真面为 $L^2(\pi)$，$D$ 表物理时间能量，$\mathcal E(z)=\|\sqrt D z\|^2$。令 $P_R$ 为给出零时面上原点半宽 $R$ 方片**以外**全部记录的投影，$D_R=1-P_R$。$\Omega=1$。本页放开[两带探测器](../horizon/detector.md)的输出能带，用到的额外前提是 07 方片谱隙。

## 条件到远处的算子界

对真面半宽 $r$ 方片内的有界局域算子 $A$，有
$$
 \boxed{\quad
        \|A P_R\|\le C\|A\Omega\|+ C(r/R)^p\|A\|,
                     \qquad R\ge 16r ,
       \quad}                                                       \tag{1}
$$
这里 $p>1$ 为严格壁臂幂。开方片可容许微小加厚或内缩，固定比例的常数相应改变。$A$ 不必保能量域。

把半宽 $2r$ 的内片标为 $u$，到 $4r$ 的缓冲标为 $m$，余部为 $v$，其中到 $R/2$ 的一层记为 $v_0$。用参考测度
$$
     dB=\pi(dm)\nu_m(du)\rho_m(dv),\qquad
      \nu_m=\pi(du\mid m),\quad \rho_m=\pi(dv\mid m).
$$
从真实二次空间到参考空间乘
$$
          \theta=\sqrt{\frac{d\pi(du\mid m,v)}{d\nu_m}},\qquad
          \theta_0=\sqrt{\frac{d\pi(du\mid m,v_0)}{d\nu_m}} .
$$
这里实际换空间只乘 $\theta$。两核及其倒数有共同上盖。已给 $m,v_0$ 时，内片与 $R/2$ 以外的条件比较中间有完整钉扎面，按 07 [第一种分隔估计][wall]有
$$
                   \|\theta-\theta_0\|_\infty\le C(r/R)^p.
$$
先对任意大有限截断作此比较，再送截断至无穷。所用条件核的连续传递同 07 [两面核][kernel]，只需单面版本。普通体臂只给小于一次的幂，此处必须使用完整中间面的条件。

在 $B$ 上 $A$ 为逐 $m$ 作用在 $u$ 上的 $A_m$，见[纤维矩阵][matrix]。取任一只读 $R$ 外的 $c$。于是
$$
 \begin{aligned}
  \|Ac\| &\le \|c A_m\theta_0\|_{L^2(B)}
                   +C(r/R)^p\|A\|\|c\|,\\
  \|A_m\theta_0\|_{L^2(B)}
          &\le \|A\Omega\|+C(r/R)^p\|A\|.
 \end{aligned}
$$
$A_m\theta_0$ 只读 $u,m,v_0$。先对 $u$ 积分，余下 $(m,v_0)$ 与 $c$ 所用记录的联合密度对乘积有固定上盖，因为 $B$ 在 $(m,v)$ 上就是真实边际，而 $R/2$ 内与 $R$ 外有固定比例正距。故首行第一项至多 $C\|c\|\|A_m\theta_0\|_{L^2(B)}$，得 (1)。没有将整个 $v$ 上的条件密度换成独立乘积。

## 完整输出

设 $L$ 有界，$L\Omega=0$，有半宽 $r\ge1$ 的局域算子 $L^{(r)}$ 使
$$
       \|L\|\le C_0,\qquad \|L-L^{(r)}\|\le C_0 r^{-k},
                   \qquad k>p/(p-1).
$$
平移副本写成 $L_i$，中心 $x_i$ 满足每一半宽 $R\ge1$ 方片内至多 $C_1 R$ 枚。对任意 $z$ 有
$$
 \boxed{\qquad
            \sum_i\|L_i z\|^2\le C C_0^2 C_1\mathcal E(z).
        \qquad}                                                     \tag{2}
$$
不同 $i$ 可以使用不同的 $L$，只须上界统一。中心可换为具有同一增长上盖的测度，如固定宽度带内的面积。此处**不含整张二维网格**，后面单列其阈值。

取 $r=R^\lambda$，$1/k<\lambda<1-1/p$，对 $L^{(r)}$ 使用 (1)，并用 $\|L^{(r)}\Omega\|\le C_0r^{-k}$，得
$$
            \|LP_R\|\le C C_0 R^{-\alpha},
                  \qquad \alpha=\min(\lambda k,(1-\lambda)p)>1 .
                                                                    \tag{3}
$$
小 $R$ 增常数即可。由嵌套及 (3)，在算子范数有
$$
          L=L D_1+\sum_{j\ge0} L P_{2^j} D_{2^{j+1}} .              \tag{4}
$$
每个中心平移同样的分解。按 07 方片谱隙，$D_{i,R}$ 表移动后的删片误差，
$$
     \sum_i\|D_{i,R}z\|^2
        \le C R\sum_i\int_{|x-x_i|_\infty<R}|D_x z|^2\,d\mu
        \le C C_1 R^2\mathcal E(z).
$$
$D_x$ 在积分内表示真面梯度。由 (4) 用二次和的三角不等式，花费的级数为 $1+\sum 2^{(1-\alpha)j}$，得 (2)。同理对共同能量有界的向量，(4) 中 $2^j\ge R$ 的尾按整列的二次范数只花 $O(R^{1-\alpha})$。

若中心增长改为 $C_1 R^d$，上证须将 $\alpha>1$ 改为 $\alpha>(1+d)/2$。特别即使局域逼近误差任意幂小，$p>1$ 也不足以由此给 $d=2$ 的结论。撤回早期短讯中的整平面说法，包括只在右边加普通范数的版本。

## 在有界局域元上作强星逼近

给定一组 $L$，有共同的 (2) 条件。对 $E_H=\mathbf1_{D\le H}$，若 $\|E_H L\|\to0$，则
$$
             \sum_i\|E_H L_i z\|^2=o(1)\,\mathcal E(z).             \tag{5}
$$
确实先固定大 $R$ 去掉 (4) 的尾，余下有限项各用 $\|E_H L\|$。这里 $H$ 在极限前固定。若 $i$ 各自取不同算子，使用相应的上确界。若一阶时间对易子也有共同的 (2) 条件且 $\mathcal E(Dz)$ 有界，由
$$
     \sum_i\|D L_i z\|^2
        \le 2\sum_i\big(\|[D,L_i]z\|^2+\|L_i Dz\|^2\big)
        \le C\big(\mathcal E(z)+\mathcal E(Dz)\big)
$$
可再去掉输出投影。

特别取一枚有界元 $C$，局域在某楔内部的一枚固定紧菱形，用[模积分 (5)](../horizon/detector.md)作 $L_C$。它消去真空，局域逼近误差为 $O(\|C\|\exp(-c r^\lambda))$，$2/3<\lambda<1$。在相同固定支撑内，$C$ 有界强星趋零时，$\|E_H L_C\|\to0$，先截快度至固定紧段，取伴随用 07 [单侧能带界 (2)][local]，再去快度截断。允许跨切线的共同支撑提升，要求 $C\Omega,C^*\Omega$ 强趋零。先在 $C$ 上作固定小平移磨光时，时间导数也满足 (2) 的假设，因实推进只付快度指数。此时允许在 (5) 上去掉输出能带。一般 $C$ 的 (5) 不自动给全部输出。

[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[wall]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md#两种分隔估计
[matrix]: ../../20261211-ising-c4-07-radial-comparison/massless/transfer.md#纤维算子和真空分离
[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md#缓冲中的两种条件核
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md

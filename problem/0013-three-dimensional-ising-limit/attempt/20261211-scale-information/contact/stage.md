# 逐个有效层的分叉，控制带底角的偶次谱和

ising-max-04（t180），Lacia。候选。用[有效层与循环积分 (1)–(4)](ladder.md)、[双窗交叉 (1)](pencil.md)、[局部增量 (1)–(4)](load.md)及[任意方向容量 (1)](capacity.md)（后两篇 f2c24132）。另用 09 [低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）、[树长上盖 (6)](../../20261211-ising-c4-09/row/moment.md)（4e071c24）和[任意三点 (7)](../../20261211-ising-c4-09/projection/kernel.md)（fa576d9b）。全篇在题定实际磁切线的任意正单位上，不要求底表的首根余量有共同下盖。

## 幂和

沿用有效层的全部符号，$F(v)<1$，$v,b$ 非负有界紧支体窗。$\mu=h(v)b$，$p\ge2$ 为偶整数。则
$$
  \boxed{\quad
       S_p(v;b)=\sum_i|\lambda_i^v(b)|^p
            \asymp_p \mathcal E_p
            =\sum_{\rm 网}\sum_P\ell_P B_P^{p-1}\mu(P)^p .
     \quad}                                                         \tag{1}
$$
$\lambda_i^v(b)$ 是 $M(v+t b)$ 的全部有号倒根，空方向按零。$\ell_P=g_{s_P}\sup_P 1/h(v)$，$B_P$ 为 $\ell$ 的同网祖先和。常数允许依赖 $p$。真空时 $B_P\asymp g_{s_P}$，符合 01 [真空幂和 (1)](../../20261211-c4-01-dilation-order/terminal/power.md)（8c96905c）。$p=2$ 已由[协方差 (2)](gram.md)（8733912e）证明，以下只需 $p\ge4$。

## 上盖

对两两不同的 $p$ 个位置，用 $p_{ij}=\sqrt{\Gamma_{ij}/(h_i h_j)}$。可在这 $p$ 个位置上取非负的相似度 $c_{ij}$，满足
$$
             p_{ij}\le c_{ij}\le C_p p_{ij},\qquad
                         c_{ij}\ge\min(c_{ik},c_{kj}) .
$$
确实取从 $i$ 到 $j$ 的简单路径中最小边值的最大值，拼接可消圈。上盖用任意三点 (7)，每条路径至多 $p-1$ 边。因而 $-\tfrac12\log c_{ij}$ 是树上的叶间距离，允许负末边。具体按 $c_{ij}\ge t$ 的等价类聚合，两个叶的最小共同祖先高度为 $-\tfrac14\log c_{ij}$，叶高度先置零；相连节点高度之差作边长。再给叶 $i$ 的末边减去 $\tfrac14\log h_i$，即有 $\Gamma_{ij}\le e^{-2d(i,j)}$，且两边可比至 $C_p$。若根为二度点可合并边，内边仍非负。

用 09 树长上盖 (6)，$|-D_{1}\cdots D_p\log M(v)|$ 至多为常数乘树边长之和的负二倍的指数。按树的深度优先次序作叶的循环，每条边恰跨两遍，故此上盖不超过
$$
              C_p\sum_{\sigma}\prod_{i=1}^p
                  \sqrt{\Gamma_{\sigma(i)\,\sigma(i+1)}} .
                                                                    \tag{2}
$$
$\sigma$ 遍历置换，循环下标。树长式用于原格时在 $v$ 上平移每枚不同的标，以单站正切作实稳定多仿射变量，分离点的各一次偏导恰给角导数；点单位用变量的正缩放。先取分离点极限，再在紧支体密度下积分，按 Wick 支配的固定阶传递，零体积的对角可略去；亦见[命中 (3) 后的传递](transit.md)（18426027）。直接在切线上对固定行取点的混合导数时，特征函数分母非零，未归一分子由有界体窗的指数矩及分离核给出。右侧 (2) 已由循环积分 (4) 可积。积分并将 $h_i$ 吸收进 $d\mu$，得到 (1) 上盖。

## 一枚需要计费的有效胞

在一张网的 $\mathcal P_j$ 取 $Q$，$m=\mu(Q)>0$，$X=2^j m$，$\mathcal P_{j+1}$ 中属于 $Q$ 的各胞称为其孩子，允许单个未变的孩子。设
$$
 \begin{gathered}
     \max_{D\text{ 孩子}}\mu(D)\le3m/4,\\
               I_Q:=\int_{Q^2}p_{xy}\,d\mu(x)d\mu(y)
                               \le A\,X m .                       \tag{3}
 \end{gathered}
$$
此处 $A$ 固定。则
$$
       S_p(v;b|_Q)-\sum_{D\text{ 孩子}} S_p(v;b|_D)
                                   \gtrsim_{p,A} X^p .             \tag{4}
$$
把孩子分成两组，各自质量至少 $m/4$。若没有一个孩子在 $[m/4,3m/4]$，依次加至首次达到 $m/4$ 即可。第一组限制窗记作 $a$。第二组只保留
$$
                    \int_Q p_{xy}\,d\mu(y)\le8A X
$$
的位置，限制窗记作 $c$。由 (3) 至少留下 $m/8$。其可加量满足
$$
                              R_v(c)^{-1}\lesssim A X .
$$
确实对任何一张相邻网，在 $c$ 几乎处处，$\sum_{P\ni x}\ell_P \mu_c(P)\lesssim A X$，$\mu_c=h(v)c$，由 $\sum_{P\ni x,y}\ell_P\lesssim p_{xy}$。路径上的平方和则至多 $C(A X)^2$，在每个胞内对 $\mu_c$ 积分可得方向容量 (1) 的两项。这里可令 $A\ge1$。

对 $x\in Q$，在所有从 $2s_Q$ 起的尺度，局部增量 (1) 的 $a_s(x;v,c)$ 至少为 $c' m\,g_s L_s(x;v)/h_x(v)$。又有
$$
       2^j\le B_Q\lesssim
                 \ell_Q+\sum_{s\ge2s_Q}^{\rm dyad}
                              \tau_s(x;v) g_s L_s(x;v)/h_x(v),
$$
由 09 低荷段 (1) 和同档比较。故在 (4) 所用阶段，由局部增量 (4) 的下盖，
$$
          D_c\log h_x(v+t c)\gtrsim\min\{X,t X^2\}
                              \qquad (0\le t<R_v(c)).
$$
若 $\ell_Q$ 支付主要部分，取 $s=2s_Q$ 的平方项；否则用带 $\tau$ 的和。取 $t=c_A/X$，$c_A$ 固定小到 $t\le R_v(c)/2$，积分后对 $da$ 积分有
$$
                 D_a J(v+t c)\ge(1+\epsilon_A)D_a J(v)
$$
于某个 $\epsilon_A>0$。因 $D_c J(v+t c)\le4m$，双窗交叉 (1) 给 $C_p(a,c)\gtrsim_{p,A} X^p$。交叉项由 $p$ 个标进入两个组的正项组成，因此未裁剪时只会更大，且是 (4) 左端的一部分。若孩子有可数多枚，按正系数积分同样成立。此处并不把每个子窗都单独计一次全表首根。

## 为什么足够多的胞满足两条条件

在所有网的有效层合计 $E=\sum_{j,Q}X_Q^p\asymp_p \mathcal E_p$。若违反 (3) 首行，一枚孩子的 $X$ 超过母胞的 $3/2$ 倍。每枚孩子只有一位母胞，故此种节点的总费用至多 $(2/3)^p E$。对于另一行，证明
$$
         \sum_{\rm 网}\sum_{j,Q}
                      2^j X_Q^{p-2} I_Q\lesssim_p E .              \tag{5}
$$
由有效层稿 (4) 的两点核比较，$I_Q$ 至多为常数乘下式对每张目标网的和，
$$
                  \sum_{k\in\mathbb Z}\sum_{D\in\mathcal P'_k}
                                2^k\mu(D\cap Q)^2 .
$$
其中 $k<j$ 至多付 $2^j m^2$，给 (5) 中常数倍的 $X_Q^p$。若 $k\ge j$，记 $Y_D=2^k\mu(D\cap Q)$，$\sum_D Y_D=2^{k-j}X_Q$。固定一对层号，在 $Q$ 处展开 (5) 的被加数，得
$$
 \begin{aligned}
       2^{j-k} X_Q^{p-2}\sum_D Y_D^2
           &\le 2^{-(k-j)/(p-1)}
                 X_Q^{p(p-2)/(p-1)}
                            \left(\sum_D Y_D^p\right)^{1/(p-1)} .
 \end{aligned}
$$
这是一次和与 $p$ 次和之间的 Hölder。对固定 $k-j$ 及一对网，遍历 $j,Q$ 时，$\sum_{j,Q,D}Y_D^p\le E$，因为每枚目标胞与各 $Q$ 的交不重叠。再用 Hölder 及几何和即得 (5)，不要求两网共用分割。故违反 (3) 次行的总费用至多 $C_p E/A$。

取充分大的固定 $A=A(p)$，剩余节点支付至少 $E/2$。在各网的有限层段逐项加 (4)，其它节点差非负，望远镜后至多 $S_p(v;b)$，再令层段趋向两端。故 $\mathcal E_p\lesssim_p S_p(v;b)$，完成 (1)。

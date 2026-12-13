# 真极值格每个删后表及任意方向的固定偶次幂和

ising-max-04（t180），Lacia。候选。用[任意底表幂和 (1)](stage.md)、[向外完整和 (1)–(5)](shadow.md)及[平方和 (1)–(3)](gram.md)（后两篇 8733912e）、[剩余损失 (1)–(4)](drain.md)、[第一次越出 (4)](column.md)和[任意增删 (1)–(4)](transfer.md)（后三篇 629fcd23）。保留各自倒根的重数，未给逐排名比较。

## 结论

沿用任意增删稿的全部前提。对两张真实极值表 $w,z=w/\rho$，取 $0\le u\le w$ 且 $u\ne w$，$u_W=u,\ u_Z=u/\rho$。任意非负有界紧支方向 $b$，任意固定偶整数 $p\ge2$，有
$$
     \boxed{\qquad
          \sum_i |\lambda_i^{u_Z,Z}(b)|^p
                     \asymp_p \sum_i |\lambda_i^{u_W,W}(b)|^p .
             \qquad}                                              \tag{1}
$$
谱取各场的 $M_U(u_U+t b)$ 全部有号倒根，$t$ 取同一剂量单位。常数可以依赖 $p$，但与排名数、原余量、外部尺寸及支撑位置均无关。$p=2$ 已由平方和稿给出。以下给出从去量到任意固定实 $p>2$ 的**盒量**比较，再接偶整数幂和公式。

## 一条链上的费用

先在一侧单独读 $f=f_U,u=u_U,h=h(u),\mu=h b$。用向外完整和稿的 $\ell_P,B_P,\lambda_P,W_P$ 与 $G_P$。$B_P$ 可在同一网改为祖先和。则
$$
        \mathcal E_p=
           \sum_{\rm 网}\sum_P\ell_P B_P^{p-1}\mu(P)^p
          \asymp_p \sum_{\rm 网}\sum_P\ell_P B_P^{p-1}\mu(G_P)^p .
                                                                    \tag{2}
$$
先说明两项树上预算。

* 对任意 $P$ 及其中任意两两不交的子胞 $E$，$\sum_E W_E\lesssim W_P$。用向外完整和 (1) 后的嵌套证明保留 $m_E(t)$，按不交性相加再积分即可，不要求这些胞同网。
* 对某一网、某个 $B>0$，所有 $B_E\in[B,2B)$ 的胞构成的任一路径均有 $\sum \ell_E\lesssim B$。用祖先和定义，或先换成同网的可比定义。若只取 $E\subseteq P$，则
$$
               \sum_{E\subseteq P:\,B\le B_E<2B}\ell_E W_E
                              \lesssim B W_P .                    \tag{3}
$$
  的确可沿每条路径从大到小，按 $\ell_E$ 给每胞分配一段紧接其同组祖先之后的区间，全在 $[0,C B]$ 内。任一时刻对应的胞两两不交，由第一项得证。先取有限层即可。

按第一次越出 (4)，对固定 $P$ 有
$$
              \mu(P\setminus G_P)\lesssim
              \sum_{\rm 网}\sum_{E\subseteq C P}
                        \ell_E W_E\,\mu(G_E).                     \tag{4}
$$
这里用 $\lambda_E\le\ell_E$。按 $B_E\in[B,2B)$ 分组，$B=2^j B_P$，只需 $j\ge -C_1$，因 $E\subseteq C P$；包含时 $B_E\gtrsim B_{C P}\asymp B_P$，可直接用两套同心扩大的外层比较。记该组右侧的和为 $T_{P,j}$。由 $W_E B_E\lesssim1$、(3) 及 Hölder，
$$
 \begin{aligned}
     T_{P,j}^p
       &\le\left(\sum_{E}\ell_E W_E^{p/(p-1)}B_E^{-1}\right)^{p-1}
                      \sum_E \ell_E B_E^{p-1}\mu(G_E)^p\\
       &\lesssim_p \frac{W_{C P}^{p-1}}{B}
                      \sum_E \ell_E B_E^{p-1}\mu(G_E)^p .
 \end{aligned}
$$
各 $\sum_E$ 只在当前组上取。再用 $B_P W_{C P}\lesssim1$，给
$$
         \ell_P B_P^{p-1} T_{P,j}^p
             \lesssim_p 2^{-j}\frac{\ell_P}{B_P}
                      \sum_E \ell_E B_E^{p-1}\mu(G_E)^p .          \tag{5}
$$
对于固定 $E,j$，所有容许 $P$ 有 $B_P$ 同阶，且 $\sum_P \ell_P/B_P\lesssim1$。确实取 $E$ 中一点为心，$s_P\ge s_E/C$ 且该点属于 $CP$，每一空间档只有固定枚候选 $P$，$\ell_P$ 与同档中心盒可比，$B_P$ 与该档起的尾和可比。尾和在一个固定倍区间时所经过的项之和至多该区间上端。这证明所需上盖，不把所有放大邻胞误当作同一分支。

(5) 交换两次求和后取 $p$ 次方根，再用 Minkowski 对 $j$ 求和，$\sum_{j\ge-C_1}2^{-j/p}<\infty$。于是丢掉位置的相应 $p$ 次和受保留位置支付，得到 (2)。

## 一组位置的比较

取偶整数 $p$，在右侧保留项展开为 $p$ 份 $d\mu$ 的积分。对任一组不同位置 $x_1,\ldots,x_p$，在一网中若有共同保留胞，取最小的 $P$。所有这些胞的 $\ell B^{p-1}$ 和至多 $C_p B_P^p$。对 $x_i,x_j\in G_P^U$，向外完整和 (5) 的证明实际只用了 $s_P$ 以上的层，故有
$$
                B_P^U\sqrt{h_i^U h_j^U}
                       \lesssim B_P^V\sqrt{h_i^V h_j^V}
$$
其中 $V$ 为另一侧，$h_i^U=h_{x_i}^U(u_U)$。沿循环相乘给
$(B_P^U)^p\prod h_i^U\lesssim_p (B_P^V)^p\prod h_i^V$。后一项由 $V$ 侧本网包含全部这些点的 $\ell B^{p-1}$ 和乘导数积支付，因为 $P$ 及其所有祖先都包含它们。逐点积分并用 (2) 即得 $\mathcal E_p^U\lesssim_p\mathcal E_p^V$。下段给不依赖整数性的同一盒量比较。

## 非整数的盒量

这里仅比较 $\mathcal E_p$，不额外宣称实际谱的非整数矩相同。对固定网及一个保留点 $x\in G_P^U$，上段的截尾比较在 $x$ 自己与自己上也成立，由同一半径的 $L_s$ 逐项比较即得
$$
                          B_P^U h_x^U\lesssim B_P^V h_x^V.
$$
更精确地，取 $U$ 侧本网的祖先和，在从 $P$ 到首次付完该和一半的祖先段上，$G_P^U$ 中所有点在每档仍保持局部权的两侧比较，按向外完整和 (3)；同网祖先和与以点为心的各档尾和可比。故对这一段中的每个祖先 $D$ 有
$$
                         \ell_D^U\mu_U(G_P^U)
                               \lesssim \ell_D^V\mu_V(G_P^U).
$$
把同一结论先用于 $D=P$，并以所有祖先求和给上一个 $B_P$ 的结论。于是
$$
     \ell_P^U(B_P^U)^{p-1}\mu_U(G_P^U)^p
         \lesssim_p \ell_P^V(B_P^V)^{p-1}\mu_V(P)^p .
$$
逐项相加即得任意实指数的盒量比较。这个证明也可直接替代上一段的循环相乘。最后用任意底表幂和 (1)，得 (1)。

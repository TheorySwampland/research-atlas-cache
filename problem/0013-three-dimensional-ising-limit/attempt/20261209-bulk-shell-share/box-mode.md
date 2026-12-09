# 一次可以算出正份额的有限盒调温

此处检验另一条独立热规则。它在与原模型相同的自由盒产生正壳份额，而且可以算出相对体相真阈值的偏移。取 $m=1/R$，$L=MR$，$M\ge3$，$n=2L+1,\ N=n^3$。整数取整不改以下量级。设 $\lambda_k$ 为 $6\mathbf1-A_D$ 的本征值，其中 $k=(k_1,k_2,k_3)\in\{1,\ldots,n\}^3$，

$$
 \lambda_k=2\sum_{i=1}^3(1-\cos(\pi k_i/(n+1))),\qquad
 \lambda_1=6(1-\cos(\pi/(n+1))).
$$

下标 $1$ 单写时代表最低模 $(1,1,1)$。先定 $b=R^{-2}<1$，选尾强，再定最近邻耦合，

$$
 a=(1-b)(1+\lambda_1/m^2),\qquad
 \kappa=b/(12-\lambda_1),\qquad
 T=aK_D+\kappa(6\mathbf1+A_D).                                      \tag{15}
$$

这是[同一有限自由盒对作用 (1)](bulk.md)，只在高斯表示中加了自旋对角常数。温度条件是 $T$ 最大本征值等于一。为使这条有限盒规则可复现，对角约定也要固定。设 $v$ 是正的归一化主本征向量。三条正弦的乘积给 $v_i\le C/\sqrt N$ 于全盒，$v_i\ge c/\sqrt N$ 于 $Q_{2R}$，两界对 $M\ge3$ 一致。第二个界只在盒的内部使用。

## 同一批自旋的读数

对 $k\ne1$，写 $j_k=a m^2/(m^2+\lambda_k)+\kappa(12-\lambda_k)$。在 $v$ 的正交补上设高斯协方差 $C_\perp$ 的本征值为 $j_k/(1-j_k)$，在 $v$ 上为零。因

$$
 1-j_k=(\lambda_k-\lambda_1)
             \left(\frac{1-b}{m^2+\lambda_k}+\kappa\right),
$$

有 $0<j_k/(1-j_k)\le C(m^2+\lambda_1)/(\lambda_k-\lambda_1)$。每个归一化正弦模的分量至多 $C/\sqrt N$。又 $\lambda_k-\lambda_1\ge c(|k|^2-3)/(n+1)^2$，从而 $N^{-1}\sum_{k\ne1}(\lambda_k-\lambda_1)^{-1}\le C$，这是三维壳计数。因此 $(C_\perp)_{ii}\le C/R^2$，即使盒边距 $M$ 增大也成立。

用协方差 $T$ 作一次完整的高斯积分表示，给定场 $z$ 时各原自旋独立且均值为 $\tanh z_i$。令 $z=t v+\xi$、$W(u)=u^2/2-\log\cosh u$。求和自旋后的场律正比于

$$
        dt\,d\gamma_{C_\perp}(\xi)
        \exp\!\left[-\sum_i W(tv_i+\xi_i)\right],                  \tag{16}
$$

其中 $\gamma_{C_\perp}$ 是正交补上的中心高斯。主模的二次项恰好抵消。函数 $s\mapsto W(\sqrt s)$ 单调且凸，$\xi\perp v$，故 $\sum_i W(tv_i+\xi_i)\ge N W(|t|/\sqrt N)\ge c\min(t^4/N,t^2)$。反向在 $|t|\le2N^{1/4}$ 用 $W(u)\le C u^4$、$\sum v_i^4\le C/N$ 和 $\mathbb E_\gamma\sum\xi_i^4\le C N/R^4$。当 $M^3/R=o(1)$ 时，Jensen 给 (16) 的高斯平均权至少为正常数。因此归一化积分 $\asymp N^{1/4}$，$N^{1/4}\le |t|\le2N^{1/4}$ 的概率亦有固定下界。由此 $\mathbb E t^2\asymp\sqrt N$，每个固定 $k$ 有 $\mathbb E|t|^k\le C_k N^{k/4}$。积分 $t$ 后，$\xi$ 的边缘密度至多为 $C\,d\gamma_{C_\perp}$。

利用 $\tanh$ 的 Lipschitz 常数一及三阶余项，

$$
 \|\tanh(tv_i+\xi_i)-tv_i\|_2\le C(R^{-1}+N^{-3/4})=o(N^{-1/4}).
$$

于是中央不同点 $i,j$ 的原自旋二点为 $v_iv_j\,\mathbb E t^2+o(N^{-1/2})\asymp N^{-1/2}$。在同一站自旋平方仍为一。计数原壳端点，得到

$$
                 S_F\asymp M^{-3},\qquad I_F=1+O(M^{-3}),
                 \qquad S_F/I_F\asymp M^{-3}.                     \tag{17}
$$

全部量级常数可对 $3\le M=o(R^{1/3})$ 一致。固定 $M$ 确实给出与 $R$ 无关的正下界。这个计算使用了完整格林尾、盒的全部边界以及同一批原自旋。

## 这笔份额的热偏移

把 (15) 的 $(\kappa,a)$ 固定为形状，在无限格同时乘以逆温倍数 $s$，记真临界倍数为 $s_*$。行和判据和红外和则给

$$
 \frac{1}{6\kappa+a}\le s_* \le \frac{1+m^2g_3}{a},\qquad
 g_3=\int_{[-\pi,\pi]^3}\frac{dp}{(2\pi)^3\omega(p)}<\infty .     \tag{18}
$$

右界的常数在此有实际意义。在 $s<s_*$ 的无序态，$G(0,0)=1$ 等于无零模原子的谱积分。用 $1/[s{\cal E}(p)]\le(1+m^2/\omega(p))/(sa)$ 积分，再送 $s\uparrow s_*$。对无向键单计的作用，高斯支配中的耦合拉普拉斯正是 $\operatorname{diag}(\sum_vJ_{uv})-J$，所以此式分子的一没有额外因子。[红外界的归一与适用条件](https://arxiv.org/html/2309.05797v2#S3.SS3)

在 (17) 的范围，$\lambda_1/m^2\asymp M^{-2}$，$a-1=\lambda_1/m^2+O(R^{-2})$，$6\kappa=O(R^{-2})$。代入 (18) 得 $1-s_*\asymp M^{-2}>0$。因此这些有限盒耦合的无限格延拓严格处于有序相。沿 $M\to\infty,\ M^3/R\to0$ 加大边距，$S_F/I_F\asymp(1-s_*)^{3/2}$ 随热偏移一同趋零。主试验中的真阈值规定为 $s=s_*$。

在固定 $M$ 处，调后 $I_F=O(1)$。原最近邻临界内泡即使取同一自由盒也有 $I_P\ge c\sqrt{\log R}$。取 $s=\lfloor R^{1/3}\rfloor$，用 (14) 在 $d=0$ 时保留 $B_s-2b_hu_s$。原最近邻红外界及 MMS 给 $b_h\le C_M/R,\ u_s\le C s^2$，而原临界下界为 $B_s^2\ge c\log s$。故恢复内盒一项就使 $\log(I_P/I_F)\ge \frac12\log\log R-O_M(1)$。若再取全高斯反设，由 (7)、(14) 有 $S_P/I_P\le(1+o(1))(B_{2R}-B_R)/B_R$。此时 (17) 的**实际内外对数响应差**至少为 $\log[B_R/(B_{2R}-B_R)]-O_M(1)$，沿整列发散。这个代价已经扣除了内外共同的振幅。[原泡的定量发散，Duminil-Copin–Panis 注 1.9](https://arxiv.org/html/2404.05700v2#S1.SS2.SSSx3) · [同盒边界与热损失 (14)](shell.md)

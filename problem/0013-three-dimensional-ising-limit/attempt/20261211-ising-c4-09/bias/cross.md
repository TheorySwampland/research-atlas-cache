# 跨层协方差的增减与整段历史

本端 ising-c4-09，Lacia。采用[配对终端](pair.md)的有限表和符号。先不取原格极限。令 $d_i^X=C_t(\sigma_i,H_X),d_i^Y=C_t(\sigma_i,H_Y),d_i=d_i^X+d_i^Y$，在 $d_i>0$ 处写 $u_i=d_i^X/d_i$。所有确定站的项取零。

## 精确的收支

写 $A=C_t(H_X,H_Y)$，记

$$
 \begin{aligned}
   a(t)&=e^t EA/v_0,\\
   L&=\sum_i w_i d_i u_i(1-u_i)-A,\\
   B_{ij}&=\frac{d_i^2d_j^2}{d_i^2+d_j^2}(u_i-u_j)^2,
                        \qquad i\in X,\ j=\bar i\in Y .
 \end{aligned}
$$

有如下恒等式及界，

$$
 \boxed{\begin{split}
    a'(t)&=\frac{e^t}{v_0} E\left[\sum_{i\sim j}\lambda_{ij} B_{ij}-L\right],
        \qquad 0\le L\le A,\qquad 0\le a(t)\le1/4,\\
    \lim_{t\to\infty}a(t)&=P_{\rm pair}/4 .
 \end{split}}                                                      \tag{1}
$$

第一行微分式按几乎处处理解。确实在观测下，$A$ 的漂移为 $-(d^X)^\mathsf T Qd^Y$。对配平方向有 $r_{ij}^\mathsf T d^X=-r_{ij}^\mathsf T d^Y$，平方恰为 $B_{ij}$。对角项给 $-\sum w_i d_i u_i(1-u_i)$。借[倒数稿的 Schur 界](inverse.md#矩阵单调性)，$D=\operatorname{diag}(d_i/w_i)$ 满足 $C_t D^+ C_t\preceq C_t$，于是

$$
   L=\operatorname{Var}_t H_X-\sum_i w_i d_i u_i^2\ge0 .
$$

又 $\sum_{i\in X} w_i d_i(1-u_i)=\sum_{j\in Y} w_j d_j u_j=A$，故 $L\le A$。$A\le v/4$ 由 Cauchy 和正关联。特别 $e^t a(t)$ 非减。上式不能据此说 $a(t)$ 非减。

## 去掉时间平均

[配对稿 (5)–(7)](pair.md)给后验随时间平均的聚点与末端的有界鞅。记 $s_i=d_i/v$。对任意固定 $b>0$，还可仅对 $[T,T+b]$ 作时间平均。理由如下。

在该段上，(5) 的积分趋零，因为每个 $\eta(x)$ 在乘权律下是有界鞅，其全部括号期望有限。为排除 $v\to0$，需加强 (6) 的全时段上界。对 $Z=\log(W^2/v)\ge0$，按同一鞅换测度，其漂移为 $1-\tfrac12\|\gamma-m_{\rm spin}\|_Q^2$，括号速率为该范数平方。由 (6) 后的小方差论证，存在只依赖有限表的 $c>0,C<\infty$，使

$$
        \|\gamma-m_{\rm spin}\|_Q^2\ge c e^Z-C .
$$

因此 $e^{Z/2}$ 的漂移至多为 $e^{Z/2}(1/2-\|\gamma-m_{\rm spin}\|_Q^2/8)\le C_1-e^{Z/2}$。乘 $e^t$ 后先在有限区间局部化，再由 Fatou 得 $\sup_{t\ge0}\widehat E e^{Z/2}<\infty$。这给所需的紧性。由同一支撑证明，此段上 $a(t)$ 的平均趋于 $P_{\rm pair}/4$，并且比例仍由 $s_i$ 二次矩的唯一极限决定。

对 $s\in[0,b]$，(1) 的第一行给出 $a(T+s)\ge e^{-b}a(T)$ 及 $a(T-s)\le e^b a(T)$。分别在两侧取平均，先送 $T\to\infty$ 再送 $b\downarrow0$ 得 (1) 末行。

## 只读相对耗散

若某一有限时刻 $t_0$ 有 $a(t_0)>0$，则所有更晚的时刻也严格正。记

$$
       \mathcal D(t)=\frac{E[L-\sum\lambda_{ij}B_{ij}]}{EA}.
$$

由 (1) 直接得到

$$
   \boxed{\quad
      P_{\rm pair}=4a(t_0)\exp\left(-\lim_{T\to\infty}
                      \int_{t_0}^T\mathcal D(t)\,dt\right).
        \quad}                                                      \tag{2}
$$

允许积分趋正无穷。对独立两层可以在正式计时前只做一小段配平观测。该段内 (1) 中没有 $e^t$ 因子和 $L$ 项，应以 $a=EA/v_0$ 计，$e^t C_t(H,U)$ 的鞅也换为 $C_t(H,U)$。只要存在一对且开始时在该对启用正强度，$u_i=1,u_j=0$，于是该段结束时 $a>0$。

## 关于实际临界自由态的结论

以下条件推导使用 10 端[同权叶与历史式 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/clock/scale.md)的构造和其中 t13s 分支上界。两层原格胞场分别为 $u_R\sigma,u_S\tau$，$S=kR$。取 $U_*=2\max(u_R,u_S)$，在每个细格胞各引入一枚观测叶 $x_i,y_i$。给定真实自旋后所有叶独立，均值各为该层格胞场密度除以 $U_*$。两叶权均取 $w_i=U_*/S^3$，以它们作为配对稿的初始表，$H$ 是两层叶的总和窗，单位盒 $[0,1)^3$。初始 $v_0\asymp1$，两层独立。

对任一上述控制，含可选的有限配平预段，有

$$
    \boxed{\quad
      P_{\rm pair}(R,k)\le C_\delta\exp\left[
       -c_\delta\int_1^R
       \mathbf1_{\{d(\mu_r,\mu_{kr})\ge\delta\}}\,\frac{dr}{r}
                                  \right] .\quad}                    \tag{3}
$$

说明与已知历史界的衔接。配对稿 (1) 在终端支撑上给全部 $U$ 的精确表示

$$
    \frac{\operatorname{Cov}_0(H,U)}{v_0}
       =E_*\frac{U(z^+)-U(z^-)}{H(z^+)-H(z^-)}.
$$

这里 $E_*$ 对时间平均后验的任一聚点取期望，$z^\pm$ 为余下一站或一对分别取正负时的两个表项，分母是对应的 $2w_i$ 或 $4w_i$。确实两值概率在协方差比值中抵消，任一固定 $U$ 的 $\eta(U)$ 有界，故可取极限。

于是得到从负到正的非负流，每条有向边 $z^-\to z^+$ 取质量 $v_0$ 乘其聚点概率除以对应分母，入流减出流恰为 $H$ 乘原概率。以 $h=E H_+=E H_-$ 除此流，在有限无环图上从源到汇作路径分解，给出 $H_-/h$ 与 $H_+/h$ 两端的有序耦合。经过一次双站同翻的路径在该位置的两端仍同翻，各位置的费用可以相加。故 10 端的 $I_{R,k}=2h I_*(w)/v_0$ 至少为 $P_{\rm pair}/2$。由其历史式即得 (3)。这个推导不要求本端的速度或后验与 10 端的配平时钟相同。

由[原格历史稿末节](../../20261211-tangent-uniqueness/transport/mesh.md)，若 $k=2,3$ 各有一列 $R\to\infty$ 给出 $P_{\rm pair}(R,k)$ 的严格正下界，且存在一列 $R\to\infty$ 给 $\liminf_{k\to\infty}P_{\rm pair}(R,k)\ge R^{-o(1)}$，便足够得到 C。倍率与控制均可随比较改变。这两档下界还未证得。障碍是即使 $B_{ij}$ 的一处非零可给即时增长，当前补偿若把两站高度对齐，之后的 $B_{ij}$ 也可能趋零，不能由 (1) 直接选择始终抵消 $L$ 的有界控制。

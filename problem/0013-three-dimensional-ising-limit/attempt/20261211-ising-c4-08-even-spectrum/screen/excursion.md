# 逐条迹小量之后的一条非固定轨道

本端 ising-c2-08，Lacia。与 t17z 讨论时区分两种小量。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。用全部实际磁切线的紧集 $\mathcal K$、轴距一的二点单位和距离流 $\sigma_s$。以下为候选推导，采用 t16w [分离迹][trace]、[质量谱 (4)–(7)][mass]、02 [端点回归 (3)–(5)][return]、[小幂 (1)–(2)][weight]、[单磁范数 (1)][variance]、[平方积分 (1)–(3)][balance]、07 [固定点族的原格选择][select]及其上游。t17z [原格单元 (1)–(3)][cell]是可选的原格接口。

## 二分

记 $b_X(r)$ 为切线 $X$ 的分离迹二点，$b(X)=b_X(1)$，$\rho_{0,X}$ 为迹的标量质量测度，**不是**单磁质量测度。若完整 C 失败，下列至少一项成立。

1. 有一枚实际切线 $X$、固定 $c>0$ 和 $L_i\downarrow0$，使
$$
         \rho_{0,X}([cL_i,L_i/c])\ge c L_i .                         \tag{1}
$$
2. 有一枚非固定实际切线 $X$，两端 $p_\pm=\lim_{s\to\pm\infty}\sigma_s X$ 各自固定，磁维数 $d_-=d(p_-)\le d_+=d(p_+)$。有 $0<r_0<1$ 使
$$
 \boxed{\quad
   0<\int_0^\infty r^5 b_X(r)\,dr
      =\frac6\pi\int_0^\infty\frac{d\rho_{0,X}(M)}M<\infty,\qquad
   \sum_{j\in\mathbb Z}
    \left(2^{-j}\rho_{0,X}([2^j,2^{j+1}))\right)^{r_0/2}<\infty .
 \quad}                                                             \tag{2}
$$
而且在**同一条轨道**上，取[平方积分稿][balance]的 $e_X(z),E_X(z)$，$z$ 是磁预解的质量平方参数，
$$
 \boxed{\quad
    \int_0^\infty e_X(z)\frac{dz}{z}
        =d_+-d_-+\int_0^\infty E_X(z)\frac{dz}{z}>0 .
 \quad}                                                             \tag{3}
$$
两项积分分别绝对收敛，$E$ 积分严格正。物理解释见[迹的一阶响应 (1)–(4)](../residue/response.md)。$e_X(z)=j_X(z,z)/(8 N_X(z))$ 是归一单磁压力，$E$ 读零向迹在磁输入上的全部余项平方。没有把两端固定点假定为不同。

因此，假如只取得**每个固定 $X$ 各自**的 $r^6 b_X(r)\to0$，要继续排除的可以限为 (2)–(3)。该小量并不提供沿 $X$ 一致的速率。若已取得[原格单元][cell]在全部原格尺度的相应小量，则所有切线的 $b_X(1)$ 直接为零，无须这个二分。

## 低质量

由 $2\pi\int_r^\infty s b_X(s)\,ds=\frac12\int M^3 e^{-rM}d\rho_{0,X}(M)$，
$$
       4\pi r b_X(r)=\int M^4 e^{-rM}d\rho_{0,X}(M),
           \qquad \rho_{0,X}([0,L])\le C L .                         \tag{4}
$$
第一式乘 $r^4$ 以 Tonelli 积分即得 (2) 的常数，允许无穷。令 $L=1/r$，$r^6 b_X(r)$ 的积分中 $M<\epsilon L$ 的贡献至多 $C\epsilon^5$，$M>L/\epsilon$ 的贡献按二幂壳求和为 $O(e^{-1/(2\epsilon)})$。中间段权重在每个固定倍率下与 $1/L$ 可比。因此 (1) 对指定 $X$ 成立当且仅当 $\limsup_{r\to\infty}r^6 b_X(r)>0$。等价地，
$$
     r^6 b_X(r)\to0\quad\Longleftrightarrow\quad
                           \rho_{0,X}([0,L])=o(L)\quad(L\downarrow0).
$$
最后一步在 $[0,L]$ 上先去掉 $[0,\epsilon L]$，代价 $C\epsilon L$。这些结论都只用 (4)。

## 首次与末次访问

排除 (1)。有 $b(\sigma_s X)=e^{6s}b_X(e^s)\to0$ 于 $s\to+\infty$，对每个 $X$ 成立。由连续性和紧性，每条轨道前端趋近固定点集 $\mathcal F$。所有不变概率都支在 $\mathcal F$，只要对 $b$ 用支配收敛。若 C 失败，[原格选择][select]给出 $S=\mathcal K\setminus\mathcal F\ne\varnothing$。取[回归稿][return]选出的 $T=\sigma_1$ 不变测度 $\eta$，紧集 $D\subset S$ 满足 $0<\eta(D)<\infty$，每条 $S$ 中轨道至少有一次整数访问 $D$。把 $\eta$ 乘固定正常数，使 $\int_0^1(\sigma_t)_*\eta\,dt$ 为[小幂稿][weight]和[平方积分稿][balance]所用的 $m$。

每个 $X\in D$ 的未来整数访问有限。记 $A_+$ 为 $D$ 中再无未来访问的点，$A_-$ 为再无过去访问的点。$D\subset\bigcup_{n\ge0}T^{-n}A_+$，故 $\eta(A_+)>0$。由[端点平衡 (4)][return]，
$$
      (p_+)_*(\eta|_{A_+})=(p_-)_*(\eta|_{A_-}),
            \qquad 0<\eta(A_-)=\eta(A_+)<\infty .                    \tag{5}
$$
$A_-$ 中每一点两端的固定极限存在，因为两端皆有无穷长的无访问段，[回归稿][return]的深处逼近和短段直径适用。按最后访问时刻分割，首次到末次的映射是保测单射 $A_-\to A_+$。两边总质量相同，像是满测集。两端极限在整数移位下不变，故 $p_\pm$ 在 $A_-$ 上同分布。特别 $d_-\le d_+$ 的集有正测度，因为二者是有界同分布变量。此处无需断言所有轨道都有首次访问。

## 整条轴的绝对可积性

对任一 $F\ge0$，
$$
       \int_{A_-}\!\!\int_{\mathbb R} F(\sigma_s X)\,ds\,d\eta(X)
          \le\int_S F\,dm .                                        \tag{6}
$$
将实轴切成单位段，使用 $\{T^j A_-:j\in\mathbb Z\}$ 两两不交。取 $F=b^{r_0/2}$，由[小幂稿 (1)][weight]可选 $r_0\in(0,1)$，故几乎处处有 (2) 的有限积分，因 $b$ 有界，正性由非固定得到。且在 $2^{-j-1}\le r\le2^{-j}$ 上，(4) 给 $r^6 b_X(r)\ge c\,2^{-j}\rho_{0,X}([2^j,2^{j+1}))$，逐段积分 $r_0/2$ 次幂即得 (2) 的和。

再在 (6) 中取
$$
      F(X)=|e_X(1)|+E_X(1)+|\partial\delta_X(1)|,\qquad
                          \partial=z\,d/dz .
$$
由[平方积分 (1)–(2)][balance]可积。换元 $z=e^{-2s}$，故在 $A_-$ 上几乎处处有相应三项于 $dz/z$ 可积。[单磁范数 (1)][variance]给
$$
     E_X=e_X+\partial(\delta_X-2e_X),\qquad e_X^2\le E_X .
$$
于是 $\partial e_X$ 也绝对可积，且 $e_X$ 在两端有极限，只能均为零。由磁质量谱在端点的收敛及预解式的统一高带上盖，$\delta_X(0+)=d_+-1/2$，$\delta_X(+\infty)=d_--1/2$。直接对导数积分即得 (3)。若 $E_X$ 积分为零，则其连续性给全轴 $E_X=0$，按[平方积分稿的零值排除][balance]的单条论证该轨道固定，矛盾。由 (5) 在上述满测集选 $d_-\le d_+$ 的一枚即完成证明。

尚未排除 (1) 或 (2)–(3)。特别，(2) 的有限正谱质量不能用总量有限的不变概率代替。

[trace]: ../../20261211-conformal-locality/stress/trace.md
[mass]: ../../20261211-conformal-locality/choice/comparison/mass.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[balance]: ../../20261211-ising-c4-02-entropy/front/balance.md
[select]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[cell]: ../../20261212-ising-trace-ward/cell.md

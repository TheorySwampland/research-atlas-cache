# 原格真面的稀疏同心串

ising-04，Lacia。取 [题定原格](../../../problem.md)，$\Pi=\mathbb Z^2\times\{0\}$、$n=e_3$。只用无场无限体积自由态。输入为 03 端 [重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md#陈述)，t16v [镜奇投影 (1)–(3)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)、[固定偶极 (1)–(2)](../../20261211-tangent-uniqueness/field/dipole.md#固定偶极的极限) 和 [单端面响应](single.md) 所列同题候选。以下的串在原格上计算，可先固定整串再取远端。

## 对同一份面记录取两种期望

令 $\pi$ 为 $\Pi$ 上未标记的边际，$T_j=(\sigma_{jn}-\sigma_{-jn})/2$。对实数 $R\ge1$ 和有界紧支面窗 $f$ 沿用
$$
     g_R=\sqrt{G(\lfloor R\rfloor n)},\qquad
       Y_R(f)=g_R^{-1}\int_{\mathbb R^2}
                              f(u)\sigma_{(\lfloor Ru\rfloor,0)}\,d^2u .
$$
对任何非负、非零期望的有限站面读数 $V$，取
$$
       \pi_*(V)=\lim_{H\to\infty}
                    \frac{E[T_1 T_H V]}{E[T_1 T_H]},\qquad
       \Phi(V)=\log\frac{\pi_*(V)}{\pi(V)} .                         \tag{1}
$$
$H$ 为整数，$\Phi$ 在分子也正时使用。标记的存在由镜奇投影直接得到，因反射使两项等价于 $E[T_1\sigma_{Hn}V]$ 与 $E[T_1\sigma_{Hn}]$。在 $V$ 中只需保留翻号偶部。亦可先条件在给定整张面表 $\xi$ 的两侧，根据最近邻分隔、镜像同律和条件独立，
$$
           E[T_1T_H\mid\xi]=\tfrac12\Gamma_\xi(n,Hn).
$$
其中 $\Gamma_\xi$ 是上半空间条件协方差，整张面的分隔同 03 端重权稿的设置。有限 $H$ 下这正是该稿 $k=1$ 的权。由相容的有限边际有一份概率 $\pi_*$。对 $V=e^{Y_R(f)}$ 及其任意有限乘积，$\pi_*(V)$ 和 $\pi(V)$ 至少为一，因两律均翻号不变。

固定 $0<c_0<c_1$，设每个 $V_i$ 只读 $c_0R_i\le |z|_\infty\le c_1R_i$ 内的面站，且在两份律下均有正的有限期望。各 $V_i$ 非负，内容和大小不限。存在 $C,\gamma>0$，$R_1$ 和相邻倍率均充分大时有
$$
 \boxed{\quad
       \left|\Phi\left(\prod_{i=1}^N V_i\right)
                    -\sum_{i=1}^N\Phi(V_i)\right|
                  \le C\sum_{i=1}^{N-1}(R_i/R_{i+1})^\gamma .
        \quad}                                                      \tag{2}
$$
确实，在有限 $H$ 下分别用 03 端 [重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md#陈述) 的 $k=0,1$。将前 $i$ 项的乘积视为一份非负内读数，与下一项作相对比较，误差至多 $C(R_i/R_{i+1})^\gamma$。取 $H$ 充分大可保证该稿所需两端余量。误差小于半时，对数误差至多乘二，逐项相加再取 $H\to\infty$，得 (2)。格胞取整可固定放宽 $c_0,c_1$。前后任意有限站的非负读数如保持同一间距条件，也能作为首项或末项，按同一混合估计付费。若直接保留 $H$ 在相同两端余量下，(2) 对有限 $H$ 的版本也成立。这里没有用冲击强度的小量展开。

## 单枚环带的极限

若 $R\to\infty$ 沿一列给单位距离二点归一的切线 $X$，$f$ 是任一避开原点的有界紧支实面窗，则
$$
             \Phi(e^{Y_R(f)})\longrightarrow\log A_X^0(f).
                                                                    \tag{3}
$$
说明 $H\to\infty$ 及一格差分的次序。令 $V=e^{Y_R(f)}$，$H\gg R$。先在原点周围半径 $cR$ 的清洁盒上将 $T_1$ 换成盒壁条件代表 $L_R$。$c$ 足够小使盒避开面源，$\|L_R\|_\infty\le C g_R/R$ 由 [固定偶极的上盖](test.md#一格差分进入切线)。$L_R$ 取镜奇及翻号奇，$V$ 可换偶部。对 $L_R V$ 与 $L_R$ 同用 [镜奇磁行 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)，内半径 $C_f R$，外标为 $T_H$。把外标投到其半径 $H/4$ 的分离壳上，绝对值至多 $C g_H$。所得绝对误差至多
$$
         C_f(R/H)^{1+\gamma}\frac{g_H}{g_R}
                        \frac{g_R}{R}\,\pi(V)g_H
            = C_f(R/H)^\gamma\,\frac{g_H^2}{H}\,\pi(V).
$$
无 $V$ 的项去掉 $\pi(V)$。共同标准近端向量的系数正由 (1) 读出，因为 $L_R$ 和 $T_1$ 在所有这些外端配对相同。按镜奇稿 (3)，$E[T_1T_H]\asymp g_H^2/H$，得
$$
       \left|\frac{E[T_1T_H V]}{E[T_1T_H]}-\pi_*(V)\right|
                      \le C_f(R/H)^\gamma \,\pi(V).                 \tag{4}
$$
上式常数只须用面源支撑的内外半径。此处用全格真实面源，尚未去格。

固定大 $L$，令 $H=\lfloor LR\rfloor$。在近端先把 $T_1$ 改为 $T_j/j$，$j=\lfloor hR\rfloor$，$0<h<c/4$。按 [固定偶极 (4)](test.md#一格差分进入切线) 在固定盒外的误差至多 $C(g_R/R) h^\gamma$。远端投壳付 $C g_H$，故除以 $E[T_1T_H]$ 后期望误差至多 $C_L h^\gamma\,\pi(V)$。对 $V=1$ 同样做。现在先取固定分离的切线极限，指数尾与多面标碰撞按普通 Wick 控制。再送 $h\downarrow0$，有限远端归一响应的极限为 [单端式 (1)](single.md#读数) 在距离 $L$ 时先不送远端的比值，即以 $-K_X'(L)$ 除法向插入分子，再除 $M_X(f)$。零源分母的换元为
$$
                    R E[T_1 T_H]/g_R^2\to -K_X'(L)>0 .
$$
最后 $L\to\infty$，由 (4) 及 [单端读数 (2)](single.md#读数)，得 (3)。同一结论对任意整数 $H=H(R)$ 满足 $H/R\to\infty$ 的读数成立。

## 单项上盖和总费用

对固定有界紧支实 $f$ 避开原点，由 Wick 和单流删除，
$$
        |\Phi(e^{Y_R(f)})|\le \log E e^{Y_R(|f|)}
                                                   \le C_f .
$$
因此将 $V_i$ 取为同一模板在各环带的指数，(2) 直接给 $|\Phi(\prod V_i)|\le C'_f N$。对数上盖仅线性，下一页 [两倍率判据](lacunary.md) 说明若 C 失败则比较一次共同倍率前后的对数差也会达到线性，且可在本页误差总和有界时达到。

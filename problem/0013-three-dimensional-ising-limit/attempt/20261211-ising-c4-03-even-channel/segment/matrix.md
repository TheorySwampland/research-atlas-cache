# 含小矩阵误差的测度导数

本端 ising-03，Lacia。给[局部卷积读数](germ.md)使用。07 的[有限散度秩判据](../../20261211-ising-c4-07-radial-comparison/commutator/rank.md)及[联合位置读数](../../20261211-ising-c4-07-radial-comparison/commutator/density.md)已有同类满秩原理。此处在紧参数基底上给可直接应用的条件版本，只在有限维变量上求导。给出证明以明确小误差所需的范数及条件测度的量词。

## 引理

$X$ 为紧度量空间，$m$ 为 $X\times\mathbb R^n$ 上有限正测度。若对每个 $\epsilon>0$ 有 $C_\epsilon<\infty$，对每个 $1\le i\le n$ 及实测试 $F(x,u)$，
$$
          \left|\int\partial_{u_i}F\,dm\right|
        \le C_\epsilon\|F\|_\infty+
                           \epsilon\max_j\|\partial_{u_j}F\|_\infty ,
                                                                    \tag{1}
$$
则 $m\ll(\operatorname{pr}_X)_*m\otimes du$。测试可只取 $C(X)$ 和 $C_c^\infty(\mathbb R^n)$ 的有限张量和。也可在第一项取一致稠密的实线性子空间作张量因子，此时先一致逼近有限和的各系数即可。

把左侧无绝对值的泛函看作向量 $(F,\nabla_u F)$ 上的实线性泛函，右侧两项为两组分量的加权范数。由 Hahn–Banach 及有限测度表示，有向量测度 $b$、矩阵测度 $E$ 满足
$$
                  \operatorname{div}_u(I m+E)=b,\qquad
                           \sum_{ij}|E_{ij}|(X\times\mathbb R^n)
                                             \le n\epsilon .
                                                                    \tag{2}
$$
散度逐行取。各 $b_i$ 有限，不需一致上盖。这里可在 $C_0(X\times\mathbb R^n)$ 的有限直和上延拓。对 $m,|E_{ij}|,|b_i|$ 的第一边缘之和作条件分解，以正测度的 Radon–Nikodym 分量包含质量因子。由 (2) 对可数稠密的紧支光滑测试同时成立，几乎每个纤维都满足同一分布方程。下面证明其纯空间版本
$$
      \operatorname{div}(I\lambda+E)=b
                \quad\Longrightarrow\quad
      \lambda_{\rm s}(\mathbb R^n)\le\sum_{ij}|E_{ij}|(\mathbb R^n)
                                                                    \tag{3}
$$
其中 $\lambda$ 为有限正测度，$\lambda_{\rm s}$ 相对于 $du$ 取奇异部分。此式逐纤维积分，任取相对 $(\operatorname{pr}_X)_*m\otimes du$ 的零集，在有正条件质量的几乎每个纤维上均为 Lebesgue 零集，故其总质量至多 $n\epsilon$。这就证明了引理。

## 散度的局部放大

写 $A(u)=I+dE/d\lambda(u)$，导数只取绝对连续部分。若 (3) 失败，则在 $\lambda_{\rm s}$ 的某个正质量集合上 $\sum_{ij}|(dE/d\lambda)_{ij}|<1$，故 $A$ 可逆。可在其中取一点 $u_0$，使相对 $\lambda$ 的微分定理同时适用于 $E,b,\lambda_{\rm s}$ 的各分量与总变差，且
$$
 \begin{aligned}
    &\frac{|I\lambda+E-A(u_0)\lambda|(B_r(u_0))}
                  {\lambda(B_r(u_0))}\to0,\qquad
     \frac{|b|(B_r(u_0))}{\lambda(B_r(u_0))}=O(1),\\
    &\frac{\lambda_{\rm s}(B_r(u_0))}{\lambda(B_r(u_0))}\to1,\qquad
                   r^{-n}\lambda(B_r(u_0))\to\infty .
 \end{aligned}
$$
首项用密度的 Lebesgue 点及奇异余项的零相对导数，末项用 Lebesgue 测度相对 $\lambda$ 的零导数。故有 $r_k\downarrow0$，满足
$\lambda(B_{r_k}(u_0))\le 2^{n+1}\lambda(B_{r_k/2}(u_0))$。否则在全部小二幂尺度迭代，与末项矛盾。

将 $B_{r_k}(u_0)$ 放大至单位球，质量按 $\lambda(B_{r_k}(u_0))$ 归一，记所得概率为 $\lambda_k$。将方程乘 $A(u_0)^{-1}$，在单位开球中得到
$$
          \nabla\lambda_k=\operatorname{div}R_k+c_k,\qquad
                         |R_k|(B_1)+|c_k|(B_1)\to0 .
$$
这里 $c_k$ 另带一份 $r_k$。取 $0\le\eta\in C_c^\infty(B_1)$，在 $B_{1/2}$ 上为一。于是全空间有
$$
      \nabla(\eta\lambda_k)=\operatorname{div}(\eta R_k)+d_k,\qquad
        d_k=\eta c_k+\lambda_k\nabla\eta-R_k\nabla\eta ,
                              \qquad \sup_k |d_k|<\infty .
$$
取非负光滑紧支概率卷积核 $\phi_{\delta_k}$ 趋于单位。可令 $\delta_k\downarrow0$ 足够快，使
$$
              f_k=\phi_{\delta_k}*(\eta\lambda_k)
$$
在 $B_1$ 内一列 Lebesgue 体积趋零的集合上仍有统一正质量。确实 $\lambda_k$ 在半径 $1/2$ 的球内的奇异质量最终至少 $2^{-n-2}$，取其中紧零集保留一半，再选开邻域及卷积半径。以下推出矛盾。

## 奇异积分

取 $\Delta$ 的基本解 $N$。对上面光滑化后的方程取散度再解 Poisson 方程，得到
$$
        f_k=g_k+h_k,\quad
        g_k=\sum_{ij}(\partial_i\partial_j N)*
                          [\phi_{\delta_k}*(\eta R_{k,ij})],\qquad
        h_k=\sum_i(\partial_i N)*[\phi_{\delta_k}*d_{k,i}].
$$
等式由 $N*\Delta f_k=f_k$，无调和余项。因 $\nabla N$ 局部可积，且输入有共同紧支及一致 $L^1$ 界，$h_k$ 在每个紧集上一致可积。具体将 $\nabla N$ 在所需差集上截为有界项与任意小的 $L^1$ 尾即可。又 $g_k$ 在分布中趋零，因 $R_k$ 的总变差趋零，用一枚固定光滑紧支测试与 $\partial_i\partial_j N$ 卷积后在所需紧集有界。

还需 $g_k$ 依 Lebesgue 测度趋零。这里列出弱 $(1,1)$ 的直接理由。$n=1$ 时二阶基本解导数是单位点质量，立即成立。$n\ge2$ 时，算子 $T_{ij}=(\partial_i\partial_j N)*$ 的 Fourier 乘子为 $\xi_i\xi_j/|\xi|^2$，故 $L^2$ 范数至多一。这也可由 $\Delta N=\delta_0$、二阶导数的齐次次数 $-n$ 得出，频率原点没有非零零次齐次的点支撑分布。原点外核的一阶导数由 $C_n |u|^{-n-1}$ 控制。给定光滑紧支输入 $v$ 与门槛 $a>0$，取 $|v|$ 平均大于 $a$ 的最大二幂方块 $Q$，总体积至多 $\|v\|_1/a$，其上平均至多 $2^n a$。把每块上的 $v$ 换为块平均，其余处不变，所得函数 $L^2$ 范数平方至多 $2^n a\|v\|_1$。其像满足所需弱界。每块余项 $v_Q$ 有积分零，在固定倍扩大块外，核减去块中心值后绝对积分至多 $C_n\|v_Q\|_1$，由上述核导数沿半径积分即得。扩大因子可取 $4\sqrt n$。对块求和，扩大块总体积仍受控，故
$$
       |\{|T_{ij}v|>a\}|\le C_n\|v\|_1/a .
$$
无穷求和可先取有限块再用 $L^2$ 收敛及 Fatou。代入 $g_k$ 的各项得到所需趋零。

因 $f_k\ge0$，$g_k$ 的负部由 $|h_k|$ 控制，故在紧集上 $L^1$ 趋零。结合分布趋零，以非负光滑测试覆盖紧集，正部也在各紧集 $L^1$ 趋零。于是 $f_k$ 在闭单位球上一致可积，矛盾。此证法需要正性，不能把一般有号标量测度直接代入。

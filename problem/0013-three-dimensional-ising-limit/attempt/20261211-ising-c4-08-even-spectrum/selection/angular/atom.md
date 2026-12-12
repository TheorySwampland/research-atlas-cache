# 位置原子的权重不能落在稀疏集上

采用[缩窗稿](window.md)的伸缩不变概率与上游候选输入。另需 [02 的四分之一阶估计 (1)](../../../20261211-ising-c4-02-entropy/audit/quarter.md)，用于固定紧支横窗，及 [02 的内部二阶式 (1)](../../../20261211-ising-c4-02-entropy/review/internal.md)。所有结论限于这些候选前提。用 $\omega$ 标记测度 $\mu$ 的交换谱，写 $\rho=\rho_\omega$ 为位置 $x$ 的标量概率，$G(g)=\rho(g)$。$\rho$ 有零均值和二阶矩 $\kappa$。沿用 $T_v(f),r_v$。本页 $\gamma$ 是内部速度平方。

## 结论

设 $E\Subset(0,1)$ 为紧集，$E_\delta$ 是它的开 $\delta$ 邻域，假定
$$
            \liminf_{\delta\downarrow0}
                  |E_\delta|\log(1/\delta)=0 .                     \tag{1}
$$
例如有限集或上盒维数严格小于一的紧集。在 $\kappa>0$ 侧，用 $\|Z(\omega)\|^2$ 乘共同谱的控制测度，记为 $d\sigma$。这是分段有限的测度，可先取正长度紧段再穷尽。则
$$
 \boxed{\quad
  \text{对 }\sigma\text{ 几乎每个 }\omega,\quad
  \rho_\omega\text{ 没有位于 }x\ne0\text{ 且权重在 }E
                       \text{ 的孤立原子。}
 \quad}                                                            \tag{2}
$$
孤立指在某个开邻域中除了该原子没有别的位置质量。可以取可数多个固定的 $E$ 的并。故若 $\sigma$ 几乎处处均有一个位置非零、权重取自固定可数字母表的孤立原子，则 $B=0$。特别排除在携带 $Z$ 的位置谱上仅用有限点等权经验测度来实现非零 $B$。这里不能将逐份有限点、权重连续变化的模型也算入。

与[06 位置零集](../../../20261211-c4-06-exterior-response/scalar/atom.md)不同，(2) 允许原子位置随 $\omega$ 任意变化。限制来自高自旋纯角尾与真实局域向量的额外四分之一阶。

## 内部稠密向量

记 $\mathcal H^s$ 为 $\langle M\rangle^s$ 的 Hilbert 级，负阶取对偶。存在稠密线性族 $\mathcal D$，其每个 $u$ 在 $\mathcal H^2$ 内，且对任意固定实 $g\in C_c^\infty(\mathbb R)$，
$$
        G(g)u\in\mathcal H^{1+\epsilon},\qquad
        Z_g u=i[M^2,G(g)]u\in\mathcal H^{-1+\epsilon}               \tag{3}
$$
可取 $\epsilon=1/12$。第二项由第一项直接得到。

为核对第一项，取 02 四分之一阶稿的推进 Gaussian 磨光真空波 $x$，先投到偶扇区。在 $b$ 的正紧带乘光滑截断 $\chi$ 后，用 $Y=i\partial_k$ 的位置表示。由所有平移阶的光滑性，$\chi x$ 的任意阶 $Y$ 导数都在 $L^2(db/b\,dY;\mathcal H^2)$。由该稿 (1)，
$$
   y(b,Y)=\chi(b)G(g(Y+\cdot))x(b,Y)
     \in L^2(db/b\,dY;\mathcal H^{4/3}).
$$
事实上所用荷为 $bG(g(Y+\cdot))$，$a=(M^2+k^2)/(2b)$，可取 $a^{2/3}$。又 $y$ 在 $Y$ 有一次 $\mathcal H^1$ 值的平方可积弱导数。这里对 $g,g'$ 分别用[质量型域乘法](../../../20261211-ising-c4-02-entropy/harmonic.md#内部型)，其界对平移一致。对 $Y$ 作 Fourier 变换，权重几何插值给 $y$ 在 $Y$ 有 $3/4$ 阶 $\mathcal H^{13/12}$ 值正则性。故可在 $Y=0$ 取迹，且为 $\chi(b)G(g)x(b,0)$。再对 $b$ 的任意固定紧带二次波取偏内积，得到 (3)，$u$ 为相应 $x$ 的同一偏内积。允许先对 $x$ 作任意横平移，这仍是同类右楔 Gaussian 测试。所得 $u$ 张成稠密，因为若一枚内部向量与全体正交，则其与每枚 $x(b,Y)$ 的内部配对几乎处处为零，用所有 $b,Y$ 窗及该测试族的全系性即可。若网有额外真空中心，正 $b$ 带本已舍去这一部分。

## 带误差的相位估计

对固定实紧支光滑 $g$，令
$$
       F=G(g),\quad \gamma=G(g'^2)-G(g')^2,\qquad
       w_F=(1+\gamma)^{-1},\qquad
       R_v=e^{-ivF}r_v e^{ivF}.
$$
[02 分位数稿 (2)](../../../20261211-ising-c4-02-entropy/review/rank.md) 和 [06 质量稿](../../../20261211-c4-06-exterior-response/scalar/mass.md) 给固定连续函数的强极限。这里首先对固定 $g$ 证明 $u\in\mathcal D$ 时
$$
      \| (R_v-w_F)e^{itw_F}u\|
              \le C_{u,g}v^{-\epsilon}(1+|t|),\qquad v\ge2 .        \tag{4}
$$
在 $\mathcal H^1$ 上有型等式
$$
          R_v^{-1}=1+\gamma+v^{-1}Z_g+v^{-2}M^2.
$$
对 $h=R_v z$，$\|z\|\le1$，有 $\|h\|\le1$ 且 $\|h\|_{\mathcal H^1}\le C_g v$，这是由 $r_v$ 的显式谱式及相位估计 $\|M e^{-ivF}k\|\le\|Mk\|+v\|g'\|_\infty\|k\|$ 得到。设 $T=w_F e^{itw_F}$。$T,T^*$ 保持 $\mathcal H^1$，范数至多 $C_g(1+|t|)$。由二阶交换子和乘法法则，$[Z_g,T]$ 是范数 $O_g(1+|t|)$ 的有界算子。具体 $\gamma$ 为两种乘子的多项式，各自与 $Z_g$ 的交换子就是有界速度协方差乘常数。对 $w_F$ 用倒数法则，对指数用微分积分，型域保持也可对 $\gamma$ 采用同一速度公式及光滑函数演算。由谱插值，$T$ 作用在 $\mathcal H^{-1+\epsilon}$ 的范数至多 $C_g(1+|t|)$。故 $Z_g T u$ 在该负阶的范数由 (3) 控制到 $O_{u,g}(1+|t|)$。

将 (4) 左边的向量配 $z$，按型得到
$$
    -v^{-1}\langle h,Z_g T u\rangle
            -v^{-2}\langle Mh,M T u\rangle .
$$
前项用 $\|h\|_{\mathcal H^{1-\epsilon}}\le C_g v^{1-\epsilon}$，后项直接用一阶图，得到 (4)。

取 $0\le\chi_\delta\le1$，在 $E$ 上恒一、支于 $E_\delta$ 的光滑窗，可将 $E_{\delta/2}$ 的指示函数与尺度 $\delta/4$ 的紧支概率核卷积。其 Fourier 绝对一阶矩和二阶矩之和至多 $C\delta^{-3}$，用指示函数一次范数的一致上盖和概率核的迅降即可。由 Duhamel 公式对 $e^{itR_v}-e^{itw_F}$ 使用 (4)，再作 Fourier 反演，
$$
      \|(\chi_\delta(R_v)-\chi_\delta(w_F))u\|
                      \le C_{u,g} v^{-\epsilon}\delta^{-3}.         \tag{5}
$$
令 $\delta=v^{-\epsilon/4}$，则上式左侧在每个固定的内部向量上趋零，因两算子均为压缩且 $\mathcal D$ 稠密。

## 检出单一相位

当 $z$ 支在 $w_F\in E$ 时，(5) 表示
$$
       \|(1-\chi_\delta(r_v))e^{ivF} z\|\to0 .
$$
按 (1) 取 $\delta_n\downarrow0$ 和 $V_n=\delta_n^{-4/\epsilon}$。在 $V_n\le v\le2V_n$，$E_{v^{-\epsilon/4}}\subset E_{\delta_n}$。于是由[缩窗 (1)](window.md)，
$$
     \sup_{V_n\le v\le2V_n}
       |\langle e^{ivF}z,T_v(f)\rangle|\longrightarrow0 .
$$
$T_v(f)$ 本身一致有界，由 $|G(e^{ivx}f)|^2\le G(|f|^2)$ 即得。取区间均值并在共同谱上用支配收敛，非零频差 $x-F(\omega)$ 全部消失，故
$$
   \boxed{\quad
       \mathbf1_{\{w_F\in E\}}\rho_\omega(\{F(\omega)\})
                       f(F(\omega)) Z(\omega)=0
                    \quad\text{几乎处处。}
   \quad}                                                          \tag{6}
$$
确实 $z$ 可取 $w_F\in E$ 的整个子空间，绝对积分界由 $\|z\|$ 与 $\|G(|f|^2)^{1/2}Z\|$ 的乘积给出。

## 读出任意孤立原子

对单个固定权重 $b\in(0,1)$，在有理端点开区间 $I\Subset J\Subset\mathbb R^\times$ 上取 $g(x)=x/b$ 于 $I$，光滑紧支于 $J$。若 $\rho$ 在 $J$ 中恰有一枚位于 $I$、权重 $b$ 的原子，便有 $F=x$，$\gamma=1/b-1$。取 $E=\{b\}$，(6) 已给该类原子消失。

为同时处理 (1) 的紧集，用有限个实光滑紧支剖面的光滑函数 $F=P(G(g_1),\ldots,G(g_m))$。论证如下扩展。写 $P_i$ 为在这些乘子上取值的偏导，
$$
      Z_F=i[M^2,F]
          =\tfrac12\sum_i(P_i Z_{g_i}+Z_{g_i} P_i),\qquad
      \gamma_F=\sum_{ij} P_i P_j
               (G(g_i'g_j')-G(g_i')G(g_j')) .
$$
两式由型乘法法则、三阶交换子为零先证多项式，后在一个包含联合谱的盒上作光滑 Fourier 逼近，单频指数图界至多一次增长。故 $Z_Fu$ 仍在 $\mathcal H^{-1+\epsilon}$，因为 $[Z_{g_i},P_i]$ 有界，$P_i$ 在相应负阶有界。$\gamma_F$ 也是有限乘子的光滑函数，(4)–(6) 逐字适用。

取 $h$ 紧支于 $J$ 且在 $I$ 的邻域为一。令 $F=G(xh)/G(h)$，在分母外用光滑函数代替倒数，在 $E$ 的邻域与倒数一致。若在 $J$ 中只有所述原子且权重 $b\in E$，则 $F=x$。相应速度方差的被测函数在原子处为 $1/b$，其它质量处为零，故 $w_F=b$。由 (6) 再取正于 $I$ 的 $f$，并对可数区间对穷尽，证 (2)。

**缺口。** 本页尚未排除无原子条件概率、未孤立的原子或权重分布足够分散的孤立原子。$Z$ 的量在这些情形中可能非零。没有从 (2) 推出一般的 $B=0$ 或全律唯一性。

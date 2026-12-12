# 正质量翻号偶波的短长度上盖

ising-max-03，Lacia。题定模型的一切实际磁切线，增广网正质量翻号偶内部空间，剔除真空。采用[内部半阶 (1)](iterate.md)（`820b7969`）、[跨条有限自旋 (1)](../layer/uniform.md)（Git blob `c7a9ff2342c0`）、t16y [偶角阶 (3)][twist]（`8b1efa52b1ea`，用[相邻小片 (1)][tile] `b004ca85de63`）、06 [真交稿 (2)–(5)][short]（`78a1551cde6d`）、08 [局域实空间递推 (1)][compact]（`b124b6579c0d`）及各自候选前件。沿用 02 [全自旋奇波 (2)–(4)][odd]（`2778401f96a3`）的纪录及 Gaussian 方法。偶通道没有预先指定点源方向。

## 结论

记 $E_X(u)=\mathbf1_{0<M_X\le u},\ L_X(r)=\mathbf1_{\Lambda_X\le r}$。对每个 $0<\theta<1/2$，
$$
       \boxed{\quad
       \|E_X(u)L_X(r)\|_{\rm op}\le C_\theta(ru)^\theta ,
                       \qquad r,u>0 .
          \quad}                                                     \tag{1}
$$
常数不依赖切线和静止自旋。允许先取长度再取质量，或取其伴随。没有给 $1/2$ 的端点常数。

因此 t16w [应力短长度 (1)][layer]（`9076de014143`）对每个 $\theta<1/2$ 成立。具体，$J_\lambda$ 表该页的三种应力质量列之一，$F\in C_c^\infty(1/2,2)$，$rU\le1$，则
$$
        \|L_X(r)J_\lambda[F(M/U)]\|
                  \le C_\theta \sqrt U\,(rU)^\theta\|F\|_\infty .    \tag{2}
$$
因为该列在 $E_X(2U)$ 内，普通范数由所引应力质量累计上盖控制。可直接接该稿 (2)–(5)。$t_*=(1+\theta)/(3/2+\theta)$ 可趋近 $3/4$，故在严格磁上幂 $\beta<3/4$ 下能先取 $t_*>\beta$，再取 $0<\epsilon<t_*-\beta$。这样其共同顶点、高次纵导数的两楔交换误差趋零。不据此断言零阶纵窗的算子局域性或磁首项取哪个常数。

## 有限静止自旋真交

取整数 $j\ge2$，$P_X(r,j)$ 投影到 $L_X(r)$ 与 $|S_X|\le j$ 的真交，仍限制在翻号偶部分。任取 $0<\theta'<1/2$，则
$$
           \|E_X(u)P_X(r,j)\|\le C_{j,\theta'}(ru)^{\theta'} .
                                                                    \tag{3}
$$

先用 06 的外坐标 $4ab=M^2+k^2$，不改变内部 $M,\Lambda$。取其稿 (2)–(3) 中的 $w\in\operatorname{ran}P_X(r,j)$，先对内部楔共轭为实。该定位论证保任一翻号，故同一枚空间方向 $n$ 的
$$
       Z_n(f_r)=(ib_n)^j\widehat f_r(p)w,\qquad
       \|Z_n(f_r)\|\le C_j r^{-j-1/2}\|w\|
$$
在半径 $16r$ 真实盘实空间，且翻号偶。设 $\Pi_\pm$ 为绕时间轴的普通角 $\pm j$ 投影，$D$ 为普通时间能量。真盘 $V_s$ 中翻号偶的实波 $z$ 满足
$$
     \|\mathbf1_{D\le3/R}\Pi_\pm z\|
           \le C_{j,q}(s/R)^q\|z\|,\qquad
                 R\ge s,\quad q=j+1/2+\theta'<j+1 .
                                                                    \tag{4}
$$
核对这里与 06 奇波 (4) 的差别。对有界自伴局域元的真空腿，先用 06 同节的 t16x 欧氏替身，沿普通平面旋转取该角频，空间球不增，欧氏角动量只含 $\ell\ge j$。t16y 偶角阶 (3) 直接给与远平面二次单位测试的上盖 $C_{j,q}(s/R)^q$ 乘算子范数，即 $e^{-R D}$ 版本。不用减任何奇波首项。对真盘实向量按 08 递推，保翻号偶，取 $n>q$ 与 $\epsilon 3^q<1/2$。第 $l$ 层有界元的范数至多 $C\epsilon^l\|z\|$，热余项至多 $C_n\epsilon^l\min(1,(3^l s/R)^n)\|z\|$，其中普通范数也由分解给出。大于 $R$ 的层直接用普通范数。求和再在给定能带乘回 $e^{RD}$，得 (4)。

取 $u=1/R$，$R$ 大于 $r$ 的充分大固定倍数。在 $1/R\le|\mathbf p|\le2/R,\ 0<M\le1/R$，有 $D\le3/R$ 且 $|\widehat f_r|\ge1/2$。按 06 式 (5)，每个有号静止角至少一枚最高角系数的模下盖为 $4^{-j}R^{-j}$，两角取平方和后对全部行求和。外壳积分 $\int d^2\mathbf p/D\asymp1/R$。所以 (4) 直接给
$$
    \|E_X(1/R)w\|
        \le C_{j,q} R^{j+1/2}(r/R)^q r^{-j-1/2}\|w\| .
$$
其余半径比增大常数。实虚两部各自保留交支撑，得到 (3)。

## 取消角的限制

若 (1) 对某一 $\theta$ 失败，按换单位可只取 $r=1,\ u\le1$。令 $d_X(u)=\|L_X(1)E_X(u)\|$。在全部切线及 $u\in[\epsilon_i,1]$ 上取 $d_X(u)/u^\theta$ 的上确界，$\epsilon_i\downarrow0$。选 $X_i,u_i$ 和 $E_i(u_i)$ 中的单位波 $v_i$ 达到上确界的一半以上，令
$$
   D_i=\|L_i(1)v_i\|,\qquad w_i=v_i/D_i .
$$
取子列 $X_i\to X$，有
$$
 \begin{aligned}
   &u_i\to0,\quad D_i/u_i^\theta\to\infty,\quad
          \|L_i(1)w_i\|=1,\quad \|M_i^2w_i\|\le u_i^2/D_i\to0,\\
   &\|L_i(T)w_i\|\le C T^\theta\qquad (T\ge1).
 \end{aligned}                                                       \tag{5}
$$
末式在 $T\le1/u_i$ 换至 $\sigma_{\log T}X_i$ 的单位，质量限变成 $Tu_i$，在纪录范围内。更大 $T$ 用普通范数 $1/D_i$。

选 $\theta<\theta'<1/2$。对任何固定 $j,T$，由 (3) 的伴随，
$\|P_i(T,j)w_i\|\le C_{j,\theta'}(Tu_i)^{\theta'}/D_i\to0$。对每个固定 $T$ 可取 $j_i\to\infty$ 足够慢仍趋零。按[真交强逼近 (1)](../layer/uniform.md)，$L_i(T)w_i$ 对全部内部强测试弱零。误差只用 (5) 的局部上盖，因为两份投影之差还在 $L_i(T)$ 内。与 02 的奇波推导相同，$G_s(\Lambda_i)w_i$ 对每枚外波都在物理强副本上弱零，其中 $G_s(l)=e^{-s^2 l^2/2}$，$s>0$。

选长度平方范数测度在闭半轴的局部弱极限 $\nu$，令 $F(s)=\int e^{-s^2 l^2}d\nu(l)$。按 (5) 各固定 $s$ 有一致可积的所有 Gaussian 矩，$F(1)\ge e^{-1}$ 且 $F(s)\lesssim s^{-2\theta}$ 于 $0<s\le1$。真实长度型公式如 02 (4) 之前，
$$
       \|M_iG_s w_i\|^2=
          \Re\langle M_i^2w_i,G_s^2 w_i\rangle
                     +s^4\|\Lambda_i G_s w_i\|^2 .
$$
第一项趋零。由内部半阶的下极限形式，
$$
          \tfrac12 F(s)\le -\tfrac12 s F'(s) .
$$
故 $F(s)\ge F(1)/s$ 于 $s\le1$，与 $\theta<1/2$ 矛盾。这样用 (3) 时只固定一阶再送频率下限至零，不要求其常数随 $j$ 的增长。

[twist]: ../../20261211-scale-rigidity/mirror/twist.md
[tile]: ../../20261211-scale-rigidity/mirror/tile.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[compact]: ../../20261211-ising-c4-08-even-spectrum/screen/compact.md
[odd]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[layer]: ../../20261211-conformal-locality/shellflux/layer.md

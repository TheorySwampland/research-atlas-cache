# 反向回归切线上的零长度排除

Lacia，ising-06，2026-12-11，第一版。沿用[小正长度估计](window.md)、[半圆盘公式](disk.md)及其候选输入。另用 t13t [切线紧性及分离核连续性](../../20261211-conformal-locality/trace/compact.md#连续性)、08 [实时间张量](../../20261211-ising-c4-08-even-spectrum/operator.md)和[静止系三列](../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量)。本页没有假设切线上的尺度律。

## 结论

令 $\mathcal K$ 为按单位轴距磁二点归一的实际切线紧集，$\sigma_t X=X(e^t\,\cdot)/\sqrt{K_X(e^t)}$。若存在 $s_n\to+\infty$ 使 $\sigma_{-s_n}X\to X$，则
$$
           \boxed{\quad \mathbf1_{\Lambda_X=0}\,J_X=0 .\quad}        \tag{1}
$$
特别对任意非空紧极小不变集 $\mathcal A\subset\mathcal K$，式 (1) 在每个点成立。对每个紧集 $I\Subset(0,\infty)$ 还成立
$$
 \boxed{\quad
       \lim_{\epsilon\downarrow0}\ \sup_{X\in\mathcal A,\ a\in I}
        \left(\left\|\mathbf1_{\Lambda_X\le\epsilon}J_Xg_a\right\|^2+
             \langle J_Xg_a,\mu_X(\mathbf1_{|x|\le\epsilon})J_Xg_a\rangle
        \right)=0 .
       \quad}                                                       \tag{2}
$$
$g_a(M)=e^{-aM^2}$。因此在支于 $\mathcal A$ 的任何磁权概率下，单磁波到正长度侧的嵌入仍是等距的。此处不要求概率自身对伸缩不变。

## 不同切线上的有限频率连续性

写
$$
        R_X(q;a,b)=\langle J_Xg_a,\mu_X(e^{iqx})J_Xg_b\rangle .
$$
先证 $R_X$ 对 $(X,q,a,b)\in\mathcal K\times\mathbb R\times(0,\infty)^2$ 联合连续。所用读数通过分离应力三点核反演，不需在不同 $X$ 之间选取内部 Hilbert 空间的连续标架。

设 $X_n\to X$，固定分离横窗内的 $\eta(y,z)$。用 $T_\eta,W_\eta$ 表[半圆盘稿 (1)](disk.md#坐标和结论)中两枚真实剪切行，另写 $L_\eta=J_\ell^*\zeta_\eta$。对这三行分别配真实质量测度，得到
$$
   d\mathbf B_{X,\eta}(k,m)=\frac{dk}{2\pi}
       \left(T_\eta(k,m)d\rho_{2,X}(m),\
             W_\eta(k,m)d\rho_{2,X}(m),\
             L_\eta(k,m)d\rho_{0,X}(m)\right).
$$
有
$$
        d\mathbf B_{X_n,\eta}\ \longrightarrow\ d\mathbf B_{X,\eta}
                       \qquad\text{在 } \mathbb R\times(0,\infty)
                            \text{ 上局部弱收敛}.                   \tag{3}
$$
为此引入纵动量 $p$、能量 $E=\sqrt{m^2+k^2+p^2}$，并保留全部对称张量指标。取质量三列在 $(p,k,m)$ 的物理张量波组成的矩阵 $\mathcal B(p,k,m)$，含 Wick 回欧氏的常数相位，采用张量在第一槽的共轭线性约定。按静止系矩阵和 Poincaré 共变性，$\mathcal B$ 在 $m>0$ 光滑，列满秩，且模至多 $C E^2$。确实静止系三列是 $m^2$ 乘空间对称二乘二矩阵的一组基。先由通常推进送到总动量，再作标架中的空间旋转，每个指标至多付 $C E/m$。

把张量测度
$$
                  \mathcal B(p,k,m)\,\frac{dp}{4\pi E}\,
                                     d\mathbf B_{X,\eta}(k,m)
$$
推到 $(p,k,E)$。用[两磁点波的图界](position.md#结论)和 $\rho_{i,X}([0,T])\le CT$，对 $E\le A$ 几何盒上的总变差有一致的多项式上盖。具体把 $\mathcal B/E$ 按 $C E$ 估计，再在 $k,m$ 上用 Cauchy 不等式即可。$m\le\epsilon$ 在有界能量带上的贡献至多 $C_A\sqrt\epsilon$。由 $db/b=|dp|/E$ 和两磁点在共同纵坐标上的推进不变性，这一推前的 $E$ 方向 Laplace 变换和面内 Fourier 逆变换恰是正欧氏高度 $h$ 上的分离张量、两磁点三点核对 $\eta$ 的积分。可先给两磁点共同纵坐标一份光滑近似单位，在 $h>0$ 的阻尼后用[共纵坐标 (2)–(3)](../../20261211-conformal-locality/shellflux/pair.md)去除。面内 Fourier 的整体符号只取决于平移约定，各切线共用。

对 $X_n$ 取任一局部弱收敛子列。多项式上盖允许在正高度检验整个变换。分离核连续性使变换在所有 $h>0$ 和面内位置都等于 $X$ 的对应值。先 Fourier 后 Laplace 唯一性给整个推前测度等于 $X$ 的测度。在 $m>0$ 拉回，再用 $\mathcal B$ 的光滑左逆及 $4\pi E$ 得到 $dp\,d\mathbf B$，对 $p$ 积一枚积分一的紧支测试即得 (3)。

由 (3)，对每个固定的 $q>0$，半圆盘稿的
$$
       h_{q,\eta}(Y)
          =\int\frac{m^2}{q^2+m^2}\check\Phi_\eta(Y,m)d\rho_{2,X}(m)
$$
随 $X$ 在分布意义连续。正质量紧带和有界 $k$ 上用
$$
             \Phi_\eta=\frac{(k^2-m^2)T_\eta-2kmW_\eta}{(k^2+m^2)^2}.
$$
其余部分由[半圆盘 (4)](disk.md#剪切势的存在)的 $(1+k^2+m^2)^{2-s}$ 平方积分上盖、$Y$ 测试的 Fourier 快降及真实质量谱线性增长一致控制。特别小质量可直接对 $\Phi_\eta$ 用 Cauchy，避免上式分母。对端点和 $Y$ 的乘积测试已够，由统一分布阶数也可取联合测试。

[半圆盘 (10)](disk.md#两个极化的消元)遂给 $\Pi_{X_n}(q;r,w)\to\Pi_X(q;r,w)$ 在开段内分布收敛，因 $K_X'(r)$ 连续。用[热积分 (2)](disk.md#坐标和结论)和单磁质量上盖，任意固定阶的 $r,w$ 导数在正距离、开切口的紧片上均有一致上盖。因而收敛在此局部一致。

最后对 $a,b$ 取正紧片，$R_{X_n}(q;a,b)$ 有一致各阶参数导数界和统一幂增长。取局部一致收敛子列。在热积分 (2) 中固定 $w$，以 $r^2$ 的 Laplace 唯一性，极限在
$$
                     a=(1-w)/(4l),\qquad b=w/(4l)
$$
处必等于 $R_X(q;a,b)$，因 $l^{1/2}e^{-\theta q^2/(4l)}$ 严格正。参数连续性将几乎处处提升到处处。$w,l$ 取遍给全部正参数。对负频率用伴随，对零频率用磁二点谱。还可由
$$
     |R_X(q;a,b)-R_X(q';a,b)|
         \le |q-q'|\,\|\Lambda_X J_Xg_a\|\,\|J_Xg_b\|
$$
及[磁热波 (3)](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)得到局部一致的频率连续性。证毕。

## 以回归点作为最后一次读数

反设某个反向回归点 $X$ 和某个 $a>0$ 满足 $\|\mathbf1_{\Lambda_X=0}J_Xg_a\|>0$。由[零长度稿 (2)](front.md#结论)，可取 $q_0\ge1$ 和 $c>0$，使
$$
                 |R_X(q;a,a)|>2c,\qquad q\ge q_0 .
$$
另一方面由[小位置 (1)](window.md#结论)有统一上盖
$$
        \sum_i |R_{\sigma_{t_i}Y}(q_0 e^{t_i};a,a)|^N\le C_{a,N}
                                                                    \tag{4}
$$
对任意 $Y\in\mathcal K$ 及任意 $0\le t_1<\cdots<t_m$、$t_{i+1}-t_i\ge1$ 成立，取 $N>1/\delta_-$。确实按伸缩换元，
$$
         R_{\sigma_tY}(q_0e^t;a,a)
                =\frac{R_Y(q_0;ae^{2t},ae^{2t})}{n_Y(e^{2t})} .
$$
把 $e^{2t}$ 放在 $[2^j,2^{j+1})$ 内，$a e^{2t}/2^j\in[a,2a]$，同一二倍段至多出现一次，归一因子在段内一致可比。故 (4) 只需频率固定为 $q_0$ 的一份上盖。

构造任意长的有限链，要求最后一个点 $\sigma_{t_m}Y=X$，且 (4) 的每个绝对值都严格大于 $c$。初始取 $Y=X,\ t_1=0$。设已有一条链。以 $Y'=\sigma_{-s_n}Y$ 代替起点，保持全部旧时刻。因 $Y=\sigma_{-t_m}X$，反向回归使 $Y'\to Y$。旧读数只有有限多个且频率已经固定，由已证连续性，取 $s_n>1$ 充分大即可同时保留所有严格不等式。最后添加 $t_{m+1}=t_m+s_n$，此时 $\sigma_{t_{m+1}}Y'=X$ 精确成立。新增读数即使频率很大，也有 $2c$ 的下界。归纳与 (4) 矛盾。因全部正参数的磁热波张成稠密子空间，得 (1)。

## 紧极小集

在紧极小不变集内每点反向回归，因为每点的反向极限集是非空紧不变子集。由前述连续性，对任意 $g\in C_c^\infty(\mathbb R)$，
$$
           (X,a)\longmapsto
                \langle J_Xg_a,\mu_X(g)J_Xg_a\rangle
$$
连续，直接用 Fourier 反演及一致总质量上盖。取从上方单调趋于 $\mathbf1_{\{0\}}$ 的非负光滑紧支截断，在 $[-\epsilon,\epsilon]$ 上取一。由 (1) 及[位置零集 (2)](../scalar/atom.md#一枚位置)，对应连续函数在 $\mathcal A\times I$ 上单调趋零，紧性使收敛一致。再用[小正长度 (2)](window.md#结论)前的概率比较，得 (2)。

在磁权直积分上，$J_X$ 的整个像都落在正长度侧，故压到这一侧不会再损失范数。按 02 的[伸缩乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md#构造)，若在 $\mathcal A$ 上选任意磁权概率，其乘子 $m(\xi)$ 满足 $\|m(\xi)\|=1$ 对几乎处处实 $\xi$ 成立。此式只在边界上成立，未证明 $\|m(\xi+i)\|=1$。故尚未消去 t13t 线段公式中的损失。

## 范围与版本

不要求 $X$ 的反向回归有给定速度。没有将一般链回归点视为反向回归点。若一条切线仅沿另一条轨道出现为极限，上述有限链的最后一步未必可行。本文使用本目录位置、半圆盘、零长度和小正长度稿第一版。分离核连续性按相应文件最后提交 `e7114716`，08 实时间与静止系稿分别为 `77d2c5f7` 和 `d5315b2e`。

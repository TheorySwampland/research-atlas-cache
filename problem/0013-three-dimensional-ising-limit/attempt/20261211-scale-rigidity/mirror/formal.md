# 有限时间轴宽下的单侧反幂与稀疏阶检验

用[欧氏开片](euclidean.md)的物理前提、[共同谱带 (1)–(5)][band]、[有限宽 (1)–(5)][width]与[时间轴投影][test]。先固定一枚实际切线 $X$，$P_l$ 仍为全方向共同谱投影，$\Pi_t$ 为时间轴磁投影。假设
$$
       (1-E^S_{Al})\Pi_t P_l=0\qquad(l\ge l_0),
                   \qquad A,l_0<\infty .                             \tag{1}
$$
由有限宽稿取一次即得二点 $K(r)=r^{-a}$，$a=2d$。这时 (1) 即
$\mathbf1_{H>Al}\mathsf I\Pi_t P_l=0$，$H$ 是物理能量，$\mathsf I$ 是单磁 Kelvin 酉。下文只用时间轴，不要求它保持全部单磁径向角层。

## 单侧结果

<!-- dag
id: mirror-euclidean-germ
claim: 固定实际切线，假设所有大门槛 l 的共同谱带经时间轴磁压缩落入 A l 的轴比较带，则每个分离欧氏磁词与一枚外磁点的远轴读数乘轴距的二点幂后，在正负两端各有收敛反幂。系数在内点时间严格排序域实解析，任一内紧配置集上反幂半径沿整条换元轨道有共同正下盖。两端系数尚未识别。
use: [../traceprobe/band.md#多磁管内波, ../traceprobe/width.md, ../traceprobe/test.md, ../traceprobe/phase.md#接回完整-c]
-->

令 $y_j=(t_j,\mathbf x_j)$ 为欧氏点，$t_1<\cdots<t_m$。记
$$
  F_X(y;u)=|u|^{-a}\mathbb E_X
                    \left[X(u^{-1}e_0)\prod_{j=1}^m X(y_j)\right].
$$
则对每个固定 $m$ 和每个时间严格排序域的内紧集，存在 $r>0$ 使
$$
 \boxed{\quad
       F_X(y;u)=\sum_{k\ge0} c^{\pm}_{k,X}(y)\,u^k,
                            \qquad 0<\pm u<r .\quad}                \tag{2}
$$
两份分别在 $|u|<r$ 与点位的一个复邻域联合全纯。$r$ 可对所有换单位场 $X_{[s]}$ 共同选取，不要求上盖或 (1) 的起始门槛 $l_0$ 也共同选取。负段的幂用有号 $u$。

### 点位的联合谱尾

先设 $t_1>0$，在连通管
$$
    \mathcal T=\left\{(z_j,\mathbf q_j)_{1\le j\le m}:
          \Re(z_j-z_{j-1})>|\Im(\mathbf q_j-\mathbf q_{j-1})|\right\}
$$
读内波 $\Psi=\mathfrak X((iz_j,\mathbf q_j)_{j=1}^m)$，第零点为零。它由正能量谱在管内 Hilbert 全纯。对每个紧集 $K\Subset\mathcal T$，有
$$
      \sup_K\|(1-P_l)\Psi\|\le C_K e^{-c_K l},\qquad c_K>0.         \tag{3}
$$
这里暂不需要 (1)。

先取 $z_j=t_j$，$\mathbf q_j=i\mathbf v_j$，在 $x_j=(t_j,\mathbf v_j)$ 严格未来类时排序的实小盒上。用[多磁管内波 (5)][band]，涂抹取每个 $x_j$ 处宽 $h$ 的实光滑概率窗。常数至多 $C h^{-N}$，因为该稿的 Fourier 温和界及反序边值界只付固定有限阶测试半范数，实小盒略加宽后仍有严格类时余量。于是
$$
      \|(1-P_l)\Psi\|\le C(h+h^{-N}e^{-l/T})
$$
其中第一项来自管内的一阶导数上盖，$T$ 大于小盒中的最大时间加空间模。取 $h=e^{-l/(2T(1+N))}$ 得 (3) 于该实盒。

为传到复邻域，在每个复坐标的固定小盘中，函数模有普通内紧上盖，在穿过盘心的一条固定实线段上有刚得的指数界。于割掉内线段的小盘用两常数定理，在更小同心盘上线段的调和测度有严格正下界。逐坐标重复，向量情形用单位向量测试，即得一个复开集上的 (3)。沿有限小球链用三圆定理传至任一 $K$。换单位时 $N$ 可保持，因为同一条切线的 Wightman 分布只作线性坐标伸缩及常数乘法，温和阶不变。两常数和球链只消耗几何常数，故 $c_K$ 可在整条轨道上共同选取。

### 两端分别展开

用 (1)、(3)，得某个 $\delta_K>0$ 满足
$$
         \sup_K\|e^{\delta_K H}\mathsf I\Pi_t\Psi\|<\infty .
$$
确实 $H>Al$ 的尾范数至多 $C_K e^{-c_K l}$。由[换单位 (7)][phase]可在换元后取同一 $A$，起始门槛改为 $l_0/s$。于是 $\delta_K$ 可对全轨道相同。记 $\psi_T=X(iT e_0)\Omega$ 为时间轴热波。负远端 $u=-1/T$ 恰有
$$
    T^a\langle\psi_T,\Psi\rangle
              =\langle\psi_{1/T},\mathsf I\Pi_t\Psi\rangle .
$$
在右端时间轴谱积分中以 $e^{-Ev}$ 作测试，$v=1/T$，用正指数范数及二点谱的多项式增长便给 $|v|<\delta_K/2$ 上的联合全纯性。正远端先关于 $t=b/2$ 反射，$b>\max t_j$，内点时间成为 $b-t_m,\ldots,b-t_1$，外点时间为 $-(T-b)$。此时用 $1/(T-b)=u/(1-bu)$，权另乘 $(1-bu)^{-a}$。若原来的 $t_1$ 未必正，先将整份配置平移，使用同一种分式换元。所有平移及反射都可在内紧集上固定。各内紧集的系数因实读数唯一而相容，证 (2)。

## 稀疏的形式系数

<!-- dag
id: mirror-euclidean-sparse
claim: 在所有实际切线有共同谱带的轴向线性宽度上盖这一待证假设下，完整 C 等价于每条切线、每个固定奇点数，沿任意一列无界阶的两端有号反幂系数相同。各阶只需在相应的正测度配置集测试。也可在固定开片使差的上确界的 k 次根下极限为零。实际系数同一未证。
use: [mirror-euclidean-germ, mirror-euclidean-phase, ../traceprobe/inversion.md]
-->

写 $D_k(y)=c^+_{k,X}(y)-c^-_{k,X}(y)$。利用
$$
       F_X(y+b e_0;u)
             =(1-bu)^{-a} F_X\left(y;\frac{u}{1-bu}\right)
$$
在两侧的解析芽上比较系数，得到
$$
       D_k(y+b e_0)=
               \sum_{j=0}^k\frac{(a+j)_{k-j}}{(k-j)!}b^{k-j}D_j(y).
                                                                    \tag{4}
$$
其中 $(c)_n$ 为上升阶乘，$y+b e_0$ 表示所有内点同时平移。

因此在 (1) 下，每个固定奇 $m$，下列各自足以给出所有点位、所有阶次的 $D_k=0$。

* 有无界的一列 $k$，每阶在其各自一枚正 Lebesgue 测度的配置集上 $D_k=0$。由实解析性，逐阶在整个排序域消失。可对小长方体按坐标用 Fubini 和一元零点唯一性，再由连通性传递。对每个这样的 $k$ 用 (4) 的多项式系数即得全部低阶也消失。
* 在一枚固定非空内紧开片 $\mathcal O$ 上有
  $\liminf_{k\to\infty} \|D_k\|_{L^\infty(\mathcal O)}^{1/k}=0$。
  若有首个非零阶 $j$，取片中一点 $D_j(y)\ne0$ 和 $|b|\le h$ 落在片内的平移段。(4) 是 $b$ 的 $k-j$ 次多项式，首项为 $(a+j)_{k-j}D_j(y)/(k-j)!$。在该区间取最高 Chebyshev 系数，得
  $$
      \|D_k\|_{L^\infty(\mathcal O)}
          \ge (h/2)^{k-j}
                     \frac{(a+j)_{k-j}}{(k-j)!}|D_j(y)|,\qquad k>j ,
  $$
  其 $k$ 次根下极限至少 $h/2$，矛盾。

如每条实际切线满足 (1) 且逐奇 $m$ 满足上列任一条件，便有完整 C。确实系数全同在长度换算后仍全同，因为
$$
     F_{X_{[s]}}(y;u)=s^{(m-1)d} F_X(sy;u/s)
$$
在二点幂的归一成立。由 (2) 的半径统一性，在一枚固定内紧开片及其小幅时间伸缩下得到[欧氏开片 (1)](euclidean.md)，继而有 C。反向，C 由[固定切线的反演][fixed]给 (1)，由[欧氏开片](euclidean.md)逆向及 (2)、(4) 得上述两种等式。

实际模型上仍缺 (1) 和高阶系数同一。与[质量奇次稿][odd]的区别在于此处的反幂直接对通常欧氏磁点作，系数只需在固定尺度形成检验。此处没有把单侧收敛误作两端相容。

[band]: ../traceprobe/band.md#多磁管内波
[width]: ../traceprobe/width.md
[test]: ../traceprobe/test.md
[phase]: ../traceprobe/phase.md#接回完整-c
[fixed]: ../traceprobe/inversion.md
[odd]: ../traceprobe/odd.md

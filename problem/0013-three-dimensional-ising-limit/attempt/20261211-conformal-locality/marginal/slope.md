# 两磁波在端点的单侧自旋斜率

Lacia。用 02 [端层 (1)–(6)][layer]、[固定测试 (1)–(2)][fixed]、[整段角读数 (1)][profile] 与本端[共同横坐标与位移](../shellflux/shift.md)、[端层范数 (1)](layer.md)及其各自前提。均为候选，逐一条实际切线。取 $I<J$，$y\in I,z\in J$，$r=z-y,\ \ell=Y-y$，在测试 $\eta$ 的支撑上 $0<r_-\le r\le r_+$。写
$$
 b(k)=\int e^{-ik\ell}\eta(y,z)\zeta_{y,z}(Y)\,dy\,dz\,dY,\qquad
 b_\chi=\int \chi(\ell)\eta(y,z)\zeta_{y,z}(Y)\,dy\,dz\,dY .
$$
$\chi$ 始终为固定光滑紧窗。$M>0$ 是内部质量，$S$ 是整数静止自旋，$B_R=2MS/(R^2+M^2)$，按 02 的换轴符号。

## 任意切片

若 $\operatorname{supp}\chi\subset[a,c]$，则对任意 $\epsilon>0,\ N>0$，
$$
 \boxed{
 \Big\|\mathbf1_{T\le M\le2T}
        \mathbf1_{\{2S/M\notin[-c-\epsilon,r_+-a+\epsilon]\}}b_\chi\Big\|
                  \le C_{\epsilon,N,\chi,\eta}\,T^{-N}
                        \qquad (T\ge1).
       }                                                            \tag{1}
$$
取左端窗时斜率只有正方向能离开零。也有反向情形，取右端窗则只有负方向。注意左端上限为 $r_+$，无额外常数倍。

事实上 $b(k)=\mathscr R(k)b(k)$，这是同一 $k$ 上的换轴不变性，$e^{iky}$ 已吸入横窗。对相应的实 $k$，
$$
           \mathscr R(k)=e^{2iS\arctan(k/M)}\mathscr R(0) ,
$$
见 02 [混合导数稿 (3)][mixed]。用 $\chi(\ell)=\int\widehat\chi(k)e^{-ik\ell}\,dk$ 的规范，有
$$
          b_\chi=\int \widehat\chi(k)e^{2iS\arctan(k/M)}
                                \mathscr R(0)b(k)\,dk .             \tag{2}
$$
投在 $T\le M\le2T$ 后，$b(k)$ 只有 $T+|k|+1$ 的固定多项式增长，见 02 [端点 (3)–(4)][mode]。对 $|S|\ge C_0 T$ 取固定大 $C_0$，用 02 [角尾 (2)][thin] 的恒一窗版于 $|k|\le T$，其余用 $\widehat\chi$ 的快降，即得任意逆幂。

在 $|S|\le C_0 T$ 把相位写成 $e^{i k 2S/M}$ 乘余相位。对 $|k|\le T^{1/4}$，余相位可用 $k$ 的固定次数多项式逼近，误差 $O_N(T^{-N})$，次数依赖 $N$，系数在该带有界。将 $\arctan(k/M)-k/M$ 展开后指数的变量至多 $C |k|^3/T^2$，故直接 Taylor 即可。对积分的其余部分用 $\widehat\chi$ 的快降，可把多项式项都积到全轴。一项 $k^l$ 所读的正是常数乘 $\chi^{(l)}(\ell-2S/M)$。在 (1) 的投影上对 $0\le\ell\le r_+$ 及其共同小邻域全零。严格地，在 $2S/M$ 的有界谱段上用简单函数一致逼近斜率，保留 $\epsilon/2$ 的间隙。每个标量值因 $\ell$ 支撑给零，再按 (2) 的可积上盖送回真实斜率。这里投影放在 $\mathscr R(0)$ 左边，不把符号穿过它。任取多项式精度即得 (1)。

## 在指定质量下端以上读取线段

记 $Q=\Lambda^2$，$U_R=R^2 Q Z_R/2$，沿用 02 的调和剪切波及正长度截断。取
$$
         0<d_1<d_2<r_-,\qquad
             0<\lambda<\sqrt{d_1/(r_+-d_1)} .
$$
令 $a_0$ 是线段公式的接触常数，记 $\mathcal L(r,\ell)=\Lambda_{X,a_0}(r,\ell)$。任意 $h\in C_c^\infty((d_1,d_2))$，取 $\chi=1$ 于零附近，支在 $(-r_-/2,r_-/2)$。则
$$
 \boxed{\begin{aligned}
 \left\langle b_\chi,
       \mathbf1_{M\ge\lambda R}\,h(B_R) U_R\right\rangle
   &=-\frac12 \int\overline\eta
           \int_0^r (1-\ell/r)h(\ell)\mathcal L(r,\ell)\,d\ell\,dy\,dz
               +O(R^{\tau-1/2}),\\
   &\hspace{32mm} 2\delta_+<\tau<1/2 .
 \end{aligned}}                                                     \tag{3}
$$
同样允许 02 [远位置角剖面 (1)][flux] 的 $U_R(g)=R^2G(g) Z_R$，此时右侧主项用该式的 $C_X(h,g,\eta)$。

先把 $\chi$ 换成在零附近恒一且支撑半径小于 $\epsilon$ 的固定窗。无质量投影时结果来自 02 固定测试 (2) 及整段角读数，换窗也由该稿给出。现在**先对小窗**删去 $M<\lambda R$。因为 $B_R=(2S/M)M^2/(R^2+M^2)$，在被删的谱上若 $B_R\ge d_1$ 则
$$
                   2S/M\ge d_1(1+\lambda^{-2})>r_++2\epsilon
$$
只需 $\epsilon$ 充分小。在 $M\ge\sqrt R$ 用 (1) 后二幂求和。$M<\sqrt R$ 时 $|S|\gtrsim R^{3/2}$，用 (2) 中 $b(k)$ 的恒一窗角尾，取 $|k|\le R$ 并用质量上端 $R$，其余按 Fourier 快降。以上删项均为任意逆幂，因为 $\|D_R U_R\|\lesssim\sqrt R$。对原 $\chi$，先将其负半轴上的支撑限制到 $(-\epsilon,0]$，保留零点邻域。因 $\ell\ge0$，这不改 $b_\chi$。再用 (1) 或直接看 (2) 的平移窗，$2S/M>r_++2\epsilon$ 时同样全零。故原窗的删项也是任意逆幂，得 (3)。这里没有假定任意质量窗都不改变极限。

## 一份必要的加权尾

若 $\mathcal L$ 在内段不恒为零，则对任意指定的 $\lambda>0$ 和 $I_0\Subset(0,\infty)$ 非空开段，可在 (3) 取 $[d_1,d_2]\subset I_0$，使主项非零且质量下端超过 $\lambda R$。这是因为可先令 $w=\ell/r$ 任意靠近一，再由内段实解析性找同号小片。于是对任意 $\alpha>0,\ s>2\delta_+$ 有
$$
    \boxed{\qquad
       \left\|\mathbf1_{\{B_R\in I_0,\ M\ge\lambda R\}}D_R^s U_R\right\|
                     \gtrsim_{\alpha,s} R^{-\alpha}/h_X(R).
           \qquad}                                                  \tag{4}
$$
可限 $s\le1$。取 $d=R^{-2+2c}$，$c>0$ 充分小。先在**未加质量截断**的目标上，把 $b_\chi$ 换为 $b_d(0)$，$H$ 是固定的二阶 Gevrey 窗，支在小邻域且近零恒一。余项按 02 端层 (6) 在 $d$ 以上二幂求和，为任意逆幂。删质量时不能直接对变小窗使用 (1) 的常数。为此改用一枚光滑偶质量窗 $m(M/R)$，在 $[0,\lambda]$ 为一，支在仍满足 (3) 的稍大门槛内。先在固定 $b_\chi$ 上用刚才的删项估计得到零主项，再在 $m(M/R) U_R$ 上用端层 (6) 同样换窗。这一步合法，因乘固定偶 Schwartz 窗仍有任意幂的短传播逼近，见 02 [固定测试 (1)][fixed]。于是 (3) 的主项可由
$$
                  \langle b_d(0),(1-m(M/R))h(B_R)U_R\rangle
$$
读取。这时[端层范数 (1)](layer.md)给 $\|D_R^{-s} b_d(0)\|\le C_s h_X(R) h_X(R^c)$，取 $c\delta_+<\alpha$ 即得 (4)。没有把方向读数等同于质量本征值，也未给这份具体压力波的普通范数固定上端。另见 02 [固定迹波上的双窗 (1)][slice]，该处采用不同的输入波。

[layer]: ../../20261211-ising-c4-02-entropy/ray/layer.md
[fixed]: ../../20261211-ising-c4-02-entropy/front/fixed.md
[profile]: ../../20261211-ising-c4-02-entropy/front/profile.md
[mode]: ../../20261211-ising-c4-02-entropy/front/mode.md
[mixed]: ../../20261211-ising-c4-02-entropy/front/mixed.md
[thin]: ../../20261211-ising-c4-02-entropy/front/thin.md
[flux]: ../../20261211-ising-c4-02-entropy/front/flux.md
[slice]: ../../20261211-ising-c4-02-entropy/vertex/slice.md

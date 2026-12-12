# 相反长度指数的两份波

Lacia，ising-07。采用[初值能量 (1)–(3)](harmonic.md)、t16y [单槽型 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)和[长度投影 (1)](../../20261211-scale-rigidity/sphere/project.md)、03 [实热核 (4)–(5)](../../20261211-ising-c4-03-even-channel/balance/thermal.md)、10 [径向积分 (6)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/aperture.md)及各自候选前提。以下 $H=M^2,\ L=\Lambda^2$ 为同一条实际切线 $X$ 的内部质量平方与长度平方。$I$ 为单磁嵌入，$c=1/(2\sqrt{2\pi})$，$\langle I f,C\rangle=c\overline{f(0)}$。

## 两点角平均和长度谱之间的一份范数

置
$$
 \begin{aligned}
    U(q)&=I[e^{-m^2/(4q)}],& W(q)&=e^{qL/2}U(q),&
      G(q)&=\|W(q)\|^2,\\
    V(q)&=e^{-qL/2}C,&&& F(q)&=\|V(q)\|^2,\qquad q>0.
 \end{aligned}
$$
第一行不使用 $C$。在[倍率矩阵](matrix.md)的单位，$a_X(q)=2^{2\Delta+1}A_{2\Delta,X}(q)$，$\delta=\Delta-1/2$。有
$$
 \boxed{\quad
      D(q)\ \ge\ 2\pi F(q)\ \ge\ \frac1{4G(q)}
                         \ \ge\ \frac1{a_X(q)} .
       \quad}                                                       \tag{1}
$$
最后一步自身在一枚 $q,\Delta$ 取等就迫使场按 $\Delta$ 伸缩，且无需历史条件。前两步采用固定起点、历史有界列上的初值及极限密度。

确实 $W$ 的指数域由 03 的实热核稿给出，长度截断后再取极限得 $\langle W,V\rangle=c$，故第二个不等式是 Cauchy。为证末个不等式写 $P_S=\mathbf1_{\Lambda\le S}$，
$$
     F_S(m)=S^\delta m^{-\delta} J_\delta(mS),\qquad
        d\omega_q(S)=2qS e^{-qS^2}dS,\qquad Y_q(S)=(2q)^\delta I F_S .
$$
这里 $J_\delta$ 是第一类 Bessel 函数，$F_S$ 与上面的 $F(q)$ 不同。由 10 的径向积分 (6) 及单磁支撑，
$$
    P_S Y_q(S)=Y_q(S),\qquad
    \int \|Y_q(S)\|^2d\omega_q(S)=a_X(q)/4,\qquad
    \int Y_q(S)d\omega_q(S)=U(q).
$$
末式对固定 $m$ 按 Bessel 级数作 Gaussian 积分即得，二次空间中的积分由前一式保证，或用[高斯原像](../../20261211-scale-rigidity/sphere/project.md#高斯磁波给出候选指数)。
映射 $T_q v(S)=P_S e^{qL/2}v$ 是到该概率空间上向量二次空间的等距。由三式，$T_q^*Y_q=W(q)$，先对长度紧支 $v$ 配对即可。于是
$$
               a_X(q)/4-G(q)=\|Y_q-T_q W(q)\|^2 .
                                                                    \tag{2}
$$
若取等则 $P_T I F_S=I F_T$ 对全部 $0<T<S$ 成立，因为相等几乎处处后可用右连续性。故由 t16y 长度投影 (1) 得整场尺度律。还可见 10 的两份窗 Cauchy 中，$C_S=T_q V(q)(S)$，本页只是先在闭子空间内投影。

## 两套能量

用点号表示对 $\log q$ 微分。设 $j(q)=q\langle C,L U(q)\rangle$。则
$$
 \boxed{\begin{aligned}
    -\dot F&=q\|\Lambda V\|^2=q^{-1}\|M V\|^2,\\
      \dot G&=\tfrac12\left(q\|\Lambda W\|^2+q^{-1}\|M W\|^2\right),\\
       q\langle\Lambda V,\Lambda W\rangle&=j,\qquad
       q^{-1}\langle M V,M W\rangle=j-2\dot j .
 \end{aligned}}                                                     \tag{3}
$$
特别，$G$ 严格递增，$G(0+)=0$，由 (2)、角平均和磁滑动下幂即知端值。用两次 Cauchy 有
$$
       (-\dot F)\dot G
              \ \ge\ |j-\dot j|^2+|\dot j|^2 .
                                                                    \tag{4}
$$
由[未读到的径向部分](../ground/deficit.md)，在以 $d\log q$ 为底的正测度意义下，(4) 左端还可将 $-\dot F$ 放大为 $-dD/(2\pi\,d\log q)$。

证明 (3)。$U,HU$ 有 $e^{bL}$ 的二次图，对任意 $b<q$ 成立，参数正紧段内可留共同余量。由 03 实热核的余弦分割，$HU$ 只多两次时间核微分，不损严格指数。故 $W,LU$ 有质量一次图。例如取光滑长度截断 $\chi$，对 $T=e^{qL/2}\chi$ 用
$$
      \|M T U\|^2=\Re\langle T H U,T U\rangle
                           +\|(\partial_\Lambda T)U\|^2 .
$$

对两枚截断差也用此式，撤截断得到
$\|M W\|^2=\Re\langle e^{qL/2}HU,W\rangle+q^2\|\Lambda W\|^2$。
由 $\dot U=H U/(4q)$ 得 $\dot G$ 的式子。首行就是初值能量式。

末行第一式直接消去两指数。第二式用 $\chi_l(\Lambda)$，在 $\Lambda\le l$ 为一、$\Lambda\ge 2l$ 为零，斜率 $O(1/l)$。对第一槽 $\chi_l V$ 用[局部代表 (2)](harmonic.md)，在第二槽稍宽处截断指数。按 t16y 单槽型的乘法式，
$$
    \langle M\chi_l V,M W\rangle
      =\langle\chi_l C,H U\rangle+
        \tfrac q2\langle\chi_l C,[H,L]U\rangle
                       -q^2\langle\chi_l C,L U\rangle .
$$
其中 $\langle\chi_l C,H L U\rangle$ 指质量型配对，绝对值至多
$\|M\chi_l C\|\|M L U\|\to0$，因[初值能量 (1)](harmonic.md)及 $\|C_{2l}\|=O(l^d)$，$d<1/2$。其余三项可直接撤截断，$\langle C,H U\rangle=0$ 由磁零点。左侧 $\chi_l V\to V$ 于质量图仍由初值能量式。于是
$$
   q^{-1}\langle M V,M W\rangle
           =-\tfrac12\langle C,L H U\rangle-q\langle C,L U\rangle
           =j-2\dot j ,
$$
证 (3)。此处不要求 $H$ 保持 $\Lambda$ 的谱子空间。

## 一阶接触即足够

若某一枚 $q_0>0$ 满足
$$
       F(q)G(q)-c^2=o((q-q_0)^2)\qquad(q\to q_0),                   \tag{5}
$$
则 $X$ 整场尺度固定，维数为 $1/2-\dot F(q_0)/F(q_0)$。此处 $C$ 只须有前稿的两项标定和所述长度图，不必先有 $D$。反过来在整场已固定，取来自[入口](../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md)的初值，则所有 $q$ 满足 $F(q)G(q)=c^2$。这由 (1) 及[固定点密度](capacity.md)直接得到。

为证正向，置 $b=c/F$，则 $\|W-bV\|^2=G-c^2/F$。故 $U(q)-b(q)e^{-qL}C$ 在 $q_0$ 的值及一阶导数均为零，因各项在普通二次空间可微，且左乘 $e^{-qL/2}$ 保小量。取 $\delta_0=\dot b(q_0)/b(q_0)$，有
$$
       H e^{-q_0 L} C
             =(4q_0\delta_0-4q_0^2 L)e^{-q_0 L}C .
$$
左边是普通向量，因 $e^{-q_0L}C=U(q_0)/b(q_0)$。在有限长度段用[初值能量 (2)](harmonic.md)的局部代表及单槽型的乘法公式，左边又等于
$$
          -q_0 e^{-q_0 L}[H,L]C-4q_0^2 L e^{-q_0 L}C .
$$
测试的支撑任意但有界，$\exp(-q_0L)$ 在相应支撑附近有光滑有界的逆。故 $[H,L]C=-4\delta_0 C$ 在每段局部成立。

于是每个 $q>0$ 上有
$$
       H e^{-q L} C=(4q\delta_0-4q^2 L)e^{-q L}C .
$$
确实两边先在各有限段给出相同的型对偶。左边是质量型对偶向量，右边是普通向量，长度紧支的质量型域测试稠密，由 t16y 单槽稿的有限传播也可先截长度再作短余弦卷积。因而 $e^{-qL} C$ 在 $H$ 算子域。故 $U(q)$ 和 $b(q_0)(q/q_0)^{\delta_0}e^{-qL}C$ 都满足 $4q\dot Z=H Z$，在 $q_0$ 相同。对 $H$ 有界谱带应用常微分方程唯一性再穷尽，得到全部 $q$ 相同。

与 $\Phi=I1$ 配对，左端为 $\int e^{-m^2/(4q)}d\rho_X$，右端为 $c b(q_0)(q/q_0)^{\delta_0}$。故由 Laplace 唯一性及 $K_X(1)=1$，$\Delta_0=1/2+\delta_0$ 在滑动磁幂区间，
$$
    d\rho_X(m)=\frac{m^{2\delta_0-1}\,dm}{2\pi\Gamma(2\delta_0)},
           \qquad G(q)=\int e^{-m^2/(4q)}d\rho_X .
$$
最后一个等式用 $W=bV$ 和 $b F=c$。取 $\Delta=\Delta_0$，由余弦 Beta 积分即有 $a_X(q)=4G(q)$。由 (2) 后的取等结论得到整场尺度固定。(5) 需要的二阶小量尚未由同一尺度上的 Cauchy 等号单独推出。


## 在每条实际切线上只需同一处普通取等

若对每个实际 $X$，可各自取一份合乎本文前提的初值 $C_X$，在同一个 $q_0>0$ 满足
$$
                     F_X(q_0)G_X(q_0)=c^2 ,                        \tag{6}
$$
则在 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)及[中点选择 (1)](../../20261211-conformal-locality/escape/length/README.md)的候选前提下即得完整 C。特别沿每条起点的某一历史有界列只需 $4G_X(q_0)D(q_0)\le1$，若在 $q_0$ 有跳则用右值。反向仍由固定点计算成立。

确实 (6) 给 $U(q_0)=b(q_0)e^{-q_0 L}C$。按 (3) 首行改用 $2q_0$，即
$$
       \|\Lambda U(q_0)\|^2=\frac{\|M U(q_0)\|^2}{4q_0^2}
                     =\int|\partial_m e^{-m^2/(4q_0)}|^2d\rho_X(m).
$$
在每个 $X_{[r]}$ 重用这个结论，因质量放大 $r$、长度除以 $r$，磁嵌入的单位因子两边相同，故这在 $X$ 上给所有 $q=q_0/r^2$ 的同式。不须让不同 $X$ 所取的初值彼此相容。于是单条线段稿的所有对角 $D_X(a,a)$ 为零，中点值也为零，得到所述结论。这里单条线段稿的 $D_X$ 是磁窗型，与本页的高动量密度 $D$ 不同。

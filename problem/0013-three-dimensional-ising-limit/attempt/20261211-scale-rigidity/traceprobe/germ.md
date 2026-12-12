# 从短长度标量的质量零点恢复整磁波

固定题定三维最近邻单位耦合、精确临界零场无限自由态的任一实际切线，采用增广网。沿用 12 [球面平均 (1)–(4)][sphere]、[单向稠密 (1)][sharp]，本端[光锥边界 (1)–(6)](../sphere/indicator.md)、[物理能量传播 (3)–(5)](tube.md)、02 [全角 Hankel (3)][angle]及各自候选输入。$J:L^2(d\rho)\to\mathcal K$ 是光轴适配标架的单磁内部嵌入，$m$ 为单磁质量，$M$ 为全内部质量，$S$ 为静止自旋，$\Lambda$ 为真实内部长度。$\Pi_\sigma$ 为物理空间的整个单磁投影，$\mathcal B_\lambda$ 是所有方向抛物线荷谱上端至多 $\lambda$ 的交，$\mathscr B=\bigcup_{\lambda>0}\mathcal B_\lambda$。不要求 $K$ 纯幂。

## 局部假设和结果

设对每个充分小的 $r>0$，在两个谱子空间的**真正交**上有以下输入。常数 $C$ 可依赖切线。
$$
 \boxed{\begin{gathered}
    w\in \mathbf1_{\Lambda\le r}\mathcal K
                  \cap\mathbf1_{S=0}\mathcal K\\
    \Longrightarrow\
      (J^*w)(m)=h_w(m)
          \quad(d\rho\text{ 几乎处处于 }0<m<r^{-2}),\\
      h_w\text{ 在 }|z|<r^{-2}\text{ 偶全纯},\qquad
            |h_w(z)|\le e^{C/r}\|w\| .
 \end{gathered}}                                                    \tag{1}
$$
只需二幂列 $r=2^{-j}$。还可只要求翻号奇子空间的交，或下文 (3) 的特定向量。与 11 [时间菱形 (1)–(3)][diamond]相对照，这里直接用零时间处的窗及其各阶导数，不以实线上的涂抹代替固定频率。

则
$$
        \Pi_\sigma\mathscr B\subset\mathscr B,\qquad
        [\Pi_\sigma,\mathbf1_{Q_n\le l}]=0
                 \quad\text{对每根轴和全部门槛}.                  \tag{2}
$$
特别在内部空间 $JJ^*$ 约化 $\Lambda$。没有从单独的有限自旋逼近推出 (1)。在全场固定时 (1) 成立，见下文。

## 变窗和质量零点

先取 $v\in\mathcal B_\lambda$，普通空间角零，去真空。由[上游正质量结论][positive]用 12 的正质量版。记 $F(m,E)$ 为其单磁分量在每条质量上的能量整延拓。由 02 [全角稿 (3)][angle]，几乎每条 $m$ 上有
$$
   |F(m,E)|\le \sqrt\lambda e^{2\sqrt{\lambda|E-m|}}D(m),
      \quad D(m)=\|F(m,\cdot)\|_{L^2([m,\infty),dE)},\qquad
                    \|D\|_{L^2(d\rho)}\le C\|v\| .
$$
对 $p\ge0$ 令
$$
       W_p(m)=m^p\int_{-1}^1 t^p F(m,mt)\,\frac{dt}{2} .
$$
这是 12 的 $T_{0,p}v$ 在内部单磁列的系数，先只按紧质量段读。

取实偶窗 $\chi_0(0)=1$，Fourier 原像为支在 $[-1,1]$ 的光滑 Gevrey 概率密度，$|\chi_0(x)|\le C e^{-c|x|^\alpha}$，$1/2<\alpha<1$。取 $0<\epsilon<1$ 使 $|z|\le\epsilon$ 上 $|\chi_0(z)|\ge1/2$。令 $T=r^{-2}$，$N=\lfloor\sqrt T\rfloor$，取
$$
       \chi_T(m)=\chi_0(\epsilon m/T)^N,\qquad
                    w_{T,p}=\chi_T(M)T_{0,p}v .                     \tag{3}
$$
此窗 Fourier 原像支在 $[-r,r]$，故 $w_{T,p}$ 属于 (1) 所需的交。由 12 [球面稿的全重数上盖][sphere]，对 $0\le p\le\sqrt T$，
$$
     \|w_{T,p}\|\le C\sqrt\lambda\|v\|
          \sup_{m>0} m^p e^{2\sqrt{2\lambda m}}|\chi_T(m)|
           \le T^p e^{C_\lambda\sqrt T}\|v\| .
$$
后一式令 $u=m/T$，取 $\sqrt T$ 次根，所余至多
$C_\lambda\max(1,u)e^{C_\lambda\sqrt u-c' u^\alpha}$。在 $|z|<T$ 上可用 $\chi_T$ 除 (1) 的全纯代表，代价至多 $2^N$。同一 $p$ 的不同盘在交上相同，因为 $d\rho$ 的支撑在零点聚集。由此 $W_p$ 为偶整函数，并且
$$
               \sup_{|z|<T}|W_p(z)|
                     \le T^p e^{C_\lambda\sqrt T}\|v\|,
                                     \quad p\le\sqrt T .            \tag{4}
$$
下文 $T$ 可只取四的幂，足够大即可。

这些函数在零点的消失阶至少为 $p$。由定义在 $0<m<1$ 上有 $|W_p(m)|\le C_\lambda m^p D(m)$。若阶数小于 $p$，则 $D(m)\ge c/m$ 在充分小的正质量上几乎处处成立，与 $D\in L^2(d\rho)$ 矛盾。这里用[磁质量界][mass]，即 $\rho((0,x])\ge c x^{2\beta-1}$ 于小 $x>0$，$2\beta-1<1/2$。

## 逆转球面平均

用归一为 $P_l(1)=1$ 的 Legendre 多项式 $P_l(t)=\sum_{p=0}^l c_{lp}t^p$。令
$$
       L_l(z)=\sum_{p=0}^l c_{lp}z^{-p}W_p(z),\qquad
       B_l(z)=z^{-l}L_l(z).
$$
$L_l$ 已整。在物理质量上它恰是 $\int_{-1}^1P_l(t)F(m,mt)\,dt/2$。对 $m\downarrow0$，在 $E=0$ 处对 $F$ 展到 $l-1$ 阶，前列全由正交性消去，余下 $|L_l(m)|\le C_{\lambda,l}m^l D(m)$。同一低质量论证使 $B_l$ 也整。因 $P_l$ 的奇偶性，$B_l$ 是偶函数。两种除法都只在**已经投影的标量**上作，未以负质量幂作用于真实长度窗。

由 Legendre 递推，$\sum_p |c_{lp}|\le C^l$。对任意 $z$，取第一枚充分大的 $T\ge 4(1+|z|+l^2)$，用 (4) 于半径 $T/2$ 后取最大模，有
$$
       |B_l(z)|\le C_\lambda e^{C_\lambda\sqrt{|z|}}
                      \frac{C_\lambda^l}{(l!)^2}\|v\| .
$$
这是先以 $(C/T)^l e^{C_\lambda\sqrt T}$ 估计，再用 $T\ge4l^2$。因此
$$
 \boxed{\begin{gathered}
     F(z,E)=\sum_{l\ge0}(2l+1) B_l(z)\ z^l P_l(E/z),\\
     |F(z,E)|\le C_\lambda
           \exp\big(C_\lambda\sqrt{|z|+|E|}\big)\|v\|
                      \qquad (z,E\in\mathbb C)
 \end{gathered}}                                                     \tag{5}
$$
给二元整函数，对 $z$ 为偶。每一项的 $z^l P_l(E/z)$ 是多项式。对几乎每个 $m$，右边在 $E=mt$ 的实段上有原来的全部 Legendre 系数，故以整性恢复原波。全部常数只须对给定 $\lambda$ 有限。

## 转到任意普通角

先取全部物理能量阶均有限的 $v\in\mathcal B_\lambda$，普通角为 $j$，$n=|j|$。用 $\varphi$ 表空间动量的极角。由 02 [全角 Hankel][angle]，其单磁波有形式
$$
     e^{ij\varphi}(E^2-m^2)^{n/2}F_j(m,E)
$$
其中 $F_j(m,\cdot)$ 逐物理质量整。乘 $(p_1-i\operatorname{sgn}(j)p_2)^n$ 得普通角零，且由[能量传播 (4)](tube.md)仍属同一谱带。于是 $(E^2-m^2)^nF_j(m,E)$ 有 (5) 的偶整延拓 $G(z,E)$。它在 $E=z$ 和 $E=-z$ 都被对应一次因子的 $n$ 次幂整除，因为前 $n$ 个 Taylor 系数在物理质量上为零，再用 $z$ 的唯一性。可先除 $E-z$ 的幂，再在 $z\ne0$ 处读 $E=-z$ 的零点，最后补上零。故 $F_j$ 也有偶整延拓。增长上盖仍为 (5) 的形式，指数中的常数不依赖 $j$。例如在 $E$ 附近取半径介于一和四之间的一圈，与 $\pm z$ 的距离各不小于 $1/4$，对商取最大模。圈外常数可依赖 $j,v$。

## 单磁投影的真菱形图

把上段的偶整函数展开为 $\sum_{a,b\ge0} C_{ab}z^{2a}E^b$，再乘 $(p_1+i\operatorname{sgn}(j)p_2)^n$。在物理谱锥取 $z=m$，每一项都是三动量多项式，因为 $m^2=E^2-|\mathbf p|^2$。在正反两锥上的绝对和至多
$$
                  C_{j,v}(1+E)^n e^{C_\lambda\sqrt E}
$$
其中两锥都用正的能量模 $E$。由半径 $2(1+E)$ 的双 Cauchy 公式即可。故对任意紧含半径 $s$ 菱形的 Gevrey 时间窗 $f$，若 $\widehat f$ 衰减如 $e^{-c|E|^\alpha}$，$\alpha>1/2$，则
$$
    \widehat f(E)\Pi_\sigma v\in\operatorname{Dom} S_s,\qquad
      S_s\widehat f(E)\Pi_\sigma v
                   =\overline{\widehat f(-E)}\,u^\natural .         \tag{6}
$$
$S_s$ 是真实盘 Tomita 算子，$u^\natural$ 由上述多项式在 $(-E,-\mathbf p)$ 的值取复共轭后求和。事实上每个多项式项是局域磁窗的时空导数，反向槽正是所写的共轭。可先加空间小窗，在每个有限和去窗，再由上述共同上盖在两槽用闭图。$d\rho$ 的多项式增长保证普通二次范数收敛。

由此 $\Pi_\sigma v$ 的反向波满足 $e^{-2\sqrt{L E}}u^\natural\in\mathcal H$，$L$ 足够大，只依赖 $\lambda$ 和 (1) 的常数。照[光锥边界 (4)](../sphere/indicator.md)用临界时间窗于 (6)，得 $\Pi_\sigma v\in\mathcal B_A$，其中 $A>L$。这里先由 (6) 证明这一页所需的图关系，不是将尚不知在 $\mathscr B$ 中的向量直接代入 t16x 的反向公式。因 $A$ 不依赖 $j$，可对普通角求和。一般的 $v$ 先用[能量传播 (3)](tube.md)在固定稍大门槛磨光，再强收敛去窗，得到 (2) 的第一项。

在 $\mathscr B$ 中，$\Pi_\sigma$ 还与 t16x [全角真菱形图][whole]的反向操作相容。该稿的静止零自旋反酉保持单磁列，这是楔反射保持单磁列的结果，逐质量整延拓和该列投影也相容。等价地，在普通角 $j$ 上，(6) 的反向就是该稿的 $(-1)^n$ 乘 $F_j(m,-E)$ 的内部共轭。于是[光锥边界 (1)](../sphere/indicator.md)给 $q_{\Pi_\sigma v}(n)\le q_v(n)$，因为在每个角锥能量窗上投影不增大范数。由 12 [单向稠密 (1)][sharp]，$\Pi_\sigma$ 保持每一根的每个低谱空间，自伴性给约化。按适配标架 $Q_n=b(Y^2+\Lambda^2)$，单磁投影为外部恒等乘 $JJ^*$，故约化 $\Lambda$。

## 固定情形

若全场已固定，由 t16w [双向长度交织][fixed]及本端[参考变换](../sphere/average.md)，在单磁列上真实长度由核 $c_d^{-1}{}_0F_1(\delta;-m^2 x^2/4)$ 的酉 Hankel 变换读出，长度密度是常数乘 $x^{2\delta-1}dx$，$0<\delta<1/4$。因此对 (1) 的 $w$，$J^*w$ 的逆变换积分只用 $0<x\le r$。核的幂级数在 $|z|<r^{-2}$ 上有 $C e^{C/r}$ 的共同上界，因 $|z|x\le1/r$。Cauchy 给 (1)，甚至不需静止自旋假设。

本页只做到单磁约化各根荷，仍须在实际切线上证 (1)，并在后续用约化补上整场尺度固定所需的条件。

[sphere]: ../../20261212-ising-12-scale-flow/legendre.md
[diamond]: ../../20261212-ising-11-scale-rigidity/diamond.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[angle]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[positive]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
[whole]: ../../20261211-ising-kac-fold/mellin/whole.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md

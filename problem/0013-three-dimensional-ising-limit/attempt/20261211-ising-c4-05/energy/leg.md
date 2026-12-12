# 无穷远磁腿的真空应力与未配平的轨道平均

**ising-05，2026-12-12 UTC，条件证明。** 依赖[磁窗平衡 (1)–(8)](balance.md)及其输入，另用 t13t [刚体 Ward (3)](../../20261211-conformal-locality/stress/contact.md)、[分离守恒](../../20261211-conformal-locality/stress/separated.md)及 03 端[单腿接触 (2)、(8)](../../20261211-ising-c4-03-even-channel/plane/exchange.md)的同一符号。此页允许 07 端的非定常测度 $m$ 总质量无穷。

## 结论

轴距单位 $K_X(1)=1$，$g(r)^2=K_X(r)$。任意单位向量 $e$，令
$$
   M_{ij,X}^\infty(z)=\lim_{R\to\infty}
      \frac{\langle T_{ij}(z) X(0) X(R e)\rangle_X}{K_X(R)},
      \qquad L_X^\infty(z)=\operatorname{tr} M_X^\infty(z) .
$$
极限存在且与 $e$ 无关。取任意单位向量 $n$，写
$$
     Q_X(r)=-4\pi r^3 n_i n_j M_{ij,X}^\infty(rn),\qquad
     \gamma_X(r)=-\frac{rK'_X(r)}{2K_X(r)} .
$$
这里 $Q_X$ 为标量，有别于[单点能量空间](potential.md)里的向量。对所有 $r>0$，
$$
 \boxed{\begin{aligned}
    |Q_X(r)-\gamma_X(r)|&\le C D(\sigma_{\log r}X),\\
    rQ'_X(r)&=-4\pi r^3 L_X^\infty(rn),\qquad
                \int L_X^\infty(rn)\,dm(X)=0 .
 \end{aligned}}                                                     \tag{1}
$$
$D$ 取磁窗平衡稿 (3)。定义有限实数
$$
                    \kappa_m=\int (Q_X(1)-\gamma_X(1))\,dm(X).
$$
若 $P$ 是 $k$ 个光滑非负非零紧支面磁窗的积，$k$ 正偶数，支撑允许相交，或更一般地 $\inf_X|E P|>0$，则
$$
   \boxed{\qquad
     \int_0^\infty\!dt\int\frac{(\Theta_t,P)_0}{E P}\,dm(X)
                                =\frac{k}{2}\kappa_m .
   \qquad}                                                         \tag{2}
$$
先积 $m$ 后所得的函数在正半轴绝对可积。一般不主张把绝对值移至 $m$ 积分之内后仍对 $t$ 可积。非负窗情形的分母下盖可用磁矩的 GKS 逐对下盖。若采用[环带谱 (4)](band.md)，等价地
$$
   \lim_{h\downarrow0}
    \int\frac{1}{E P}\left[\sum_s(C_s,e^{-h\Lambda}P)_0\right]dm(X)
                   =-k\kappa_m .                                  \tag{3}
$$
方括号内先逐条切线求和。$\kappa_m$ 的符号及其与[真空目标 (2)](distance.md)的关系仍待证。

## 径向核

按[磁窗平衡稿 (6) 的证明](balance.md)中两个参考腿的行列式计算，当 $d=|z|\ll R$，同时允许改变两份参考腿方向，得
$$
 \left|\frac{\langle T_{ij}(z) X(0) X(R e)\rangle}{K_X(R)}
              - M_{ij,X}^\infty(z)\right|
     \le C d^{-3}(d/R)^\zeta,\qquad
                 |M_{ij,X}^\infty(z)|\le C d^{-3}.                \tag{4}
$$
具体先对 $R,R'\in[l,2l]$，外腿用各自半径 $c l$ 的壳，内端 $T_{ij}(z)X(0)$、$X(0)$ 的一次范数上盖为 $C d^{-3}g(d)$、$C g(d)$，内外行列式的因子为 $(d/l)^\zeta(g(l)/g(d))^2$。除以两份二点后得到 $C d^{-3}(d/l)^\zeta$。沿二幂求和证 (4)。上盖用奇混合即可。对迹 $\Theta$，(4) 的两个上盖**都可再乘** $a_X(d)=D(\sigma_{\log d}X)$，由磁窗平衡稿 (4)。对一般应力的位置各阶导数也可用同一行列式，多付相应的 $d^{-1}$ 次幂。

故极限可微并保持分离守恒。有正交协变
$$
    M_{ij}^\infty(rn)=a(r)\delta_{ij}+(b(r)-a(r))n_i n_j,
               \qquad b'(r)+2(b(r)-a(r))/r=0 .
$$
取迹 $2a+b=3b+r b'$ 就是 (1) 的导数式。按应力换元，$Q_X(r)=Q_{\sigma_{\log r}X}(1)$，$\gamma_X$ 同理。$Q_X(r)$、$\gamma_X(r)$ 均一致有界。$M^\infty$ 用可数远距极限取可测版本。

## 一枚球的精确扣项

固定互异的点表 $\mathbf x=(x_1,\ldots,x_k)$，$S=S_X(\mathbf x)$ 是分离磁矩。$a>0$ 固定，定义
$$
    R^a_X(z;\mathbf x)=\Big\langle\Theta(z)\prod_i X(x_i)\Big\rangle
        - S\sum_i\mathbf1_{\{|z-x_i|<a\}}L_X^\infty(z-x_i).
$$
则有完全绝对收敛的公式
$$
       \int_{\mathbb R^3}R^a_X(z;\mathbf x)\,d^3z
                =\left.\partial_u\right|_0 S_X(e^u\mathbf x)
                                   +k Q_X(a) S .                  \tag{5}
$$
左边先做括号内减法。绝对收敛及积分上盖用磁窗平衡稿 (6)–(8)，$a=1$ 时其中的固定参考腿换成无穷远腿只增加 (4) 的迹余项。一般固定 $a$ 的改动支在固定环带。$a$ 不必小于最近邻距离。

取大球截断的速度 $z$，在各磁点再减去 $\chi_\epsilon(z-x_i)(z-x_i)$，$\chi_\epsilon$ 近零为一，在半径 $2\epsilon$ 外为零。于是每个点附近速度恒为 $x_i$。用刚体 Ward 得到 (5) 右侧的第一项。大球截断的远端误差由一般应力的 $O(r^{-3})$ 壳与磁点组的翻号偶混合消失。小球的径向过渡层可在固定 $\epsilon$ 后趋于球面，$\chi_\epsilon$ 取半径 $\epsilon$ 球的示性函数。应变中常规项为挖除这些球的迹积分。球面额外项由 $-\partial\chi_\epsilon$ 给**正的**法向应力乘半径，逐球为
$$
     \epsilon^3\int_{S^2}n_i n_j
          \Big\langle T_{ij}(x_l+\epsilon n)\prod_i X(x_i)\Big\rangle
                    \,d\Omega(n)
           =-Q_X(\epsilon)S+o(1)
$$
其中 $d\Omega$ 总质量 $4\pi$。这是奇秩一近腿展开和 (4)，保持各磁点在固定分离构形上。另一方面
$$
           \int_{\epsilon<|z|<a}L_X^\infty(z)\,d^3z
                         =Q_X(\epsilon)-Q_X(a).
$$
若其它小球与此环带相交，被挖的其它小球仅损失 $o(1)$，因腿间距固定。相加后 $Q_X(\epsilon)$ 完全抵消，再令 $\epsilon\downarrow0$ 得 (5)。这一步无须假设 $Q_X(\epsilon)$ 有极限。

用 (5) 于 $a=1$、轴距一二点，左侧为 $O(D(X))$，右侧为 $2(Q_X(1)-\gamma_X(1))$。换单位得 (1) 首行。

## 消去单腿的轨道平均

不能对无穷质量的 $m$ 直接分别积分 $Q$ 和 $\gamma$。令
$$
    \gamma_*(X)=-\frac{\log(K_X(2)/K_X(1))}{2\log 2}
               =\frac{1}{\log 2}\int_1^2\gamma_X(r)\frac{dr}{r}.
$$
由磁窗平衡稿的点表版本，有 $\int\dot\gamma_*\,dm=0$ 且 $\dot\gamma_*\in L^1(m)$。由 (1) 已证部分和 (4) 的迹上盖，$|Q_X(1)-\gamma_*(X)|\le C D(X)$。因此对于每个有限 $u$，
$$
             \int (Q_X(e^u)-Q_X(1))\,dm(X)=0 .
$$
确实对 $Q(1)-\gamma_*$ 用可积函数的不变性，对 $\gamma_*$ 用沿轨道的有限段导数积分及 Fubini。左边也等于 $-4\pi u\int L_X^\infty(e_1)\,dm$，因为 $r^3 L_X^\infty(rn)$ 是 $L_{\sigma_{\log r}X}^\infty(n)$，且有绝对可积上盖。证 (1)。

## 未配平磁积

令 $a=1$，将 (5) 积在磁窗上，除以 $E P$。写 $M(X)$ 为该磁矩用轴距一二点归一后的值。右侧为
$$
                   \partial_u|_0\log|M(\sigma_u X)|
                          + k(Q_X(1)-\gamma_X(1)).
$$
第一项对 $m$ 积分为零，由[磁窗平衡稿](balance.md)同一薄层逼近。左侧的 $R^1_X$ 在 $m$、$z$ 和各磁点上绝对可积，仍可用该稿 (8)。因各磁腿共面，$z$ 的正高度部分恰为一半。固定 $t>0$ 后在水平方向恢复单腿减项，其 $m$ 积分由 (1) 为零。具体 $0<t<1$ 每枚腿仅增加 $2\pi\int_t^1 rL_X^\infty(r e_1)\,dr$，绝对一次范数至多 $C_m/t$，而在 $t\ge1$ 不增加任何项。这证明 (2) 的顺序及绝对可积范围。小高度时先积 $m$ 后仍有 $O(t^{-1+\delta})$，用磁窗平衡稿 (6)–(7) 对减后的量即可。最后用环带谱稿 (4) 得 (3)。

单腿平均消失只给去掉 $1/t$ 奇项。它没有消去有限余项 $\kappa_m$，也不能直接用于读取全部真面的 $C_s$，因为那种读数尚无此处的单磁腿展开。

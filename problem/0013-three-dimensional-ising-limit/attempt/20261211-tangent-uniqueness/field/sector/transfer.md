# 临界角的三枚实源插值

使用[反向转动 (3)](curve.md)、[去掉外腿的六点 (1)](../wedge/six.md)及[首根对偶稿](../../../20261211-scale-rigidity/capacity/dual.md)的候选输入。这里的 $Q$ 是固定原格或任一实际切线的远端磁荷，$L(f)=\int f$。原格求和、切线体积分，非负窗有界紧支，允许改变切线的单位。设
$$
       f=f_++f_-,\quad f_\pm\ge0,\qquad
       Z_\theta(f)=e^{\mathrm i\theta} f_+
                        +e^{-\mathrm i\theta} f_-,
       \qquad M_f(\theta)=\frac{\Re Q(Z_\theta(f))}{\cos\theta} .
$$
下标 $f$ 也记录两份分解，子源 $g\le f$ 表分别取 $g_\pm\le f_\pm$，并以 $g=g_++g_-$ 记总和，不要求两份互斥。记
$$
 \begin{aligned}
     P_3(f)&=-[r^3]Q(r f),& P_5(f)&=[r^5]Q(r f),\\
     J(f)&=P_3(f)-P_3(f_+)-P_3(f_-),\\
     J_\theta(f)&=(1-4\sin^2\theta)P_3(f)+4\sin^2\theta\,J(f).
 \end{aligned}
$$
前两项分别与三次直径能量 $E_3(f)$ 及[五次能量](../wedge/six.md) $E_5(f)$ 可比。$P_3$ 核逐点与三标直径处的二点可比，故 $J$ 与至少用到一次两种标签的相应混合能量可比，系数均非负。

## 结论

对 $0\le\theta\le\pi/6$，存在与角度、形状、强度无关的模型常数 $c,C>0$。任意 $g\le f$ 满足
$$
 \boxed{\ \begin{aligned}
 M_f(\theta)&\ge L(g)-J_\theta(g)-C E_5(g)+c Q(f-g),\\
 M_f(\theta)&\le L(g)-J_\theta(g)+C E_5(g)+C Q(f-g).
 \end{aligned}\ }                                                    \tag{1}
$$
所以在临界角 $\pi/6$ 处正好只保留三次项中两种标签都有的部分。下界的余源给正增量，代价是 $E_5(g)$。取 $g=f$ 不需要对强度作任何限制。

## 在实轴上丢一个子源的费用

第一步是
$$
            Q(f)-Q(g)\ge c Q(f-g)-C E_5(g).                          \tag{2}
$$
写 $K$ 为二点，$V_g(x)=\iint K(d(x,y,z))g(y)g(z)\,dy\,dz$，其中 $d$ 是三点直径。记 $E_3(a,b,c)$ 为该核的三线性型，$E_5(g)=\int V_g^2 g$。按[三次容量 (1)](../../../20261211-scale-rigidity/capacity/energy.md)及[连续版本](../../../20261211-scale-rigidity/capacity/continuum.md)，可取 $u\le f-g$ 使 $L(u)\ge c Q(f-g)$ 且 $E_3(u)\le L(u)$。

对任意固定 $\delta>0$，
$$
          E_3(g,g,u)\le\delta L(u)+C_\delta E_5(g),\qquad
          E_3(g,u,u)\le C\big(L(u)+ E_5(g)\big).                    \tag{3}
$$
为证第一式，取 $g_*=g\,\mathbf1_{\{V_g\ge c_0\delta\}}$。有逐点界
$$
                     V_g(x)\le\delta/2+ V_{g_*}(x).
$$
确实，把 $V_g(x)$ 中的对 $(y,z)$ 按 $d=d(x,y,z)$ 从大到小排列。一对若满足大于等于 $d$ 的全部贡献至少为 $\delta/2$，则 $V_g(y),V_g(z)\ge c_0\delta$。因为对这些直径更大的对，中心移到 $y$ 或 $z$ 后相应直径至多加倍，用二点的定倍程下盖即可。其余对在从大到小的最初一段，总贡献至多 $\delta/2$，同径层统一保留或删掉。这个论证也适用于含原子的格测度。再由[二幂盒 Hölder](../../../20261211-ising-c4-10-replica-coupling/tilt/order.md#选择子窗)，
$$
    E_3(g_*,g_*,u)\le C E_3(g_*)^{2/3} E_3(u)^{1/3},
       \qquad E_3(g_*)\le (c_0\delta)^{-1} E_5(g).
$$
用 Young 即得第一式。第二式由
$E_3(g,u,u)^2\le C E_3(g,g,u)E_3(u)$
与第一式在 $\delta=1$ 得出。该 Cauchy 界可将 $K(d)$ 换成 $\sum_j K(2^j)\mathbf1_{d\le 2^j}$，原格从单位尺度起。每层用半开二幂盒扩大固定倍后对三个质量的乘积求和，两向可比，因为每组三标被固定倍半径的格盒覆盖，且每层重数有界。逐扩盒及层 Cauchy 即可。

按实轴正实部表示逐项有
$$
     L(h)-P_3(h)\le Q(h)\le L(h)-P_3(h)+P_5(h).
$$
在第一端取 $h=g+\epsilon u$，第二端取 $h=g$。因此
$$
 Q(f)-Q(g)\ge\epsilon L(u)-C\left(
   \epsilon E_3(g,g,u)+\epsilon^2 E_3(g,u,u)+\epsilon^3 E_3(u)+E_5(g)
                          \right).
$$
先固定小的 $\delta$，再固定小的 $\epsilon$，由 (3) 即得 (2)。

## 正测度的一次和二次差商

用[反向转动 (3)](curve.md)的测度，定义 $B_f(y)=\int(1-y\lambda)^{-1}\,d\nu_f(\lambda)$，$y<1$。则
$$
 B_f(\sin^2\theta)=M_f(\theta),\qquad B_f(0)=Q(f),\qquad
 B_f(-R)=\frac{Q(e^r f_+ + e^{-r} f_-)+Q(e^{-r}f_+ + e^r f_-)}
                    {2\cosh r},\qquad R=\sinh^2 r.
$$
对任意 $R\ge0$，实轴次可加、单调及强度凹性给
$$
                   0\le B_f(-R)-B_g(-R)\le2 Q(f-g).                \tag{4}
$$
确实各余源被 $e^{|r|}(f-g)$ 盖住，且 $e^{|r|}/\cosh r\le2$。

由余项 $P_5$ 的界，对任意固定 $R$，
$$
   B_g(-R)=L(g)-P_3(g)-4 R\big(P_3(g_+)+P_3(g_-)\big)
                                    +O_R(E_5(g)).                    \tag{5}
$$
同色三项的倍率是 $\cosh(3r)/\cosh r=1+4R$，混合的倍率为一。这里只在实源上用了五次展开。

写 $y=\sin^2\theta\in[0,1/4]$。对 $R>0$ 置 $A_R=(B_f(0)-B_f(-R))/R$。有
$$
       B_f(y)\ge B_f(0)+y A_R .
$$
右端由 (4)–(5)、(2) 至少为
$$
       L(g)-J_\theta(g)+(c-2y/R)Q(f-g)-C_R E_5(g).
$$
固定 $R$ 充分大便证明 (1) 首式。

另一侧只需 $R=1,2$。由于 $0\le\lambda\le1$，
$$
 \begin{aligned}
 B_f(y)-B_f(0)-y A_1
      &= y(1+y)\int\frac{\lambda^2\,d\nu_f}
                              {(1-y\lambda)(1+\lambda)}
       \le 4 y(1+y)(A_1-A_2).
 \end{aligned}
$$
确实 $A_1-A_2$ 的核为 $\lambda^2/((1+\lambda)(1+2\lambda))$。由 (4)–(5)，$A_1-A_2\le C(E_5(g)+Q(f-g))$。再用于 $B_f(0)+y A_1$ 即得 (1) 次式。该差商不假定实源交叉增量能保序地延拓到复源。

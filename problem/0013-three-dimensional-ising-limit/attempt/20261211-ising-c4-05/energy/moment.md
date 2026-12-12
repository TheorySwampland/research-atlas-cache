# 三点核的二次权与迹的法向一次矩

**ising-c4-05，条件证明。** 用[仿射消去 (1)](affine.md)、[三点融合 (1)](fusion.md)、[伸缩稿 (4)](trace.md)、[磁窗通量 (1)–(2)](profile.md)和 ising-c4-03 [分离双通量 (1)–(2)](../../20261211-ising-c4-03-even-channel/plane/pair.md)。任取一条实际磁切线。面权 $f,g$ 光滑紧支，支撑相距正，令 $C(f,g)=C_{33}(f,g)$ 为所引分离双通量的二次极限。记
$$
 W(q,t)=E[T_{33}(q,t)\mid\xi],\qquad
 T_{ij}(q,t)=\int q(z)T_{ij}(z,t)\,d^2z.
$$
取 $q(z)=|z|^2/2$，对 $t>0$ 设
$$
    H(t)=\langle C(f,g), W(q,t)\rangle,\qquad
    B(t)=\int\langle C(f,g)\,\Theta(z,t)\rangle\,d^2z.
$$
无穷远水平均按固定形状径向光滑截断取极限。以下给出同一有号量的三种算法，
$$
 \boxed{\begin{aligned}
   \int_0^\infty t B(t)\,dt&=\lim_{t\downarrow0}H(t)
        =\iint f(x)g(y)R_X(|x-y|)\,d^2x\,d^2y ,\\
   R_X(|x-y|)&=\tfrac12\,\mathrm{pv}\!
       \int (z-x)\cdot(z-y)\,N(x,y,z)\,d^2z,\\
   |R_X(r)|&\le C r^{-5}.
 \end{aligned}}                                                    \tag{1}
$$
主值按 $x,y$ 两处各自同心截断，$N$ 取[三点稿 (5)](triple.md)。$t$ 积分绝对收敛。若该切线有尺度律，则 $R_X=0$ 几乎处处。此处不主张逆命题。

## 有限的第三份权

先以任意光滑紧支实权 $a$ 代替 $q$，写 $H_a(t)$。若 $a$ 的支撑离 $f$ 有正距，则
$$
 H_a(t)=-\lim_{s\downarrow0}
     \int f(x) e_x(T_{33}(a,t),T_{33}(g,s))\,d^2x .
$$
由[双通量 (2)](../../20261211-ising-c4-03-even-channel/plane/pair.md)有 $L_f W(g,s)\to-C(f,g)$ 于二阶空间，故等号成立。对固定正距及固定权，按[三点稿 (1)](triple.md)及其证明，$H_a(0)=\lim_{t\downarrow0}H_a(t)$ 存在，误差 $O(t^\kappa)$，且
$$
                  H_a(0)=-\int f(x)V_x(g,a)\,d^2x .
$$
一般 $a$ 写为两份，分别与 $f,g$ 分离，后一份交换 $f,g$ 再应用。代入[仿射消去式 (1)](affine.md)，得
$$
 H_a(0)=\iint f(x)g(y)\,
     \mathrm{pv}\!\int
     [a(z)-\lambda_x a(x)-\lambda_y a(y)] N(x,y,z)\,d^2z\,d^2x\,d^2y ,
                                                                    \tag{2}
$$
其中 $\lambda_y=(y-x)\cdot(z-x)/|x-y|^2$，$\lambda_x=1-\lambda_y$。确实对于离 $f$ 正距的那份，$a(x)=0$，在仿射消去式中交换另外两个位置平均后得到 $a(z)-\lambda_y a(y)$。这一步先在三对位置都删去半径 $\epsilon$ 的圆盘后进行。$z$ 趋向 $x$ 时括号常数项为零，线性项对近端径向首项的积分为零，由[融合 (1)](fusion.md)余下各项局部绝对可积。$z$ 趋向 $y$ 时同理，故共同截断可去掉。

对 $a=q$，方括号是 $(z-x)\cdot(z-y)/2$。由[三点稿 (2)](triple.md)的上盖，距离 $r=|x-y|$ 固定后远端费用可按 $r^{-5}$ 求和。特别这里 $|z|\to\infty$ 时允许二次增长。近 $x$ 或 $y$ 的各个二幂环，半径 $u\ll r$，线性项同向平均后为零，余项费用至多 $C r^{-5}[(u/r)^\eta+u/r]$。故 (2) 的核给 (1) 所述主值与上盖。平移、正交不变性由[三点式 (3)](triple.md)给出，取同时具此对称的密度版本即可。

## 无穷远与高度导数

给 $q$ 取各个二幂环的固定光滑分割 $q_b$，远环半径 $b\gg1$，$\|q_b\|_\infty+b\|\nabla q_b\|_\infty\lesssim b^2$。取 $x\in\operatorname{supp} f$。当 $t\le b$，由[磁窗通量 (1)](profile.md)和[平方标定 (1)](square.md)，
$$
  e_x(T_{33}(q_b,t),T_{33}(q_b,t))^{1/2}\lesssim b^{-1/2}.
$$
将一端高度从 $t$ 改为更小正数时，相应**差向量**的同一能量半范数至多 $C b^{-1/2}(t/b)^\kappa$，由该稿 (2) 对 $\nabla q_b$ 的守恒积分。当 $t\ge b$，取应力点半径为 $c t$ 的壳代表，用小窗至该壳的二阶因子 $O((h/t)^{3/2})$ 和壳代表上盖 $O(t^{-3})$，得能量半范数至多 $C b^4 t^{-9/2}$。对 $e_x$ 用 Cauchy，另一侧 $T_{33}(g,s)$ 的相应范数一致有上盖。因此上述各式同样上盖 $|H_{q_b}(t)|$ 或相应的高度差。求二幂和可得
$$
        H(t)=H(0)+O(t^\kappa)\ (0<t<1),\qquad
        H(t)=O(t^{-1/2})\ (t>1).                                  \tag{3}
$$
大 $t$ 时固定紧集中的初始部分也用 $O(t^{-9/2})$ 估计。故 $H(0)$ 正是对 (2) 去掉远端截断所得的量。

说明求导。远环每作 $m\ge1$ 次高度导数，可直接以点应力壳导数 $C_m t^{-3-m}$ 代替原壳上盖。当 $t\ge b$ 时仍有界 $C_m b^4 t^{-9/2-m}$。当 $t\le b$ 时，用[磁窗通量 (2)](profile.md)的首式，壳导数按小格仍是翻号偶，额外支付 $C_m t^{-m}$。得
$$
       |H_{q_b}^{(m)}(t)|
             \le C_m b^{-1/2}(b/t)^{1-\kappa}t^{-m}.
$$
该式尚不足以单独求远环和。对 $m\ge1$ 先用一次守恒，将权换成 $\nabla q_b$，只须余下 $m-1$ 次高度导数。与上式相比多一因子 $t/b$，即有
$$
       |H_{q_b}^{(m)}(t)|\le C_m b^{-1/2}(t/b)^\kappa t^{-m}
                                                 \quad(0<t\le b).
$$
固定紧支的初始权先分两份各与一侧分离，相同估计对小 $t$ 取 $b=1$。因此 $t\downarrow0$ 有 $H^{(m)}(t)=O(t^{\kappa-m})$，$t\to\infty$ 有 $H^{(m)}(t)=O(t^{-1/2-m})$。

## 平面上的守恒

在固定正高度 $t$，以截断 $q\chi_R$ 计算 $H''(t)$，守恒将张量换成 $T_{ab}$，面权换成 $\partial_a\partial_b(q\chi_R)$，$a,b=1,2$。二阶导数截断误差只支在远环，幅度有界，按上节未使用守恒前的单层界乘 $R^{-2}$，费用 $O_t(R^{-3/2-\kappa})$。由[质量谱 (6)–(7)](../../20261211-conformal-locality/choice/comparison/mass.md)和换元，$\|W(\chi_R,t)\|_2\lesssim_t R^{-1}\sqrt{1+\log R}\to0$。故可以把两个切向分量的和换成迹，得
$$
                             H''(t)=B(t).
$$
上节的二次导数界给 $t B(t)$ 绝对可积，一次导数界及 (3) 允许分部积分。于是 $\int_0^\infty t H''(t)dt=H(0)$，证 (1)。有尺度律时分离应力无迹，故 $B(t)=0$。$R_X$ 只测到法向一次积分，未测到[伸缩稿 (6)](trace.md)的整份迹判据。

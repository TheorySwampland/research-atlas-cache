# 各阶极点的复参数区域

采用[全阶极点 (1)–(5)](../light/power.md)、[转移平方 (1)–(8)](invariant.md)、[异侧比较 (1)–(6)](switch.md)、[有限区间磁探测器 (1)–(5)](clip.md)及其候选输入。对任一实际切线 $X$，$K_X(1)=1$。取
$$
       m_X(q)=q^{-1/2}\sqrt{K_X(1/q)},\qquad
       \delta_+=\beta-1/2<1/4,\qquad q\ge2 .
$$
在[全阶极点稿](../light/power.md)中，$f$ 是实光滑紧支时空窗，$D$ 是有限个光滑紧支时空磁窗的有序积，每枚窗和 $f$ 严格类空，$D$ 不必自伴。外部平移相位 $au+bv-ky$，内积第二槽线性。仍写
$$
 \begin{gathered}
    A_q^{\rm c}=\mu(\cos qx),\qquad A_q^{\rm s}=\mu(\sin qx),\qquad
    V_q(z)=J_X[(m^2/q^2+z)^{-1}],\\
    w_q^\sigma(z)=ib\,\widehat f(a,b,k) A_q^\sigma V_q(z),\\
    F_q^\sigma(z)=\langle D^*\Omega,w_q^\sigma(z)\rangle
                 -\langle w_q^\sigma(\bar z),D\Omega\rangle ,
                        \qquad \sigma={\rm c},{\rm s}.
 \end{gathered}
$$
$m$ 是输入磁质量，$x$ 是内部横位置，$\sigma$ 在这里标余弦或正弦。

## 结论

在割平面 $\mathcal O=\mathbb C\setminus(-\infty,0]$ 令
$$
             \omega(z)=\frac1\pi\arccos\!\big(|1-z|-|z|\big).
$$
$\arccos$ 在 $[-1,1]$ 取值于 $[0,\pi]$。对任意紧集 $K\subset\mathcal O$ 和 $\eta>0$，
$$
 \boxed{\qquad
     |F_q^\sigma(z)|\le C_{K,\eta,f,D}\,
              m_X(q)\,q^{-\omega(z)/2+\eta}
        \le C'_{K,\eta,f,D}\,q^{\delta_+-\omega(z)/2+\eta},
                   \qquad z\in K .
       \qquad}                                                       \tag{1}
$$
常数按上游输入对实际切线一致。因而在以下开区内有局部一致的严格幂衰减，
$$
        |1-z|-|z|<\cos(2\pi\delta_+).
$$
实轴上是 $z>\sin^2(\pi\delta_+)$，包含 $z\ge1/2$。在 $[1,\infty)$ 上均可用任意衰减指数 $\nu<1-\beta$。

给定 $0<\nu<1-\beta$，任意
$$
            0<r<\cos^2\!\big(\pi(\delta_++\nu)\big)
$$
均可用作等虚度的圆盘半径。对 $j=1,2,\ldots$ 置
$W_{q,j}^\sigma=ib\,\widehat f A_q^\sigma J_X[(1+m^2/q^2)^{-j}]$，有
$$
 \boxed{\qquad
    |\langle D^*\Omega,W_{q,j}^\sigma\rangle
                        -\langle W_{q,j}^\sigma,D\Omega\rangle|
            \le C_{\nu,r,f,D}\,r^{1-j} q^{-\nu}.
       \qquad}                                                       \tag{2}
$$
常数独立于极点阶数。特别若 $j\le 1+c\log q$，$0\le c<\nu/\log(1/r)$，仍有共同严格幂。

## 实密度测试与正弦支

取任意固定紧区间 $I\Subset(1,\infty)$，实 $\chi\in C_c^\infty(\mathbb R)$ 支在 $I$。对每个 $\eta>0$ 有某个有限整数 $l$ 使
$$
  \left|\int\chi(d) F_q^\sigma(d)\,dd\right|
         \le C_{I,\eta,f,D}\|\chi\|_{C^l}\,
                          m_X(q)\, q^{-1/2+\eta} .                  \tag{3}
$$
这里固定[转移平方稿](invariant.md)中的 $R=K_{\rm mod}=q$、$c=1$，取 $1<c_1<c_2<\sqrt{\min I}$，相应横截断固定。实核的两岸用 $\varepsilon=\pm1$ 标记。纵窗取 $\delta_0$。对每个横切片沿用该稿的两个单频型 $B_{q,\pm q}^\varepsilon$，随对应的 $u,v$ 作平移后积分，简写为 $B_\pm^\varepsilon$。对实 $f,\chi$，
$$
      (B_+^\varepsilon)^*=B_-^\varepsilon,\qquad
      U^\varepsilon=\frac{B_+^\varepsilon+B_-^\varepsilon}{2},
      \qquad S^\varepsilon=\frac{B_+^\varepsilon-B_-^\varepsilon}{2i}
$$
中 $U^\varepsilon,S^\varepsilon$ 都是 Hermitian 型。求伴随时 $i[H,T]$ 给 $i[H^*,T^*]$，有侧核满足相反转移与复共轭相同，故不改变 $\varepsilon$。写 $V_\chi=\int\chi(d)V_q(d)\,dd$，按转移平方稿 (2)，四份真空腿的主项为
$$
 \begin{aligned}
       B_\pm^\varepsilon\Omega
                &\sim ib\,\widehat f(1-A_q^{\rm c}\mp i A_q^{\rm s}) V_\chi,\\
       U^\varepsilon\Omega&\sim ib\,\widehat f(1-A_q^{\rm c}) V_\chi,\qquad
       S^\varepsilon\Omega\sim-ib\,\widehat f A_q^{\rm s} V_\chi .
 \end{aligned}                                                       \tag{4}
$$
$\sim$ 表示在所需固定负图中差为 $O_N(\|\chi\|_1 q^{-N})$，$N$ 可任意大。特别正弦对应的是 $-w_q^{\rm s}$，不再乘一份 $i$。取伴随和读真空的次序在 (4) 一致。

下面核对[异侧比较 (2)–(3)、(6)](switch.md)用于 (4) 的费用。该稿 (1)、[同号倾楔及矩形 (3)–(4)](invariant.md)都对两个单频分别成立。严格类空的证明先在每个分片换符号及换倾角，再用有侧精确交换，最后对误差取绝对值。在这些步骤取两单频的半和或半差除以 $i$ 都不多付次数。在读真空两种次序时用的是 $U^\varepsilon,S^\varepsilon$ 的 Hermitian 性。

异侧比较 (1) 取 $K_{\rm mod}=q$，用该稿 (6) 后，在主矩形内两岸差仍保留
$C(1+B)^m q^{-1+\eta'}g_X(1/q)$，$B$ 为纵动量上界，$\eta'>0$ 可任意小。该稿 (2) 中写成 $q^{\beta-1+\eta}$ 的地方可保留这个实际磁因子。确实全部非中心片按 $r_0^{1-\delta_+/2}$ 求和，$r_0$ 是各自的法向宽度。同号倾转用任意逆幂。中心 $|u|\lesssim q^{-1}$ 一片的费用在输入小幂截断前为 $q^{-1+3\delta_+/2+\eta'}$，而
$$
        3\delta_+/2<3/8<\alpha_0,\qquad
         g_X(1/q)=\sqrt{K_X(1/q)}\ge c q^{\alpha_0},
                    \qquad\alpha_0>1/2
$$
由滑动下幂给出。先取 $\eta'$ 小于 $\eta/2$，再让主矩形中输入能量小幂足够小，即可在真空差取 $m_X(q)q^{-1/2+\eta}$ 的费用。

所有上盖对 $\chi$ 可以只付固定有限阶半范数的一次幂。具体将 $\chi$ 先限于该半范数单位球。实轴边值和任一固定阶导数用同一 Cauchy 核作用于 $\chi^{(j)}$，在奇点附近减掉常值，只多需一阶导数，离开支撑有通常的逆幂衰减。转移平方稿的反变换一次范数只需固定次导数。跳跃核直接含 $\chi((k^2-2\alpha\gamma)/q^2)$，按[异侧比较 (5)–(6)](switch.md)的归一坐标是固定盒内的光滑族。近区探测器和远区交换子的证明只要求相应时空窗的有限个 Schwartz 半范数共同有界。裁切步骤可在这同一单位球上作，不需其对窗本身线性。主频带、远区所需阶数及最终图阶只依赖几何和预先选的误差指数。于是 $\|\chi\|_{C^l}\le1$ 时有共同上盖，取 $l$ 足够大。最后对原来的型及配对用实线性作整体缩放，得所述一次幂。

余弦支中的恒等项 $ib\widehat f V_\chi$ 可换成
$ib\widehat f J_X1\int\chi(d)d^{-1}\,dd$，误差为 $O(q^{-2}\|\chi\|_1)$。这由正质量上 $|(d+m^2/q^2)^{-1}-d^{-1}|\le C_I m^2/q^2$ 与时空窗迅降而来。换后的项是实磁导数，类空配对差严格为零。对 (4) 应用上述交换子估计，得到 (3)。

## 从实段到两条割线

对紧集 $K\subset\mathcal O$，存在 $c_K>0$ 使 $|z+t|\ge c_K(1+t)$ 对 $z\in K,\ t\ge0$ 成立。故按[单磁谱 (1)](../light/scalar.md)及滑动幂，$V_q$ 在整个 $\mathcal O$ 上全纯，紧集上范数至多 $C_K m_X(q)$。具体在 $m\le q$ 用 $\rho_X([0,q])\le C m_X(q)^2$，在 $m\asymp 2^j q$ 上分母的 $2^{-2j}$ 支付谱质量的幂。外部 $b\,\widehat f$ 在 $db\,dk/b$ 的二次范数对每个输出质量一致有界，固定磁乘积给有界的两份真空向量。第二项取共轭参数与内积第一槽反线性相消。因而
$$
            |F_q^\sigma(z)|\le C_K m_X(q)
                                   \qquad(z\in K)                   \tag{5}
$$
且有任意固定阶导数的同一上盖。

任取 $I'\Subset\operatorname{int}I$，按[全阶极点稿 (5)](../light/power.md#分布估计)以实消矩窗作点值逼近。取 $\chi$ 的宽度 $q^{-\kappa}$，积分为一，前 $N$ 个正次矩为零。对 $F_q^\sigma/m_X(q)$ 使用 (3) 及 (5)，两项误差费用为
$$
          C q^{-1/2+\eta'+(l+1)\kappa}
                    + C_N q^{-(N+1)\kappa}.
$$
先定小 $\eta'>0$，再定小 $\kappa$ 及大 $N$，可得对任意 $\zeta>0$，
$$
       \sup_{d\in I'}|F_q^\sigma(d)|
              \le C_{I',\zeta}m_X(q) q^{-1/2+\zeta}.                \tag{6}
$$
对有界 $q$ 直接用 (5)。所以每个 $[d_0,d_1]\subset(1,\infty)$ 都可用 (6)，不要求常数在 $d_0\downarrow1$ 或 $d_1\uparrow\infty$ 保持有界。

## 显式调和测度

取固定 $d_0>1$，置 $z=d_0\sin^2(\pi w/2)$，$w=u+iv$。$0<u<1$ 的条带映到去掉 $(-\infty,0]$ 和 $[d_0,\infty)$ 的平面，右边界给 $z=d_0\cosh^2(\pi v/2)$。由
$$
        |z|/d_0=(\cosh\pi v-\cos\pi u)/2,\qquad
        |1-z/d_0|=(\cosh\pi v+\cos\pi u)/2
$$
可读出 $u=\omega(z/d_0)$，$|v|$ 由两式之和确定，$\Im z$ 决定 $v$ 的符号。右割线上的点取 $u=1$ 即可。

在矩形 $e\le u\le1,\ |v|\le T$ 上使用
$$
       G_q(w)=F_q^\sigma\big(d_0\sin^2(\pi w/2)\big)/m_X(q),
                \qquad 0<e<1,\quad T>1 .
$$
除右侧外的三边按 (5) 有共同常数上盖，右侧由 (6) 有 $C q^{-1/2+\zeta}$，$0<\zeta<1/2$。取调和函数
$$
      h(u,v)=\frac{u-e}{1-e}
         -\frac{\cos(u-(1+e)/2)}{\cos((1-e)/2)}
                      \frac{\cosh v}{\cosh T}.
$$
左边和上下边 $h\le0$，右边 $h\le1$。对 $\log |G_q|$ 用次调和最大原理，得
$$
             |G_q(w)|\le C_{d_0,e,T,\zeta}\,
                              q^{-(1/2-\zeta)h(u,v)} .
$$
对目标紧集 $K$，先取 $d_0$ 充分靠近一，使 $\omega(z/d_0)$ 与 $\omega(z)$ 一致接近。相应 $u$ 一致离零、$|v|$ 有上界。再取 $e$ 足够小、$T$ 足够大，使 $h$ 与 $u$ 在所需点上一致接近。最后取 $\zeta$ 小，得到 (1)。三次选择都可在 $q$ 之前完成，无需在负轴边界对质量预解式取模。

在 $|z-1|\le r<1$，有 $|1-z|-|z|\le2r-1$，左端实点取等。故 $\min\omega=(2/\pi)\arccos\sqrt r$。所取 $r$ 满足 $\min\omega/2>\nu+\delta_+$，(1) 给闭盘内的 $C q^{-\nu}$。以 Cauchy 公式取 $j-1$ 次 Taylor 系数，两个槽都有同一实号 $(-1)^{j-1}$，得到 (2)。

**范围**　(1) 是真空配对的全纯标量估计。(2) 在高阶极点和切线变化时保留明确代价。未得到整个算子的统一能量界、低质量强紧性或固定尺度系数的识别，未由此证明 Comparator C。

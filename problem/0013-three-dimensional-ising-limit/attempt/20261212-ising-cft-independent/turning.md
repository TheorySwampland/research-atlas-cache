# 第一处相切不能只来自较小的能量

承接[两级圆盘 (1)–(5)](disk.md)。本页在同一无量纲约定下结束反证。暂时仍同时采用 $1<v<10$ 上的[纯弹性和漏弧条件](arc.md)。记 $v_*=v_b$，$L_b(v_*)=R_*$。在 $r=L_b(v)$ 的点有一份根 $v$，另一份为 $T(v)=4v/(v-1)$。在 $v_*$ 处后者严格较大。这里不进入任何未知的双切口后方。

## 一次解析矩排除单侧阻挡

在[平移色散 (7)](symmetric.md)中固定足够大的正实 $x_0$，对 $x$ 求导消去减法函数。由该稿的最后一节，
$$
       \pi\partial_x A(x_0,r)=
                   \int_1^\infty
                      w(v,r)\mathscr D_b(v,r)\,dv,\qquad
       w(v,r)=-\frac{\partial_v y_b(v,r)}
                           {(x_0+y_b(v,r))^2}.
 \tag{1}
$$
这里 $A(x_0,r)$ 表示相应根上的原振幅。左侧用原 Martin 域，在 $r=R_*$ 的**两侧**都全纯，因 $x_0$ 预先取大，仍有一枚根接近 $-b$，其它两枚远离切口。右边等式先只取 $r<R_*$ 且充分靠近。按[圆盘末段](disk.md#最后一次扩张)，对 $v_*$ 周围任意充分小的闭段 $J$，移掉 $J$ 后的积分同样可全纯通过 $R_*$。因此
$$
                       H(r)=\int_J w(v,r)\mathscr D_b(v,r)\,dv
$$
可解析通过 $R_*$。注意在该段 $w$ 严格正且有固定下界。由[多项式 (2)](symmetric.md)求导，在 $v_*$ 这一根处
$$
      (v_*+b)\partial_v y_b(v_*,R_*)
             =(v_*-T(v_*))(v_*-u_*)<0,
                       \qquad u_*=1-v_*-T(v_*).
$$
对另一份根导数可能反号，所以前面必须先证明其余积分的解析余量。

对 $r_0<R_*$ 足够靠近且 $v\in J$，$r_0>B_b(v)$。于是
$d_k(v)=[z^k]\mathscr D_b(v,r_0+z)\ge0$，因为[Chebyshev 表示 (4)](symmetric.md)中的每项在自变量大于一时 Taylor 系数非负。可用 $T_n$ 的全部实零点在 $(-1,1)$ 及首系数为正核实。取 $m_k=\int_J d_k(v)\,dv$。$H$ 和权 $w(v,\cdot)$ 在共同邻域的系数模均有 $C^{k+1}$ 上盖，$w(v,r_0)\ge c>0$。在较小圆盘由 (6) 型积分界先逐项计算，再得
$$
               c m_k\le C^{k+1}
                       +\sum_{i<k} C^{k-i+1}m_i .
$$
归纳有 $m_k\le C_1^{k+1}$，常数不读 $r_0$。取小固定 $z>0$ 使 $C_1 z<1$，再让 $r_0$ 足够近使 $r'=r_0+z>R_*$。所有 Chebyshev 项可以逐个对有限次数的多项式求和，再由非负性换次序，得到
$$
      \int_J\sum_{j\in2\mathbb Z}
                I_j(v)\cosh(j\lambda(v,r'))\,dv<\infty ,
           \qquad A_b(v)\sinh^2\lambda(v,r')=r'-B_b(v).
$$
在 $v_*$ 处 $\lambda(v_*,R_*)=2\alpha(v_*)$。缩至更小开段 $J'\Subset J$，存在 $\epsilon>0$ 使
$$
       \boxed{\qquad
           \int_{J'}\sum_j I_j(v)e^{|j|(2\alpha(v)+\epsilon)}\,dv
                              <\infty .
                     \qquad}
 \tag{2}
$$

## 从第一交叉切口得到相反下盖

实际上在 $v_*$ 的任意充分小邻域取非负、非零光滑紧支测试 $\phi$，沿正偶整数 $j\to\infty$ 有
$$
       \boxed{\quad
           \operatorname{Re}\int \phi(s)e^{j\alpha(s)}
                                      M_j(s)\,ds
                           \ge \frac{c_\phi}{j\log^2 j}.
                        \quad}
 \tag{3}
$$
这里 $\alpha(s)=\operatorname{arcosh}(1+2/(s-1))$。只需有[平移色散](symmetric.md)确定的这枚域，未在该实段取点态的全振幅上盖。

确实在 $v_*\in(5/2,27/10)$ 附近，$20+H_b(v)+v(v+b)<40<R_*$。因此可以取一枚**固定**角带宽 $\beta>\sup_{\operatorname{supp}\phi}\alpha$，使 $r(s,\varphi)$ 在该小能段及带 $|\operatorname{Im}\varphi|\le\beta$ 上落在[圆盘 (1)](disk.md)的紧内区。可先把 $\beta$ 取为比 $\alpha(v_*)$ 大一小量再缩能段。此时 $t,u$ 的右端可取不到 $1+\sigma$，其中 $\sigma>0$ 预先取充分小。需要从该带中另减去两份低切口
$$
        P(t,s)+P(u,s),\qquad P(a,s)=
                \frac1\pi\int_1^{1+\sigma}\frac{D(w,s)}{w-a}\,dw.
 \tag{4}
$$
对 $w$ 在此低段，$D(w,s)$ 由[低端平方 (5)](length.md)在包含本页能量的小复邻域全纯，且
$$
                        D(1+y,s)\ge c/\log^2 y
                        \qquad(0<y\le\sigma)
$$
对所取实 $s$ 一致，亦可直接保留 $I_0$ 的正项。

说明减后在角带中的估计。按[实边缘识别](arc.md#从色散积分到真实边缘)，先在真实小角弧用 (7) 取 $s$ 的上缘。低段遇 $w=t$ 时，在该积分中用
$$
      D(w,s)=\mathscr D_b(w,r_w(s)),\qquad
      r_w(s)=-(w+b)(s+b)(1-w-s+b).
$$
故减 (4) 后分子为同一个 $\mathscr D_b$ 在 $r_t(s),r_w(s)$ 的差，含 $w-t$ 因子。$u$ 同理。两份乘积的值可在低段用略大的共同 $r$ 域，由[平移稿的低段控制](symmetric.md#几何及积分前提)；差商可先在较大圆内取。高于 $1+\sigma$ 的两份交叉分母一致离开零。唯一的实边缘 $1/(w-s-i0)$ 保留，按[同一 Cauchy 边缘证明](arc.md#从色散积分到真实边缘)，对 $s$ 作紧支测试后在角带全纯，范数至多固定常数乘测试的 $C^1$ 范数。这里已略缩能段，分母奇点远离测试区两端之外的截断位置。故取 $\phi(s)e^{j\alpha(s)}$ 后，余项第 $j$ 枚 Fourier 系数的费用为
$C(1+j)e^{-j(\beta-\sup\alpha)}$，可将 $\beta$ 略降。对实角这份延拓与物理核在全圈相同，用[能量平均的角延拓 (4)](froissart.md)即可。

在两个 (4) 上直接用[交叉积分 (2)](length.md)的同一 Poisson 核。正偶 $j$ 的主项为
$$
      \frac2\pi\int\phi(s)\,ds\int_1^{1+\sigma}
          D(w,s)
          e^{-j(\alpha(w,s)-\alpha(s))}
                     \frac{dw}{\sqrt{w(w+s-1)}},\qquad
          \alpha(w,s)=\operatorname{arcosh}(1+2w/(s-1)).
$$
仅保留 $1+1/j\le w\le1+2/j$ 即给 (3)，因此不必掌握上方未延拓的交叉吸收。

最后选择 $\phi$ 支在 $J'$ 内。按[收缩 (1)](symmetric.md)和 Cauchy，(2) 令 (3) 左端的模至多 $C_\phi e^{-j\epsilon/2}$，矛盾。这就证毕两项不能同时成立。所用两次实边缘始终有指定先后次序，没有先把双跃当成对称函数。

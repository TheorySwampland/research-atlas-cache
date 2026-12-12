# 一枚虚时点波的截锥判据可逐切线使用

Lacia，`ising-02`。三维最近邻、单位耦合、零场、精确临界、无限体积自由态，目标为 Comparator C。采用[截锥极限 (1) 及图极限](../charge.md)、[时间轴图 (2)–(3) 及等号结论](../axis.md)、[单磁质量谱 (1)](../../20261211-conformal-locality/light/scalar.md)、[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[对数条带的调和延拓](../../20261211-conformal-locality/light/strip.md#实对数模的指定)、[原格回归](../balance/return.md)和[逐条选择](../../20261211-conformal-locality/light/selection.md)的候选前提。没有假设每枚切线有尺度律，也不用所有非固定轨道都在不变概率支撑内。

## 结论

令 $X$ 取遍单位距二点为一的实际切线。沿用[截锥稿](../charge.md)的 $u=t-x,v=t+x$、$C_s=V_+\cap\{u<s\}$、$K(C_s)=-\log\Delta_{C_s}/(2\pi)$。为与二点区分，以下只在 $K_X(r)$ 表示二点时加切线下标。记
$$
  \psi_X(r)=X(ir e_0)\Omega_X,\qquad
  k_X(r,s)=\langle\psi_X(r),K(C_s)\psi_X(r)\rangle,\qquad
  k_X(r)=\lim_{s\to\infty} k_X(r,s).
$$
取磁场自身的网即可。极限因模图单调总存在，允许正无穷。若用增广网，只会使检验更强，因为磁场网的模期望不大于它。下述单个符号条件足以得到完整 C，
$$
               \boxed{\qquad k_X(1)\le0\qquad
                           \text{对每枚实际切线 }X.\qquad}          \tag{1}
$$
等价地可对每枚 $X$ 各取一列 $s\to\infty$，使[截锥稿 (1)](../charge.md)中 $q_X(s)\ge p_Xs^2-o_X(s)$。若 C 失败，则在同一组上游前提下，必有一枚实际切线、某个有限 $s>0$ 使 $k_X(1,s)>0$。目前没有证明 (1)。

与[磁加权判据](../charge.md)的差别在于，以下使用的测度只围绕每个指定的 $X$，其时间轴二点通常不是纯幂。核心为时间轴比较图的相位和一份正 Laplace 权。

## 将一条轨道的时间轴谱平滑

写 $\sigma_{\log t}X=X(t\,\cdot)/\sqrt{K_X(t)}$。几何换元给
$$
           k_X(r,s)=K_X(r) k_{\sigma_{\log r}X}(1,s/r) .
$$
故 (1) 对所有 $r>0$ 都给 $k_X(r)\le0$。固定 $X$，保留 $t$ 作标签，在 $\sigma_{\log t}X$ 上取有限正测度
$$
                    d\mu_X(t)=\frac{tK_X(t)}{(1+t)^2}\,dt .
$$
有限性由滑动上下幂。即使轨道经过重复点也不合并标签。取直接积分，局域代数带全体有界实中心标签。对任意 $r>0$，$\psi(r)=(\psi_{\sigma_{\log t}X}(r))_t$ 的有限截锥模期望均不大于零。它们关于 $s$ 单调，固定 $r,s$ 时定义域与可积性由[点波的模谱尾](../charge.md#域与极限)给出，对全部切线有共同上盖。

在 $X$ 上，时间轴单场子空间为 $L^2(\mathbb R_+,w_X^0(E)dE)$，其中
$$
          w_X^0(E)=2\pi\rho_X((0,E]),\qquad
          K_X(r)=\int_0^\infty e^{-rE}w_X^0(E)dE.
$$
这由 $K_X(r)=(2\pi/r)\int e^{-rm}d\rho_X(m)$ 直接得到。换单位后质量谱为 $(tK_X(t))^{-1}(m\mapsto tm)_*\rho_X$。故在直积分中，公共的时间轴点波闭张成与 $L^2(\mathbb R_+,w_X(E)dE)$ 等距，$\psi(r)\leftrightarrow e^{-rE}$，并有
$$
       \boxed{\quad
       w_X(E)=2\pi\int\frac E{E+m}\,d\rho_X(m)
             = E\int_0^\infty e^{-Et}t K_X(t)\,dt .
       \quad}                                                      \tag{2}
$$
第一式用 $\int_0^{E/m}(1+t)^{-2}dt=E/(E+m)$。$w_X$ 与 $K_X(1/E)/E$ 一致可比。下界由 $1/(1+x)\ge e^{-x}$，上界按 $m\lesssim E$ 及 $m\asymp2^j E$ 求和，因 $2\beta-1<1$。尤其在无穷端增长至多 $C E^{2\beta-1}$，在零端有下盖 $c E^{2\beta-1}$，两端估计均由严格滑动幂取得。

记 $l_X(x)=\log w_X(e^x)$。它至多线性增长，$0\le l'_X\le1$，全部正阶导数一致有界。对 (2) 求导即可。$l_X$ 及各阶导数随 $X$ 在紧片连续，使用分离二点的连续性及后一积分的支配收敛。尺度关系为
$$
    w_{\sigma_{\log t}X}(E)=\frac{w_X(E/t)}{tK_X(t)} .
                                                                    \tag{3}
$$

## 时间轴图的相位

略写 $w=w_X,l=l_X$。用条带 $|\theta|<\pi/2$，实调和函数 $U(x,\theta)$ 在两侧的边值都为 $l(x)/2$，取[条带稿的显式 Poisson 核](../../20261211-conformal-locality/light/strip.md#实对数模的指定)。取调和共轭 $V$ 在中线上为零。$U$ 为偶，$V$ 为奇。因 $l'$ 一致有界、Poisson 核一阶绝对矩一致有界，$|U(x,\theta)-l(x)/2|\le C$。置
$$
     O(z)=\exp\big[(U+iV)(\log(-iz))\big],\qquad \Im z>0 .
$$
则 $O$ 与 $O^{-1}$ 全纯，$|O(z)|\asymp\sqrt{w(|z|)}$，实轴 $E\ne0$ 有 $|O(E)|^2=w(|E|)$、$O(-E)=\overline{O(E)}$。记
$$
       L(\xi)=\xi\tanh(\pi\xi/2),\qquad
       S_X=-L(-i\partial_x)l .
$$
$E>0$ 对应条带的**下边**。由 $V_x=-U_\theta$ 及下边的外法向为 $-\partial_\theta$，
$$
         \partial_x\arg O(e^x)=\tfrac12 L(-i\partial_x)l(x)
                             =-\tfrac12 S_X(x).                     \tag{4}
$$
$L$ 及 $S_X$ 的正则性同[条带稿](../../20261211-conformal-locality/light/strip.md#二次耗散)。

现在取整条未来锥的实时间磁场图，在其内只保留公共的正半时间轴磁测试所生成的闭子图。具体地，对 $f\in C_c^\infty(0,\infty)$，写 $F(E)=\int e^{itE}f(t)dt$。原 Hilbert 空间中的两份向量为 $\xi(E)=F(E)$ 和 $\eta(E)=\overline{F(-E)}$，$E>0$。该图包含 $(\xi,\bar\eta)$，第二槽取共轭 Hilbert 空间。把 $\bar\eta$ 用原函数 $\eta$ 的数值共轭表示后，图的两个普通函数恰为 $F(E),F(-E)$。包含理由同[轴图 (2)](../axis.md#时间轴的比较图)，先用空间近似单位与有界截断，空间动量模不超过 $E$，时间窗 Fourier 迅降，(2) 的界给两槽收敛。

两槽分别乘 $O(E),\overline{O(E)}$，即将原 Hilbert 空间酉地搬到无权 $L^2(dE)$，共轭槽作相应搬运。这样上述图恰送到整实轴上 $O F$ 的闭张成。此闭张成是 $H^2(\mathbb C_+)$ 的边值空间，等同无权情形的正时间轴图。给出密度细节。

* $O F$ 在上半平面有界于固定多项式乘 $F$ 的上盖，$F$ 本身任意幂快降，并含 $e^{-c\Im z}$ 因子，$c>0$。用轮廓移动即可见 Fourier 逆像支在正半轴。
* 反过来给定任一 $h\in C_c^\infty(0,\infty)$，令 $H(z)=\int e^{itz}h(t)dt$。$H/O$ 在无穷远任意幂快降，在原点至多 $C|z|^{-(2\beta-1)/2}$，故实边值连同任一多项式权均在 $L^2$。同样移动轮廓，逆像支在 $[c,\infty)$，其中 $0<c<\inf\operatorname{supp}h$。原点的小半圆由该幂上盖消失。逆像在一次 Sobolev 空间，故可在其范数中以正半轴紧支光滑函数逼近。因 $|O(E)|^2\le C(1+E^2)$，搬回后给所需的 $H$ 的二次逼近。

无权图即[轴图 (2)](../axis.md#时间轴的比较图)的 $d=1/2$ 版本，此处仅为一维参考，不作磁维数假设。其模生成元
$$
             D_0=-i(E\partial_E+1/2)
$$
由 $F(E)\mapsto e^{s/2}F(e^sE)$ 得到。点波 $O(E)e^{-rE}$ 落在 $D_0$ 域，因 $l'$、(4) 和两端上盖。其期望只留相位导数，等于
$$
                 -\tfrac12\int_0^\infty
                      e^{-2rE}w_X(E)S_X(\log E)\,dE .
$$
整锥图第一块大于等于上述子图的第一块，后者在时间轴子空间的正交补取零。按[截锥稿的预解积分](../charge.md#域与极限)，真实模期望的极限不小于该参考值。事实上对每个 $\lambda>0$ 使用 $f_\lambda(R)=R/(1+(\lambda-1)R)$，实际图先取某个有限截锥的期望作为可积下盖，再单调取极限。子图一侧只在轴波上积分，$D_0$ 的定义域已经保证绝对收敛。由 (1) 和前述直积分的非正性，得到
$$
              \boxed{\qquad
 F_X(r):=\int_0^\infty e^{-rE} w_X(E) S_X(\log E)\,dE\ge0
                                          \quad(r>0).
              \qquad}                                             \tag{5}
$$
这里把 $2r$ 改名为 $r$。没有要求 $S_X$ 本身非负。

## 正权与截断

由 (2)，存在 $[0,\infty)$ 上的正测度 $\alpha_X$ 使
$$
      \frac1{w_X(E)}=\int e^{-Er}d\alpha_X(r),\qquad
      \frac1{E w_X(E)}=\int e^{-Er}d\tau_X(r),\qquad
      d\tau_X(r)=\alpha_X([0,r])\,dr .                              \tag{6}
$$
可先用有限个正原子逼近 $\rho_X$，使 (2) 在每个正 $E$ 收敛，按 $1/(1+m)$ 加权的有限测度作逼近即可。此时 $w(E)=\sum a_j E/(E+m_j)$。其导数在负实轴非极点处严格正，除零点 $E=0$ 外，每两个相邻负极点之间有一个简单零点。这已给全部零点。故 $1/w$ 是正常数与若干正倍数 $1/(E+l)$、$l\ge0$ 之和。其正 Laplace 测度在每个紧段有统一上盖，取模糊收敛子列；固定 $E$ 时在 $r>A$ 的尾部由 $e^{-EA/2}/w(E/2)$ 一致控制，得 (6) 第一式。再乘 $1/E$ 给第二式。

还成立 $\alpha_X([0,r])\asymp1/w_X(1/r)$。上界取 $E=1/r$。下界取 $E=C/r$，截去 $r$ 以后的部分不超过 $e^{-C/2}/w_X(C/(2r))$。因 $w_X(2E)\le2w_X(E)$，固定充分大的 $C$ 后这部分至多一半，再用 $w_X(C/r)\le C w_X(1/r)$ 即可。

令 $E=e^x$，对 $a>0$ 置
$$
                 P_a(x)=E w_X(E)\int_a^\infty e^{-Er}d\tau_X(r).
$$
它是由 $e^{-Er}d\tau_X$ 归一后的概率中 $r\ge a$ 的概率。对 $E$ 求导等于 $-\operatorname{Cov}(r,\mathbf1_{r\ge a})\le0$。故 $P_a$ 递减，在 $x=-\infty$ 的极限为一，在 $x=+\infty$ 的极限为零。前者由 $E w_X(E)\to0$ 及 $\tau_X([0,a])<\infty$，后者由 $2e^{-Ea/2} w_X(E)/w_X(E/2)$ 的上盖。

按[条带稿](../../20261211-conformal-locality/light/strip.md#二次耗散)，
$$
         S_X=(J*l'_X)',\qquad
          \widehat J(\xi)=\tanh(\pi\xi/2)/\xi,\quad
                  J\in L^1,\quad\int J=\pi/2 .
$$
特别其原函数有一致上盖。由 (5)，对于 $0<a<b<\infty$，
$$
 \begin{aligned}
      0\le\int_a^b F_X(r)d\tau_X(r)
            &=\int_\mathbb R(P_a-P_b)S_X\,dx\\
            &\le 2\|J*l'_X\|_\infty .
 \end{aligned}                                                      \tag{7}
$$
第一式只在有限 $r$ 段上换序。第二式分部积分，因为两端 $P_a-P_b$ 都趋零，两份 $P$ 的总变差各为一。故正积分在整个半轴有限，且
$$
             \int_0^\infty \frac{r F_X(r)}{w_X(1/r)}
                         \frac{dr}r\le C .
$$

## 两端与等号

令 $G_X(r)=rF_X(r)/w_X(1/r)$。由 (3) 与 (5) 有
$$
                    G_{\sigma_{\log t}X}(r)=G_X(tr).
$$
$X\mapsto G_X(1)$ 连续，因 (2)、$J\in L^1$ 及各阶对数导数的一致界允许在紧段取极限并支配两尾。故 $G_X(e^x)$ 一致连续，也可直接对 (5) 求导。由非负和对数可积，两端极限都是零。于是每个端点聚点 $Y$ 都有 $F_Y(r)=0$ 对所有 $r>0$，Laplace 唯一性给 $S_Y=0$。由 $L(\xi)>0$ 于 $\xi\ne0$，$l_Y$ 作为温和分布的 Fourier 变换只支在原点，至多线性增长故为仿射。代回 (2) 后一个 Laplace 积分并用归一化得 $K_Y(r)=r^{-2d_Y}$。

若某条切线已有纯幂二点，单枚切线上的轴图直接由[时间轴图 (2)–(3)](../axis.md)以该幂律 $d$ 建立。对每个 $r$，参考模期望为零，结合 (1) 得真实模期望的极限也为零。逐个 $\lambda$ 的非负预解差均为零，特别第一图块在该 $\psi_Y(r)$ 上取等。对所有 $r$ 取等即可用轴图稿后半部推出整场伸缩，见[逐条选择的第一步](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)。此处未使用磁权概率才有的等号伸缩传播。故所有端点聚点均是固定点。

按[近固定点的短段直径](../balance/return.md#近固定点的两条几何性质)，每端有唯一极限 $Y_-,Y_+$，下标为对数长度趋于负、正无穷。$l'_X$ 在 $x\to+\infty,-\infty$ 时分别趋于 $2d_{Y_-}-1,2d_{Y_+}-1$，由 (3) 和端点收敛即得。故 $J*l'_X$ 也分别趋于这两数乘 $\pi/2$。在 (7) 令 $a\downarrow0,b\to\infty$，$-P_a'(x)dx$ 为概率且逃向 $+\infty$，$-P_b'(x)dx$ 逃向 $-\infty$，这由各 $P$ 的点态极限一、零可知。因此
$$
        \boxed{\quad
           \int_0^\infty F_X(r)d\tau_X(r)=\pi(d_{Y_-}-d_{Y_+}) .
        \quad}                                                     \tag{8}
$$
若等号右端为零，(6) 的密度下界使 $F_X$ 恒零，故 $X$ 本身二点纯幂并且已是固定点。因此非固定轨道必严格下降。按[逐条选择的原格回归及后续](../../20261211-conformal-locality/light/selection.md#第三步原格回归排除严格下降)得到完整 C。

**界限。** 这里从 (1) 推出了 (5) 的正号。尚未从真实模型证明 (1)。在任意单条切线、未经混合的时间轴比较图上，非纯幂的模期望并无此稿给出的固定符号。

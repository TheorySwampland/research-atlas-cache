# 二原子时倾斜波的高质量图与带标记角尾

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。接[预解式 (1)–(2)](resolvent.md)的二原子分支，采用[有号角带 (2)–(3)](../band.md)（Git blob 42483b4e74）、[开坐标 (1)–(3)](../interior.md)（fe965429ed）及[截断 (2)–(6)](../cutoff.md)（a4edf7d2ce）的候选输入。角密度用 06 [二原子 (2)](../../20261211-c4-06-exterior-response/invariant/binary.md)（11ce5f3b73）。允许总质量无穷。本文的 $E$ 是归心倾斜，08 [位置重权稿](../../20261211-ising-c4-08-even-spectrum/crest/weight.md)（57eb644cbc）所用的高质量余项另记 $E_0$。

## 结论

令 $B>0$，用正质量表示及
$$
   w=(1+m^2)^{-1},\quad D=\sqrt{1+M^2},\quad
   K=-2MS/(1+M^2),\quad U=U_1,\quad
   E=U'_1-2(1-w)U,\qquad Q_1=D^2\mathscr R(1)E .
$$
在二原子坐标 $\theta$ 置
$$
      t=t_+=\sin^2(\theta/2),\quad t_-=1-t,\quad
      a=t(1-t),\quad d\omega=\frac B\pi\frac{\beta(t)}{\sqrt a}\,dt .
$$
$w$ 为物理质量函数，$t_i$ 是两枚原子质量，$\beta$ 是权重概率的密度。写 $x_i=\lambda a_i$，$a_+=\cot(\theta/2)$，$a_-=-\tan(\theta/2)$。

下列三条等价。

1. $Q_1$ 是普通 Hilbert 向量，即 $E\in\operatorname{Dom}M^2$。
2. 有一枚与 $m$ 无关的质量重数向量 $e$，使
   $$
       (1+m^2)U(m)=e+E_0(m),\qquad
       E_0,\ m\partial_m E_0\in L^2(dm).
   $$
3. 开坐标稿 (3) 的 $H_i$ 都有局部普通代表。记 $H_i=h_i/\lambda$、$d\nu_i$ 为 $h_i$ 在角谱上的平方测度，则
   $$
                    \int_0^\pi\frac{d\nu_++d\nu_-}{\sqrt a}<\infty .
                                                                  \tag{1}
   $$

只要在某一离零有界开区间 $I$ 上，
$$
       L_I=\liminf_{R\to\infty}
           R\left\|\mathbf1_{\{K/R\in I\}}
                      \frac{E}{\sqrt{w(1-w)}}\right\|_{\mathcal V}^2
                                                          <\infty, \tag{2}
$$
这三条就都成立，并且 $\|Q_1\|^2\le\pi L_I/\int_I dx/x^2$。这里 $\|\cdot\|_{\mathcal V}=\|D\,\cdot\,\|$。因 $|K|=2\sqrt{w(1-w)}\,|S|$，(2) 的有限性等价于同带 $\liminf R^{-1}\|\mathbf1_{\{K/R\in I\}}S E\|_{\mathcal V}^2<\infty$。

在三条等价条件下，对 $\phi\in C_c^\infty(\mathbb R^\times)$、$\psi\in C[0,1]$，有
$$
 \boxed{\quad
   \lim_{R\to\infty}R\|\phi(K/R)\psi(w)E\|_{\mathcal V}^2
       =\sum_{i=\pm}\int_{i x>0}|\phi(x)|^2\frac{dx}{x^2}
                              \int_0^\pi\sqrt a\,|\psi(t_i)|^2 d\nu_i .
       \quad}                                                       \tag{3}
$$
此处 $i x>0$ 表示与指标同号。未声称可将 (2) 中的无界质量权直接用于 (3)。

## 局部普通代表

由 $U_p(m)=U(m/p)$，
$$
         D^2 E=-m\partial_m\big((1+m^2)U\big).
$$
$\mathscr R(1)$ 与 $D$ 强对易。若右端平方可积，用 $\int_1^\infty m^{-2}dm=1$ 得括号在无穷端有极限 $e$，再用上端 Hardy 不等式得 $\|E_0\|_2\le 2\|D^2 E\|_2$。逆向直接，故前两条等价。

若 $H_i$ 都有局部普通代表，则[预解式稿](resolvent.md#跨两个算子的配对)在 (4) 后可以直接取 $b_\epsilon=1$。因此 $\mathcal T=Tc/\lambda$、$R_\theta,R_\lambda$ 都有局部普通代表。上述四类系数的局部代表均支在二原子谱，见[角带稿 (3) 前](../band.md#常数对各段统一)的读数检验。由齐次性可写
$$
       \mathcal T=t_0/\lambda,\quad R_\theta=r_\theta/\lambda^2,\quad
       R_\lambda=r_\lambda/\lambda,\quad H_\pm=h_\pm/\lambda .
$$
$t_0$ 是局部意义下的 $Tc$。这些角向量之间的乘法均按坐标谱读，可先在任一角紧段上使用。不要求 $r_\lambda,r_\theta$ 的平方测度预先对 $d\omega$ 绝对连续。令
$$
          u=r_\theta-t_0,\qquad z=\cos\theta\,t_0+\sin\theta\,r_\lambda .
$$
开坐标稿 (3) 直接给
$$
        h_+=u-z,\qquad h_-=u+z,\qquad
        G_i=i t_i a_i(H_++H_-)/\lambda .                            \tag{4}
$$
最后一式在局部图对偶中原已成立。

对实 $v$ 记 $e_i(v)=e^{ivx_i}$，置
$$
       L(v)=\int_0^1e^{iv((1-s)x_-+s x_+)}\,ds .
$$
由 $x_+-x_-=\lambda/\sqrt a$ 和 (4)，即使尚无普通代表，开坐标稿的局部展开也给
$$
         Q_v=\sum_{i=\pm}(e_i(v)-L(v)) H_i\qquad(v>0).                \tag{5}
$$
若第一条成立，则 $Q_v=\sqrt v\,\mathcal U_{1/v}Q_1$ 都是普通向量。对任一紧片，可用两个小正动量 $v,2v$ 反解 (5)。确实除去 $e^{ivx_-}$ 后，令 $r=v(x_+-x_-)$，行向量的两项之差为 $ir+O(r^2)$，和为 $-r^2/6+O(r^3)$。故两行行列式的三次系数非零，紧片上小 $v$ 时有光滑逆。由此两份 $H_i$ 都有局部普通代表。

## 普通范数的矩阵

令 $d\nu_u,d\nu_z$ 为 $u,z$ 的局部平方测度。对 (5) 右端在整个开坐标的普通范数平方，有
$$
 \boxed{\quad
    \left\|\sum_i (e_i(v)-L(v))H_i\right\|^2
        =\frac{\pi |v|}3\int_0^\pi
                         \frac{d\nu_u+3d\nu_z}{\sqrt a}.
      \quad}                                                       \tag{6}
$$
允许两边同时无穷。先在一枚角紧窗上计算，取 $r=|v|\lambda/\sqrt a$。除去公共相位，对 $v>0$ 两份标量系数是 $e^{ir}-\ell(r)$ 与 $1-\ell(r)$，其中 $\ell(r)=\int_0^1 e^{irs}ds$，负动量用共轭。关于 $dr/r^2$ 的实 Gram 矩阵为
$$
                      \frac\pi6\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
可用 $\int_0^\infty(1-\cos(rx))dr/r^2=\pi |x|/2$，以及独立均匀 $s,s'$ 的 $\mathbb E|1-s|=\mathbb E|s|=1/2,\ \mathbb E|s-s'|=1/3$ 算得。$h_i$ 在楔实结构下为实，因 $J,M^2$、实位置读数及 $T=iC$ 保实，故只取实矩阵。按 (4) 即得 (6)。

若第一条成立，(5) 与普通向量相等只在开片先用，故 (6) 右端至多 $|v|\|Q_1\|^2$。这里可取读数盒中的非负截断不超过一，在递增的二原子紧片上为一，投到二原子谱后穷尽即可。所以 (1) 成立，因 $d\nu_++d\nu_-=2(d\nu_u+d\nu_z)$。下面证反向，并排除漏在开坐标外的部分。

## 小权重端的角积分

先设第三条成立。依 08 [二位置 (3)](../../20261211-ising-c4-08-even-spectrum/crest/binary.md#两个角方向与质量平方)（Git blob f174be639d）的逼近，在任一角紧段上 $t_0$ 的平方测度对 $d\omega$ 绝对连续。具体在稍大角窗内，若有界光滑测试 $g_n$ 使 $g_n c\to0$ 而 $g_n t_0$ 有普通极限，则前一收敛也是角型图收敛，故 $g_n t_0=T(g_n c)\to0$ 于角图对偶，该普通极限为零。对两份测度之和作光滑逼近到指标即得。记 $d\nu_{t_0}=\tau\,d\omega$。由[预解式 (1)](resolvent.md#结论)及任意角截断，
$$
       \Re\,d\langle t_0,r_\theta\rangle=\tfrac12 d\omega .
$$
因此 $\tau>0$ 几乎处处，且 $d\nu_u\ge(\tau-1/2)^2d\omega/\tau$，这是在共同控制测度下逐点 Cauchy。

另外 $t_0$ 与 $c$ 的循环方向正交。对 $r_\lambda$，06 角向稿 (2) 在 $\beta>0$ 的开段内按角分部给
$$
     d\langle c,r_\lambda\rangle
       =\tfrac12\sqrt a\,(\beta'/\beta)d\omega .
$$
确实在 $FZ$ 坐标，$J$ 的标量压缩为
$\partial_\lambda\partial_\theta-\lambda^{-1}\partial_\theta+
(\partial_\theta\log\beta(t))\partial_\lambda/2$。与局部公式比较即可，$r_\theta$ 的压缩为零。于是 $d\nu_z\ge a^2(\beta'/\beta)^2d\omega$。由 (6) 得所求普通范数的下界
$$
    \frac\pi3\int\frac{d\nu_u+3d\nu_z}{\sqrt a}
       \ \ge\ \frac B3\int_0^1\left(
           \frac\beta a\,\frac{(\tau-1/2)^2}{\tau}
                         +3a\frac{\beta'^2}{\beta}\right)dt .        \tag{7}
$$
故右边有限。其两项也是 08 二位置稿 (2) 的角权，此处从 (1) 得到，尚未使用高质量前提。

令 $s=\log(t/(1-t))$。由 (7)，$\partial_s\sqrt{\beta(t(s))}\in L^2(ds)$。在实解析密度的孤立零点，平方根局部绝对连续，故不产生附加项。对两端分别从任意固定尾点积分，应用 Cauchy 后再送尾点到无穷，得 $\beta(t(s))=o(|s|)$。因此
$$
                 \int_{n\le |s|\le 5n}\beta(t(s))\,ds=o(n^2).
                                                                    \tag{8}
$$

## 在全图恢复 (5)

按[截断稿 (2)–(5)](../cutoff.md#磨光后的三份系数)取 $\eta_0\in C_c^\infty(0,\infty)$，将 $\int v^2\eta_0(v)Q_v\,dv$ 写成 $kZ+M^2(gZ)-2iJ(fZ)$，用该稿的 $k,g,f$。记 (5) 右端按同样系数积分为 $q$。由 (6) 它是普通向量，局部公式给开坐标内的等式。固定角紧窗 $\chi$ 和径向紧窗 $\zeta$，在局部式中改用 $\chi\zeta$ 乘三份系数。先令 $\zeta$ 穷尽正径向，得到
$$
 \chi k Z+M^2(\chi gZ)-2iJ(\chi fZ)
      =\chi q-2i\chi'\big[(f_\lambda-f/\lambda)Z+f R_\theta\big].
                                                                    \tag{9}
$$
核验径向误差。截断稿 (5) 首行不变，次行改为
$-2i\zeta'[(\chi f)_\theta Z+\chi f R_\lambda]$。在角紧片，$t_0,r_\lambda,r_\theta$ 均为普通向量。短端 $f,k=O(\lambda^2),\,g=O(\lambda^3)$，长度 Euler 导数同阶，$f$ 的角导数也是二阶。由于 $\zeta'=O(\lambda^{-1})$、$\zeta''=O(\lambda^{-2})$，故各误差均由固定局部角向量的常数倍控制。长端系数与同类导数有界，各误差至少有 $\lambda^{-2}$ 衰减。故径向误差在普通范数消失。左端用有界质量与自旋谱带测试移槽，三个输入的普通收敛即可。后续也仅在这些测试上使用 (9)。

取截断稿末节的对数角窗 $\chi_n$，在 $d=\min(\theta,\pi-\theta)$ 从 $e^{-2n}$ 到 $e^{-n}$ 处过渡，$|\chi_n'|\le C/(n d)$。用截断稿 (3) 对 $f,\lambda f_\lambda$ 的 $\lambda^{-4}$ 权上盖，(9) 的误差平方至多
$$
    C\int |\chi_n'|^2\sqrt a\, (d\omega+d\nu_{r_\theta})
       \le \frac C{n^2}\int_{n\le|s|\le 5n}
                         \frac{d\omega+d\nu_{t_0}+d\nu_u}{\sqrt a}.
$$
右端用 (1)、(7)–(8)，因 $\tau\le 1+(\tau-1/2)^2/\tau$，且 $d\omega/\sqrt a=(B/\pi)\beta(t(s))ds$。故趋零。仍以有界联合谱带测试令 $\chi_n\to1$，左侧三份输入的普通极限由截断稿 (3) 及 $d\omega$ 有限给出。于是全图上 $\int v^2\eta_0 Q_v\,dv=q$。左侧参数波图对偶连续，右侧 (5) 的波普通连续，由 (6) 的径向换元与伸缩强连续性即可。故 (5) 在全图逐个 $v>0$ 成立，特别第一条成立。至此也证 (6) 给出的精确范数就是 $|v|\|Q_1\|^2$。

## 单带充分条件

设 (2) 成立。它蕴含未加权的有限下极限，由[角带 (3) 前](../band.md#常数对各段统一)得 $H_i$ 局部普通。取 $i$ 为 $I$ 的符号，$\phi\in C_c^\infty(I)$，$|\phi|\le1$。用角带稿 (2) 的配对，令 $v$ 沿 (2) 所取子列，$r_v=v^2/(v^2+M^2)$。在紧窗用 $z_v=e^{iv x_i}\chi\zeta$ 测试，$\zeta\in\mathcal V$。该稿的主向量加权后的范数上极限至多 $\sqrt{L_I}$，因为反射保持 $r_v$。将逆权移到测试上，
$$
       \|\sqrt{r_v(1-r_v)}D_v z_v\|^2
                               =\langle z_v,(1-r_v)z_v\rangle .
$$
未加权误差仍由 $\|D_v z_v\|=O(1)$ 支付。

这里用一项普通范数极限。对实光滑有限读数 $P$，$\Gamma=\Gamma(P,P)$ 为质量梯度平方，任意普通向量 $y$ 满足
$$
        r_v e^{ivP}y=e^{ivP}(1+\Gamma)^{-1}y+o(1).                \tag{10}
$$
确实对 $q\in\mathcal V$，在 $(1+M^2/v^2)e^{ivP}q$ 的二次共轭中，除 $e^{ivP}(1+\Gamma)q$ 外只余
$e^{ivP}(iv^{-1}[M^2,P]q+v^{-2}M^2q)$。它在 $|\,\cdot\,|_{1/v}$ 中是 $o(1)$，由预解式稿 (3) 前后的固定向量估计及 $e^{ivP}$ 在移动图的一致乘子界。左乘 $r_v$，再用 $(1+\Gamma)\mathcal V$ 的普通稠密性即可。多项式和一致逼近亦给 $r_v$ 的任意连续函数。

在 (10) 中取 $P$ 为坐标 $x_i$ 的固定平滑延拓。刚才的配对极限给
$$
       |\langle\chi\zeta,\phi(x_i)H_i\rangle|^2
        \le L_I\big\|\sqrt{\Gamma/(1+\Gamma)}\,\chi\zeta\big\|^2 .
$$
先按普通范数稠密性延至任一测试，再限制到二原子谱，那里 $\Gamma=a_i^2$。因局部支撑较小的任意测试可以用 $\chi=1$，由对偶及穷尽紧片，
$$
       L_I\ge\int \frac{|\phi(x_i)|^2}{1-t_i}\,d\|H_i\|^2
           =\int_I|\phi(x)|^2\,\frac{dx}{x^2}
                         \int_0^\pi\frac{d\nu_i}{\sqrt a}.
$$
这里对每个二原子紧片可同时选一份读数恢复正负位置，在整片上作同一测试，见 06 二原子稿的构造。最后用 $|a_i|/(1-t_i)=1/\sqrt a$。横反射给两份角积分相同，故有 (1)，并由 (6) 及 $d\nu_++d\nu_-=2(d\nu_u+d\nu_z)$ 得 (2) 后的范数上界。

## 带标记角尾

现在只用三个等价条件。写 $\phi(x)=\int\eta(s)e^{isx}ds$。用 (5) 的右边定义全实轴普通波 $\widetilde Q_q$，其正轴与 $Q_q$ 相同。由 (6)，$s<-v$ 的 $\int\eta(s)\widetilde Q_{v+s}ds$ 迅降。在全实轴积分得
$$
   \int_{\mathbb R}\eta(s)\widetilde Q_{v+s}ds
      =\sum_i e^{ivx_i}\phi(x_i)H_i
         -(H_++H_-)\int_0^1
             e^{ivx(l)}\phi(x(l))dl,\quad
           x(l)=(1-l)x_-+l x_+ .
$$
可先在坐标紧窗上积分。第一项各自是普通向量，因为 $\int|a_i|d\nu_i<\infty$。末项在每个开坐标点由 Riemann–Lebesgue 趋零，且由 Cauchy 其平方的可积上盖只需
$$
   \int_0^1\int_0^\infty |\phi(\lambda((1-l)a_-+l a_+))|^2
                       \frac{d\lambda}{\lambda^2}\,dl
                                  \le C_\phi/\sqrt a .
$$
按 (1) 可去掉紧窗，末项普通范数趋零。对上式用 $D_v^{-1}\psi(r_v)$，由角带稿 (2) 将左侧的范数换为 $\sqrt v\,\|\phi(K/v)\psi(w)E\|_{\mathcal V}$，误差趋零。右侧主项用 (10) 的连续演算换成 $\sqrt{t_i}\,\psi(t_i)$，先在任一紧片，再由普通向量上盖去截断。若两号都有，交叉项按径向 Riemann–Lebesgue 消失，因为 $x_+-x_-=\lambda/\sqrt a$，乘积绝对可积。逐项换元即得 (3)。

**界限。** 本页把一个单带条件接到两份高质量余项，并给出该条件下的精确联合角尾。尚未在一般二原子模型证明 (1) 或 (2)，也未推出 Comparator C。

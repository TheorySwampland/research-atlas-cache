# 位置和面记录上的闭型

本页采用[标记传递](mark.md)的全部输入。$H$ 取一枚正高度非负非零的光滑磁平均，$M=M^H$，以
$\int a\,d\mu=E\int a_y(\xi)M(dy)$ 定义面记录与水平点的联合有限测度。令 $\mathscr C$ 为前稿所列有限和测试，即每项为 $f(y)a(\xi)$，$f$ 光滑紧支，$a$ 是有界真面预测的光滑函数。以下乘积测度记号 $M M$ 总在**同一张随机面**上。

## 结论

令
$$
 \begin{aligned}
 \mathfrak d(v,w)
    &=E\iint D_z v_y\,D_z w_y\, M(dy)M(dz)\\
    &\quad + E\iint k(y,z)(v_y-v_z)(w_y-w_z) M(dy)M(dz).
 \end{aligned}                                                     \tag{1}
$$

这是 $L^2(\mu)$ 上稠密、可闭、非负的 Markov 型，且一属于闭型域、能量为零。置 $V_y=b_{AH}(y)$，$V$ 有界。对 $v_y=f(y)a(\xi)$ 定义

$$
 \begin{split}
      \delta v &= a L_f u_H-M_f(a,H),\\
      (d v)_{yz} &=D_z v_y-D_y v_z+c_H(y,z)(v_y-v_z)
 \end{split}
$$

并线性延拓。则在 $\mathscr C$ 上有

$$
 \boxed{\quad
   \mathfrak h(v,w):=\mathfrak d(v,w)+\int V v w\,d\mu
     = E[(\delta v)(\delta w)]
       +\tfrac12 E\iint (d v)_{yz}(d w)_{yz}\,M(dy)M(dz).
     \quad}                                                       \tag{2}
$$

因此该势修正的型也是非负的。式中 $\delta$ 为梯度的伴随，$d$ 是以 $H$ 为基准后对两个点作反对称差的微分。此处先在给定代数和其闭包内使用，不主张每个预测的相对梯度都已在该闭包内。

## 有界性和稠密性

对一枚固定正高度有界实读数 $J$ 有 $|b_J(y)|\le C_J$ 于整个平面。紧集上用 t15j [相对梯度](../../20261211-ising-c4-05/energy/rank.md)。在充分远的 $y$ 处，$\Gamma(A_h^y,J)$ 的绝对值由 $C U W$ 上盖，$U,W$ 是[带记录稿末节](mark.md)中远处小窗和原点固定端向中间的两段振幅。另一方面 $\Gamma(A_h^y,H)\ge c U W$，只须对两个正窗中的各个格点用[贴壁两端比较](../../20261211-ising-c4-05/wall.md)和[两段比较 (7)–(10)](../../20261211-ising-c4-05/second.md)，再用固定倍清洁 Harnack。该下盖的原点固定端用 $H$ 的正高度，故常数允许依赖 $H$。对 $AH$ 用其正高度有界平移代表，得 $V$ 有界。

预测形成 $L^2(\pi)$ 稠密子空间，因为包含 $e^{-tA}$ 作用于有界紧支面柱函数后的像，可送 $t\downarrow0$。任意有界面函数还可作统一有界的二次逼近，先用同界面柱函数，再取正时间预测。$\mu$ 的面边际对 $\pi$ 绝对连续，故有界逼近给联合测度下稠密性。梯度的表示相容性由[标记稿](mark.md)所述整面能量公式。式 (1) 跳项的两边际在互隔紧片上对 $\mu$ 绝对连续，测度本身有限。第一项的积分对任意测试也有限，因为 $D_z a$ 有界，$E M(P)^2<\infty$，见[真面链式末节](../../20261211-ising-c4-05/energy/chain.md)。对跳项在紧集内用 $E[k M M]\lesssim |y-z|^{-3}dy\,dz$ 和位置的一阶差，在无穷远用[带记录稿的尾部](mark.md)，其中两端都取 $H$。

## 第一项可闭

若 $f,g$ 的支撑互隔正距，$v_y=f(y)a(\xi)$，$b$ 为另一光滑预测函数，有

$$
 \begin{split}
   E\iint g(z)b D_z v_y\,M(dy)M(dz)
   =&\ E\int b v_y L_g u_H\,M(dy)\\
    &-E\iint g(z)v_y [D_z b+2 b c_H(y,z)]\,M(dy)M(dz).            \tag{3}
 \end{split}
$$

将 $M(dy)$ 暂换成 $d(h)w_h(y)^2dy$，$w_h=\Gamma(A_h^y,H)$。以 $b v_y w_h^2$ 对 $L_g u_H$ 用[链式 (1)](../../20261211-ising-c4-05/energy/chain.md)。取 $h\downarrow0$ 时 $D_z w_h/w_h\to c_H(y,z)$ 于分离紧集上一致成立，参见[两点核 (1)](../../20261211-ising-c4-05/energy/kernel.md)。其余项用局部高矩和二次极限，$L_g u_H$ 本身只需在 $\pi$ 下二次可积。这就给 (3)。

为在 (3) 右侧对 $v$ 用联合测度二次范数，第一项还须验证对离 $g$ 正距的紧片 $K$，

$$
                         E[M(K)|L_g u_H|^2]<\infty .              \tag{4}
$$

取光滑上盖片，宽度固定且仍离 $g$ 正距。先用 $d(h)w_h^2$ 代替测度密度。对每个 $y\in K$，$d(h)w_h(y)^2$ 至多为一份只读 $y$ 附近固定小片的非负权，均值至多常数，由[局部侧顶振幅](input.md)。将 $g$ 按固定间距细分，应用[外权估计 (1)](block.md)，从固定高度到零按守恒分层，得 $E[d(h)w_h(y)^2|L_g u_H|^2]\le C$。准确次序是在原格作加权上盖，撤回 $d(h)w_h^2$ 后以固定正高度的有限段壳积分和整面强收敛传递，再固定 $h$ 送通量高度到零。最后对 $y$ 积分、对 $|L_g u_H|^2$ 作递增截断，使用[随机测度二次极限](../../20261211-ising-c4-05/energy/measure.md)即证 (4)。

若 $v_n\in\mathscr C$ 趋零于 $L^2(\mu)$ 且 $D_z(v_n)_y$ 在 $E M M$ 下二次收敛，先对 $y$ 乘固定光滑紧支掩膜使之与 $g$ 分离。由 (4)，(3) 右侧随 $n$ 趋零，第二项还用 $M(\operatorname{supp}g)$ 的局部高矩。任意两互隔紧片上这类测试的线性组合稠密，理由同上，$E M M$ 在其上给出的面边际也对 $\pi$ 绝对连续。$M$ 无原子，故 $D_z(v_n)_y$ 的极限为零。若 $v$ 在 $\mu$ 下为零，对常列也可如此证明微分为零。跳项由互隔片上的绝对连续性和逐点子列直接可闭。这证明 (1) 的可闭性。

闭型的 Markov 性可先对固定有限个预测坐标的光滑压缩应用普通链式法则和跳项的一阶差，再由闭性取 Lipschitz 截断。这里光滑压缩取零点值为零，复合后的紧支光滑位置和坐标函数可在一个共同紧域上连同一阶导数以有限分离和逼近，外部乘固定光滑截断。该逼近在 (1) 的型范数中收敛。最后取从下趋一的尺度 $R$ 圆盘截断。跳项能量趋零的远尾核算见[全平面积分](tail.md)，第一项本来就为零。

## 两个分离位置的散度

对 $v_y=f(y)a$、$w_z=q(z)b$，$f,q$ 的支撑互隔。由[带记录二阶式 (3)](mark.md)有

$$
 \boxed{
    E[(\delta v)(\delta w)]
      =E\iint f(y)q(z)
         \big[(D_z a+a c_H)(D_y b+b c_H)-2ab k\big]M(dy)M(dz).
       }                                                           \tag{5}
$$

补充代数。对 $a,b$ 的二次系数分部时，用
$$
 D_yD_z b+c_H D_z b=D_zD_y b+c_H D_y b\qquad(y\ne z).
$$
对 $b=u_I$ 这来自 (1) 定义的 $d_y b_I(z)$，两边等于 $c_I$。一般 $b$ 由链式求导再加同一对称 Hessian 收缩。这里需要微分 $M_q(b,H)=\int q(z) D_z b M(dz)$ 在分离的另一端，准确公式是
$$
 E[a L_f u_H M_q(b,H)]
 =E\iint f(y)q(z)
       [(D_y a)D_z b +a(D_yD_z b+2 c_H D_z b)]M(dy)M(dz).
$$
可将 $M_q(b,H)$ 换成 $d(h)\int q(z) w_h(z)\sum_i\psi_i(u)\Gamma(A_h^z,F_i)\,dz$，固定 $h$ 先用链式法则，再以两点核的联合极限和高矩通过。将
$E[(\delta v)(\delta w)]$ 展成
$$
 Y_{f,q}^{ab}(H,H)
  +E[a M_f(b,H)L_q u_H]-E[a L_f u_H M_q(b,H)]
  +E[M_f(a,H)M_q(b,H)] ,
$$
用上述等式和交换后的等式相减，即得 (5)。

## 从分离到任意权

把 (2) 的右边减左边记为 $Q(v,w)$。由 (5) 得两位置支撑分离时 $Q(v,w)=0$。因为 $d v$ 在两端分离时的平方余项恰抵去 (5) 中的首项，跳项的混合部分为 $-2ab k$。下面证明没有其它接触型。

在固定紧集内取尺度 $r$ 的光滑分割，$\chi_i$ 同[对易子末节](bracket.md)。记尺度范数为 $\|f\|_\infty+r\|\nabla f\|_\infty$。该范数至多一且支在半宽 $O(r)$ 的 $f$ 满足

$$
 \|L_f u_H\|_2\lesssim r^{1/2},\quad
 \|M_f(a,H)\|_2\lesssim r^{p+1/2},\quad
 \|D_z(f(y)a)\|_{L^2(E M M)}\lesssim r^{1-\varepsilon}.             \tag{6}
$$

前两式用[法向块 (2)](../../20261211-ising-c4-05/energy/block.md)及[质量 (9)](../../20261211-ising-c4-05/energy/measure.md)。最后一式先有较弱上盖 $O(r^{(p+1/2)/2})$，直接用 $E[M(\operatorname{supp} f)M(P)]$ 及 Cauchy。但以下要在同一小片两端同时出现量时，具体按下一段的两端质量上盖。若使用 $r^{1-\varepsilon}$ 的写法，先对 $M(P)$ 作高矩 Hölder。其任意固定高矩由逐格的统一高矩与 $O(R^{-4})$ 的远环一阶界插值求和。对需要的任意小 $\varepsilon>0$，对 $M(\operatorname{supp} f)$ 在一次上界 $O(r^2)$ 和某一高矩上界间插值即可。

先说明 $Q(fa,qb)=Q(f, qab)$。将两权同时分片，只余 $O(r^{-2})$ 对近片。在 $\delta$ 乘积中 $ab$ 乘无乘子两法向项严格相同，至少含一个 $M$ 的余项每对为 $O(r^{p+1})$，故总和趋零。势和跳项逐记录相同，因为 $a,b$ 在两点取值时只读同一张面。比较 $d$ 的乘积减去 $D$ 的乘积，写
$D_z v_y=f(y)D_z a$，$c_H(v_y-v_z)=(f(y)-f(z))a c_H$。两端 $D$ 同向项与 (1) 第一项相消，两个 $c_H$ 相乘项逐记录相同。两端 $D$ 交叉项含 $f(y)q(z)$，总费用受 $E M M$ 在 $|y-z|\lesssim r$ 的质量控制，趋零。一个 $c_H$ 与一个 $D$ 交叉时，合并系数后只剩常数倍
$$
        c_H(y,z)(a D_z b\ \text{或}\ b D_z a)
                       [f(y)q(z)-q(y)f(z)]
$$
的积分，故仍只需在 $|y-z|\lesssim r$ 上计算。其绝对值由[标记稿 (4) 后](mark.md) 的 $O(r^{p-1})$ 消去。由有限个乘子固定后在每个小片上使用相同上盖，分割重数有界，得所示转移。

固定 $c=ab$。记 $Q_c(f,q)=Q(f,q c)$。刚证的转移与对称性使 $Q_c$ 对两空间模板对称。也有 $Q_c(1,q)=0$，直接用 $\delta1=A u_H$、$d1=0$ 和 $E[\delta(q c)u_{AH}]=E\int q c V dM$。这里只需要截断一到无穷的 $\delta$ 二次极限和 $d$ 范数趋零，见[尾部稿](tail.md)，故 $1$ 也可先换成等于一于支撑邻域的光滑紧支权。

最后用
$$
 Q_c(f,q)-\tfrac12 Q_c(1,fq)-\tfrac12 Q_c(fq,1).
$$
分别在两个位置乘 $\chi_i,\chi_j$ 后对所有近片对求和。等价地先对两模板对称化为 $[f(y)q(z)+q(y)f(z)-f(y)q(y)-f(z)q(z)]/2$。在同一近片对内各自减掉同一个中心的常数值，余下两因子在尺度范数中各为 $O(r)$。对尺度范数一的近片对，$|Q_c|\le C r$，由 (6)、$|c_H|^2\lesssim k$ 和 $\iint_{y\in B_{Cr}} (1\wedge |y-z|^2/r^2)E[k M M]\lesssim r$。故总费用 $O(r)$，趋零。这证明 (2)。

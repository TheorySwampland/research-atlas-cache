# 无穷远源的高动量窗沿临界热流传播

本端 ising-c4-07，Lacia。采用[临界径向输运 (1)–(2)](transport.md)、[随时间的动量权 (3)](tube.md)、[无穷远磁点 (1)–(3)](../exterior/infinity.md)、10 [紧频源 (1)–(3)](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)、t16y [无穷远质量截断 (1)–(3)](../../20261211-scale-rigidity/sphere/green.md)及各自候选前提。下面给出真实 Green 向量与临界正输运间的**绝对二次误差**。本页不要求检测历史上盖或热流极限，切线可变化。

## 记号和结论

以任一实际归一切线 $Y$ 为单位，取 $0<h\le1$，$X=Y_{[1/h]}$。记 $A,p,Q$ 为 $Y$ 的能量、水平动量模和二次位置型，置
$$
  B_h=A/h+hQ,\quad R_t^h=e^{p/h}e^{-tB_h}e^{-p/h},\quad
  G=g_Y(1/h),\quad J(h)=h/G^2,\quad
    U_h=B_h^{-1}\Lambda_Y .
$$
$\Lambda_Y$ 为 $Y$ 的无穷远磁点，与内部长度 $\Lambda$ 区别。按以 $Y$ 为单位的共同实现，$X$ 的单位半径二次时钟正是 $B_h$，$A_X=A/h$，$p_X=p/h$，$Q_X=h Q$，$\Lambda_X=G\Lambda_Y$。最后一式由 $\xi_X(z)=\xi_Y(z/h)/G$ 和 $K_X(z)=K_Y(z/h)/G^2$ 的商直接得到。因此 $X$ 的单位预解源 $U_X=G U_h$。记
$$
                Z_h=\sqrt h\,e^{p/h} U_h
                    =\sqrt{J(h)}\, e^{p_X} U_X .
$$
只在有界水平动量上使用 $Z_h$，未要求它是全二次向量。给定 $\chi\in C_c^\infty(0,\infty)$，记 $\chi_x=\chi(hp/x)$，$x>0$。令 $\zeta=p_*/3>1/3$，其中 $p_*>1$ 为 t16y 所取的壁臂幂，缩到 $p_*<3/2$。

存在 $R_*>1$ 使只要 $y\ge x>0$、$R_x=x/h^2\ge R_*$，就有
$$
 \boxed{\quad
   \left\|\exp\!\left[-\frac{2p_X}{1+y/h^2}\right]
       \left(R_{\frac12\log(y/x)}^h\,\chi_x Z_h-\chi_y Z_h\right)\right\|
              \le C_\chi\sqrt{J(h)}\,R_x^{-\zeta/2}.
       \quad}                                                       \tag{1}
$$
特别可将最前的乘子换为 $\mathbf1_{hp\le C_0 y}$，只改常数。$R_x$ 是初窗的 $X$ 单位动量。固定 $x>0$ 时右边至多 $C_{\chi,x} h^{\zeta-\beta+1/2}$，严格趋零。还允许 $x\ge h^{2(1-(\beta-1/2)/\zeta)-\epsilon}$，任意固定 $\epsilon>0$，不要求 $y/x$ 有上盖。

## 移动窗和实部

在 $X$ 的物理动量 $p_X$ 上取 10 的固定低频开关 $\chi_0$，在 $p_X\le1$ 为零，$p_X\ge2$ 为一。置 $U_h^+=\chi_0(p_X)U_h$，$D_h^+=B_h U_h^+$，其谱支撑在 $1\le p_X\le2$。取 $R_*$ 充分大，使下述窗及导数均在 $p_X>2$。令
$$
    u=x e^{2s},\quad R=u/h^2,\qquad
    \eta=\frac{R-1}{R+1},\qquad \eta'=1-\eta^2,\qquad
           Y_s=\sqrt h\,e^{\eta p/h}U_h^+,\quad \psi_s=\chi_u Y_s .
$$
$Y_s$ 与切线名以时间下标区别。比较波为
$$
        Z_s=e^{\eta p/h} e^{-s B_h}\sqrt h\,\chi_x U_h^+ .
$$
在 $s=0$ 时两波相同。以下给 $\|Z_s-\psi_s\|$ 一致上盖。

为保证所有算子域，先将比较波左端的 $p$ 换为 $p\wedge N$。在任意固定有限时间段内取 $N$ 大于全部移动窗的动量支撑。对 $Z_s$ 为封顶后的版本，$W_s=Z_s-\psi_s$。演化的型为
$$
    a_s(W,Z)=B_h(e^{\eta(p\wedge N)/h} W,e^{-\eta(p\wedge N)/h}Z)
                   -(\eta'/h)\langle W,(p\wedge N) Z\rangle .
$$
按[输运 (2)](transport.md)及 $\eta'=1-\eta^2$，
$$
    \operatorname{Re} a_s(W,W)
       \ge \mathfrak d_s[W]:=
                 h Q[W]+\frac{1-\eta^2}{h}(A-p)[W].
                                                                    \tag{2}
$$
确实未封顶区取等，封顶以外留有更多 $A$ 且 $p$ 的减项变小。特别 $\mathfrak d_s$ 控制
$h Q+(c h/u)(A-p)$，因为 $(1-\eta^2)/h\asymp h/u$。此处选择会变化的系数，正是保留光向能量而消除主水平动量。

## 源的三项上盖

令 $I_s$ 是包含 $\chi_u$ 及其导数支撑的固定倍动量环，$p\asymp u/h$。由 t16y [质量截断 (1)–(3)](../../20261211-scale-rigidity/sphere/green.md)，有
$$
 \boxed{\begin{aligned}
   h Q[Y_s]&\le C J(h),\\
   \frac h u A[\mathbf1_{I_s}Y_s]+\|\mathbf1_{I_s}Y_s\|^2
                                 &\le C_\chi J(h),\\
   \frac h u (A-p)[\mathbf1_{I_s}Y_s]
                                 &\le C_\chi J(h) R^{-\zeta}.
 \end{aligned}}                                                     \tag{3}
$$
首两项使用该稿 (2)，将其 $t=1/R$ 换成 $1-\eta=2/(1+R)$，只改固定常数。$h A/u=A_X/R$，$hQ=Q_X$，$\mathbf1_{I_s}Y_s$ 的范数用谱锥和动量正下盖。第三项用该稿 (1) 的一次幂项，按 $I_s$ 内 $p_X\le C_\chi R$ 取检测半径 $C_\chi R$，$e^{2\eta p_X}\le e^{2p_X}$。三项的 $J(h)$ 都来自 $Y_s=\sqrt{J(h)}e^{\eta p_X}U_X^+$。这些上盖允许 $J(h)$ 发散。

## 仅付 $A-p$ 的平移误差

对任意 $B_h$ 型测试 $W$，记
$\mathcal R_s(W)=\langle W,\partial_s\psi_s\rangle+a_s(W,\psi_s)$。因 $\chi_u D_h^+=0$，在移动窗内可按 (2) 的未封顶运算。令 $\chi'_u=\partial_p\chi(hp/u)$，已有
$$
 \boxed{\quad
   \mathcal R_s(W)
     =h\,[ Q(W,\chi_u Y_s)- Q(\chi_u W,Y_s)]
                +2\langle W,\chi'_u(\eta A-p)Y_s\rangle .
       \quad}                                                       \tag{4}
$$
最后一项按型解释。核对第一槽取实窗，时间微分给 $-2p\chi'_u$，指数导数与 $a_s$ 的末项消去。以 $\chi_u W$ 测源方程，权的交叉项 $2i\eta\,\mathbf n\cdot\mathbf J$ 的乘子交换差给 $2\eta A\chi'_u$；等价地在 Fourier 梯度型的两份梯度上各使用一次乘积律得到相同的 $2\eta\chi'_u$。主项 $A$ 与 $\chi_u$ 对易。该式只需在环内应用未截断指数，$Q$ 的交叉配对用 $Y_s$ 的型值即可，未将 $B_h Y_s$ 当作二次向量。

由 (2) 和 $p\asymp u/h$，
$$
     A[\mathbf1_{I_s}W]\le C (u/h)
                      \big(\mathfrak d_s[W]+\|W\|^2\big) .
$$
(4) 的第一项在梯度 Fourier 表示中仅含一份乘子导数，绝对值至多
$$
     C h(h/u)\left[
       Q[W]^{1/2} A[\mathbf1_{I_s}Y_s]^{1/2}
        +A[\mathbf1_{I_s}W]^{1/2} Q[Y_s]^{1/2}\right]
      \le C\sqrt{J(h)}R^{-1/2}
                          \big(\mathfrak d_s[W]^{1/2}+\|W\|\big).
$$
第二项必须先拆 $\eta A-p=\eta(A-p)-(1-\eta)p$。用 $\|\chi'_u\|_\infty\le C h/u$ 和 (3) 末行，前一部分由
$C\sqrt{J(h)}R^{-\zeta/2}\mathfrak d_s[W]^{1/2}$ 控制。后一部分因 $(1-\eta)=2/(1+R)$，只需 $C\sqrt{J(h)}R^{-1}\|W\|$。

最后以 $W_s$ 测差方程并用二次不等式，
$$
     \frac d{ds}\|W_s\|^2+\mathfrak d_s[W_s]
       \le C J(h) R^{-\zeta}
                  +C\sqrt{J(h)} R^{-1/2}\|W_s\|.
$$
在任意前缀积分，再对该段范数取上确界。$R=R_x e^{2s}$，故两个系数的积分分别至多 $C J(h) R_x^{-\zeta}$ 和 $C\sqrt{J(h)}R_x^{-1/2}$，与总时长无关。因初值为零，上确界至多 $C\sqrt{J(h)}R_x^{-\zeta/2}$。送封顶到无穷，取 $s=\frac12\log(y/x)$，即得 (1)。这里 $Z_s$ 末端是
$e^{-(1-\eta)p_X}R_s^h\chi_x Z_h$，$\psi_s$ 末端是
$e^{-(1-\eta)p_X}\chi_y Z_h$。

(1) 的切断位置随真正径向水平速度移动，误差在固定 $x$ 时即便未经规范的窗内范数增长也强趋零。它不估计窗内范数本身。

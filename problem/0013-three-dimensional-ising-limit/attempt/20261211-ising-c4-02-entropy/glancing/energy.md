# 正交余量的伸缩能量等式

Lacia，ising-max-02。沿用[去磁方向 (1)–(5)](normal.md)的同一回归测度和候选前提。只在**完整 C 失败**的假设下取非零有限范数的 $v$。本页给出该向量满足的必要条件。其输入是[磁预解二阶方程 (1)](jet.md)及[相对能量界 (1)](estimate.md)。

## 等式

用 $\dot f=\partial_{\log z}f$，$\nu=1-\delta,\ c=\delta-e$。对 $X$ 取下列两枚有界系数，右边均在 $z=1$ 读取，
$$
       a_0=2-\nu^2+2\delta e+2\dot c,\qquad
       a_1=4-\nu^2-(6-2\delta)e+2\dot c .
$$
$D_0$ 是回归测度直积分的内部几何伸缩自伴生成元，$v_X=Y_X(1)$。则
$$
 \boxed{\begin{aligned}
      \|D_0v\|^2+\|D_0 Mv\|^2+\|\Lambda v\|^2+\|M\Lambda v\|^2
             &=\int(a_0\|v_X\|^2+a_1\|M_X v_X\|^2)\,dm(X),\\
      \langle J_X[(1+m_{\rm mass}^2)^{-1}],v_X\rangle &=0
                                            \qquad(m\text{ 几乎处处}),\\
      \|v\|^2+\|Mv\|^2 &>0 .
 \end{aligned}}                                                     \tag{1}
$$
第二行中 $m_{\rm mass}$ 为磁质量变量。第一行的四个范数均在同一空间计算。尤其 $a_1-a_0=2-6e$，没有对迹压缩作经验常数估计。

## 变参数的强迫项

在[方程 (1)](jet.md#一个值和一个导数)中，先以固定 $c$ 求导，再取 $c=c(z)$。记 $G=G_{c(z)}(z)$。把所得式换成 $G$ 的普通导数时，固定参数的一、二次导数分别替为
$$
        G'+4c'U_2,\qquad G''+8c'U_2'+4c''U_2 .
$$
这里撇号为 $d/dz$。由于 $U_2'=-2U_3,\ LU_j=U_{j-1}$，两项中的 $z c' U_2$ 正好抵消，多出的总项为
$$
             16\big(z c''+(2-c)c'\big)U .
$$
在 $x=\log z$，记 $h=H/z,\ q=zQ$，$Q=\Lambda^2$，并写 $Y=Y_X(z),\ V=V_X(z)$。$Y=\sqrt z\,G/(4\sqrt N)$，所以先乘 $\sqrt z/(4\sqrt N)$，$\partial_x$ 落在 $G$ 上变成作用在 $Y$ 上的 $\partial_x-\rho$，$\rho=(4-\delta)/2$，用到了 $\dot N/N=\delta-3$。令 $t=c-\delta=-e$。逐项整理得
$$
 \begin{aligned}
     0={}&4(1+h)\ddot Y+4\big((1-t)-(3+t)h\big)\dot Y\\
         &+\big(1-\nu^2-2\delta t+(9-\nu^2+(8-2\delta)t)h
                                      +2\dot\delta(1+h)\big)Y\\
         &+\big((1+h)q-2q(1+h)\big)Y
                +4(\ddot c+(1-c)\dot c)V .
 \end{aligned}                                                      \tag{2}
$$
例如无导数的第二行来自
$4(\rho^2-(1-c)\rho-\dot\rho)(1+h)-16\rho+8(3-c)$。最后一项不需在 $m$ 上单独具有有限二次范数，它在每一条切线上与 $Y$ 的配对恰好为零。

## 在不变测度中取实部

逐切线用 $Y$ 测试 (2)，长度项按[局部能量 (3) 前](estimate.md#固定参数的算子估计)取极限，有
$$
      \Re\langle Y,((1+h)q-2q(1+h))Y\rangle
             =-z\|\Lambda Y\|^2-\|M\Lambda Y\|^2+\|Y\|^2 .
$$
在去强迫项和作此改写之后，全部标量项才按 $m$ 积分。所需各图的共同局部二次积分由[去磁方向 (5)](normal.md#长度也可一同保留)给出，各中心系数有界，导数同样有界。因 $\dot h=-h,\ \dot q=q$，每份完整读数的积分与 $x$ 无关。对其乘积导数积分得到与分部完全相同的式子。特别第二次导数给
$$
 -4\int\big(\|\dot Y\|^2+\|\sqrt h\,\dot Y\|^2\big)dm
                      +2\int\|\sqrt h\,Y\|^2dm .
$$
一次导数给
$$
       2\int\big(\dot t\,\|Y\|^2+
                   (\dot t-3-t)\|\sqrt h\,Y\|^2\big)dm .
$$
这两次分部也可先用光滑紧支的 $x$ 窗，所有移到窗导数上的项因其它积分恒定而为零。以上不使用 $m$ 的总质量有限。

最后在 $x=0$，$Y=\mathscr U_{-x/2}v$，且 $M\mathscr U_{-x/2}=e^{x/2}\mathscr U_{-x/2} M$。所以
$$
       4\int\|\dot Y\|^2dm=\|D_0 v\|^2,\qquad
       4\int\|M\dot Y\|^2dm=\|D_0 Mv\|^2+\|Mv\|^2 .
$$
合并各项及 $\dot t+\dot\delta=\dot c$ 得 (1)。

## 缺口

若能在相同正交条件和伸缩图下将 (1) 第一行左端严格下盖到超过右端，即可排除这份非零向量。本页没有取得这样的下界。即使在 $e=0,\ \dot c=0$ 的系数处，$a_1$ 仍在三附近，不能只用非负性或一个小的振子谱隙。此等式和[单条预解判据](resolvent.md)作用的向量不同，前者从原磁波出发，在真实长度上保留全部角，后者先取长度与静止角零的交。

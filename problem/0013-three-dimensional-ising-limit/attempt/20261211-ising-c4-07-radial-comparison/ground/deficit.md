# Green 径向密度中未被弱极限读到的部分仍非增

本端 ising-c4-07，Lacia。采用[移动 Green 窗 (1)](green.md)、[全内部强极限 (1)](internal.md)、10 [无穷远源入口 (1)–(8)](../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md)、[实磁源 (4)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)、t16y [动量截断 (1)](../../20261211-scale-rigidity/sphere/green.md)及各自候选前提。固定一条实际切线 $Y$。此页 $X_j=Y_{[1/h_j]}$ 是改到大尺度的切线，$h_j\downarrow0$，字母和 10 入口稿相对调。$R_j=h_j^{-2}$，$m_{X_j}$ 为 10 [无穷远源 (2)](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)中相应的非增径向密度。

## 结论

设 10 入口稿 (1) 的历史量在这列上一致有界。记
$$
    J_j=\frac{h_j}{K_Y(1/h_j)},\qquad
    D_j(q)=J_j\,m_{X_j}(qR_j)\quad (q R_j\ge3).
$$
$D_j$ 在正紧段上有一致上盖，由入口稿 (2)。取子列使它在极限函数的所有连续点收敛到某个局部有界非增函数 $D$，并取同一子列上的 10 入口弱极限。按其 (4)–(5)，以 $C$ 为长度初值，$V(q)=e^{-q\Lambda^2/2}C$，$\Lambda$ 是 $Y$ 的内部长度。$C$ 可为负阶向量，$V(q)$ 在 $q>0$ 光滑。

则
$$
 \boxed{\quad
      D(q)-2\pi\|V(q)\|^2
             \quad\text{有一个非负且非增的版本}.
       \quad}                                                       \tag{1}
$$
特别在正半轴的分布意义下，
$$
              -D'(q)\ge2\pi\|\Lambda V(q)\|^2 .
$$
若在某个连续点有 10 [实磁源 (4)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md#移动的一枚半径)的径向范数下盖取等，则在该点以后的全部连续点也取等。这里只是弱极限到径向密度的差，不是该稿中另一次长度窗 Cauchy 的差。

## 一份移动窗的范数

沿用[移动 Green 窗](green.md)的 $Z_h=\sqrt{J_j}\,e^{p_{X_j}} U_{X_j}$，本页略去 $h=h_j$ 的下标。$p$ 是 $Y$ 单位动量模。令 $x>0$ 固定，取 $\chi\in C_c^\infty(0,\infty)$，写 $\chi_x=\chi(hp/x)$。有
$$
    \lim_{j\to\infty}\|\chi_x Z_h\|^2
                    =\int_0^\infty |\chi(q)|^2 D(xq)\,\frac{dq}q .
                                                                    \tag{2}
$$
确实回到 $X_j$ 的单位，左边未取极限前为
$$
      J_j\int e^{2p'}|\chi(p'/(R_j x))|^2\,d\nu_{U_{X_j}}(E,p').
$$
在此窗内可把测度换成 $(E/p')d\nu$。绝对误差由 t16y [径向虚移 (1)](../../20261211-scale-rigidity/sphere/green.md)的一次项至多 $C_{\chi,x} J_j R_j^{-\zeta}$，其中 $\zeta>1/3$。$J_j\le C R_j^{\beta-1/2}$，故误差消失。由径向能量密度定义，换后为 $J_j\int e^{2p'}|\chi|^2 W(p')^2 m_{X_j}(p')\,dp'$，$W(p')^2=e^{-2p'}p'^{-1}(1+O(1/p'))$。换元 $p'=R_j x q$ 即得 (2)。

## 起始角束

令 $\mathcal K_{h,x}$、$\mathcal G_x$ 如[径向投影稿](projection.md)。当 $x=1$，
$$
       \mathcal K_{h,1} \chi_1 Z_h
               \rightharpoonup
                    \sqrt{2\pi}\,\mathcal G_1[\chi(b)V(b)] .
                                                                    \tag{3}
$$
为核对常数，按 10 入口稿参数 $s=1-\sqrt{1-2h^2}$，$\epsilon$ 满足 $1/h=(\epsilon^{-1}+\epsilon)/\sqrt2$。则 $s/h^2\to1$，$\epsilon/(h/\sqrt2)\to1$。在 $a,b,|k|$ 有界且 $b$ 离零的测试上，先将 $\mathcal K_{h,1}$ 中 $U_{h/\sqrt2}$ 换为 $U_\epsilon$，弱极限不变，由 (2) 和两推进之差强趋恒等。推进后的 $s P_{X_j}$ 和 $h^2 p_{X_j}$ 在此紧段都趋于 $b$，且自动避开低频开关。

与 10 所取 $U_\epsilon [ sP_{X_j} e^{(1-s)P_{X_j}} U^+_{X_j}/g_Y(1/h)]$ 相比，本页向量在上述谱带另乘
$$
     \sqrt h\ \chi(h^2p_{X_j})
       \frac{e^{p_{X_j}}}{\sqrt{I_0(2p_{X_j})}}\,
       \frac{e^{sP_{X_j}}}{sP_{X_j}}
       \ \longrightarrow\
       \chi(b)\,(4\pi b)^{1/4}\frac{e^b}{b}.
$$
上式在搬移后读。余量对所取紧段一致，10 的向量本身二次有界，故按其弱极限
$e^{-b-k^2/(2b)} b^{1/2}V(b)$ 相乘，结果为
$\chi(b)\sqrt{2\pi}(\pi b)^{-1/4}e^{-k^2/(2b)} V(b)$，正是 (3)。所取测试稠密，故得全空间弱收敛。

## 同一初值的正向传递

对 $x>0$ 写 $F_j(x)=\mathcal K_{h,x}\chi_x Z_h$。取任意 $y>x$，选 $0\le\omega\le1$ 光滑紧支于正半轴，在 $\chi$ 的支撑上为一。记
$$
   P_{j,y}=\omega(hp_{\epsilon_h(y)}/y),\qquad
      L_h(y,x)=\mathcal K_{h,y}R_{\frac12\log(y/x)}^h\mathcal K_{h,x}^* .
$$
由[移动 Green 窗 (1)](green.md)，
$$
 \boxed{\qquad
        F_j(y)=P_{j,y} L_h(y,x) F_j(x)+o_{L^2}(1).
       \qquad}                                                      \tag{4}
$$
确实 $\mathcal K_{h,x}$ 是等距，$\mathcal K_{h,y}$ 搬移水平模为 $p_{\epsilon_h(y)}$。末端 $\omega$ 使 $hp\le C y$，故该稿的误差适用。$P_{j,y}$ 强趋 $\omega(b)$。按[全内部双向极限 (1)](internal.md)，(4) 中的收缩和其伴随同时强趋
$$
          \omega(b)\mathcal G_y
                   e^{-(y-x)b\Lambda^2/2}\mathcal G_x^*
$$
及其伴随。因此传递前的弱极限可以进入 (4)。

每份 $F_j(x)$ 的弱极限在 $\operatorname{Ran}\mathcal G_x$，由[径向投影 (1)](projection.md)；并且只支在 $b\in\operatorname{supp}\chi$，因任何在支撑上为一的 $\omega$ 都可这样使用。结合 (3)，对 $y>1$ 用 (4) 取 $x=1$，得期望的弱极限。对 $x<1$ 取 $y=1$，从其任意弱极限向前传播，因去掉两份等距后 $e^{-(1-x)b\Lambda^2/2}$ 是单射，起端也由 (3) 唯一确定。$V(b)=e^{-(1-x)b\Lambda^2/2}V(xb)$ 正好满足该式。于是对每个固定 $x>0$，有
$$
       F_j(x)\rightharpoonup F(x)
                       =\sqrt{2\pi}\mathcal G_x[\chi(b)V(xb)] .
$$

在 (4) 中减去这个固定极限。由正向强收敛，
$$
           \lim_j\|F_j(y)-F(y)\|^2
                   \le\lim_j\|F_j(x)-F(x)\|^2 .
$$
两边的极限均由 (2) 及弱收敛存在，故
$$
   0\le\int|\chi(q)|^2\big[D(yq)-2\pi\|V(yq)\|^2\big]\frac{dq}q
     \le\int|\chi(q)|^2\big[D(xq)-2\pi\|V(xq)\|^2\big]\frac{dq}q .
$$
取窗的平方按 $dq/q$ 逼近 $q=1$ 的点质量，对任意两连续点得所需次序。以右连续版本补上其余点，证 (1)。这里不需要同时选出不可数多份弱收敛子列，(3) 的列已经足够。

本页没有排除一份正的非增残差；正向收缩允许这样的残差。若初始切线也随 $j$ 变化，另需将[全内部极限](internal.md)传到变化起点，此页不作该延伸。

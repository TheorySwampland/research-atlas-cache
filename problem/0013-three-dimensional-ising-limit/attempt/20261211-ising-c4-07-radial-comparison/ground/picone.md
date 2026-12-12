# 二次时钟的梯度比与记录导数

本端 ising-c4-07，Lacia。沿用[联合型 (1)–(2)](../shell/form.md)、[梯度交织 (1)](../shell/transfer.md)、[算子域 (2)–(5)](../review-heat/graph.md)及各自候选输入。特别联合型入域取 [t16x](../../20261211-ising-kac-fold/mirror/domain.md) 或 [05](../../20261211-ising-c4-05/evolution/domain.md)。在任意一条实际切线上固定单位正磁窗 $H$，$h=u_H$，$M=M^H$，$d\mu=\pi(d\xi)M_\xi(dy)$，$Dh=1$。写 $A=D^*D$，$w(y)=1+|y|^2$，$B=B_w=D^*wD$ 取[最大型域](../review-heat/clock.md)。以下常数对切线一致。

## 有界速度与型域

取 $N\ge1$，$c=1+(|y|\wedge N)^2$。写 $B_c=D^*cD$，$\|U\|_c^2=\int c U^2 d\mu$。用 $\delta=D^*$，$d$ 为联合型的反对称微分，$d\nu=E M(dy)M(dz)$ 的积分一律在同一面记录上计算。定义

$$
 \mathfrak h_c(V,W)
    =\langle\delta(cV),\delta(cW)\rangle
       +\frac12\int c_y c_z\,dV(y,z)dW(y,z)\,d\nu ,
$$

域取联合型域 $\mathscr V$ 中满足 $\int J_c V^2 d\mu<\infty$ 的向量，$J_c(y)=\int k(y,z)(c_y-c_z)^2 M(dz)$。于是 $cV\in\mathscr V$，见[算子域 (3)](../review-heat/graph.md)。$J_c$ 可积，且域在有限组坐标的 Lipschitz 复合下封闭，允许加常数。对联合型先按核逼近与链式法则作光滑复合，记录导数和跳差均有平方上盖，再作 Lipschitz 逼近。常数在联合域且导数为零。对分段光滑复合可用记录微分在等值集上的局部性，证明同真面标量，取趋零、导数有界且逐点趋于该等值指示的一元函数。这里的域无须另证闭合。

若 $v\in\operatorname{Dom} B_c\cap L^q(\pi)$、$q>2$，则 $Dv$ 在上述域中，且

$$
     d(Dv)=0,\qquad \mathfrak h_c(Dv,W)=\langle B_c v,\delta(cW)\rangle .
                                                                    \tag{1}
$$

确实[算子域 (2)](../review-heat/graph.md)给 $v\in\operatorname{Dom} A$，该稿 (5) 和[跳项上盖 (2)](../review-heat/majorant.md)给 $J_c$ 加权可积。无权交织给 $\mathfrak h(Dv,Dv)=\|Av\|^2$，由联合型分解得 $d(Dv)=0$。

还有统一界

$$
            \mathfrak h_c(1,1)=\|B_c h\|^2\le C .                 \tag{2}
$$

用[二次权远环 (3)](../../20261211-scale-rigidity/traceprobe/bracket.md)。$h$ 在正高度有固定有界壳代表，各半径 $R\gg1$ 二幂环的权和一次尺度导数至多 $C R^2$，故贡献至多 $C R^{1-p}$，$p>1$。封顶折角可在固定倍环内光滑逼近并保持上述尺度界。先对有限环和测试，按二次型配对取极限，再以对偶得到相同算子范数界。尾在无权型配对中可按固定 $N$ 的有界权及 $Dh\in L^2(\mu)$ 撤去。近区用[参考窗稿](../review-heat/regular.md)的固定尺度通量界。

## 加权 Picone 公式

置

$$
 \mathcal E_c^V(r)=
     \int c_yc_z\big[V_y^2|D_zr_y|^2+
          k(y,z)V_yV_z|r_y-r_z|^2\big]\,d\nu ,
       \qquad \mathcal E_c=\mathcal E_c^1 .
$$

对 $V\ge0$，$r$ 有界，且 $V,r,Vr,Vr^2$ 均在上述域，乘积法则成立时，

$$
 \boxed{\quad
      \mathfrak h_c(Vr,Vr)-\mathfrak h_c(V,Vr^2)
                            =\mathcal E_c^V(r).\quad}                \tag{3}
$$

下文的乘子均有固定正分母，涉及的乘积是光滑或分段光滑的 Lipschitz 复合。先将 $\delta$ 项用无权 $\mathfrak h$ 展开。无权差
$\mathfrak h(cVr,cVr)-\mathfrak h(cV,cVr^2)$
中势项消去，记录导数产生 $c_y^2 V_y^2 |D_z r_y|^2$，位置跳差恰给 (3) 右侧的跳项。还要加入两份反对称微分差。一对位置上记 $a_y=D_z V_y+c_H(y,z)V_y$、$e_y=V_y D_z r_y$，交换两位置定义 $a_z,e_z$。则 $d(Vr)$ 的两端是 $r_y a_y+e_y$ 与 $r_z a_z+e_z$，$d(Vr^2)$ 两端是 $r_y^2 a_y+2r_y e_y$ 与 $r_z^2 a_z+2r_z e_z$。带 $c$ 的微分只需将相应端乘 $c_y,c_z$。所以在

$$
 c_yc_z\big[|d(Vr)|^2-dV\,d(Vr^2)\big]
             -\big[|d(cVr)|^2-d(cV)\,d(cVr^2)\big]
$$

中，两端交叉项逐点抵消，留下 $(c_y c_z-c_y^2)e_y^2+(c_y c_z-c_z^2)e_z^2$。乘 $1/2$ 积分便证 (3)。此法不对单独的 $c_H^2 V_y^2$ 作近对角积分。

若 $|r|\le1$，再对 $r/2$ 和 $(1-r^2/4)^{1/2}$ 用 (3) 并相加，两个一次项之和是 $\mathfrak h_c(V,V)$。用非负性及两函数在 $[-1,1]$ 上的 Lipschitz 界，得

$$
       \mathfrak h_c(Vr,Vr)\le4\mathfrak h_c(V,V)+C\mathcal E_c^V(r).
                                                                    \tag{4}
$$

这里也要求两份复合合法。特别当 $r=F/(G+b)$，$b>0$，$0\le F\le G$，且 $V=F$ 或 $G+b$ 时，诸乘积对 $(F,G)$ 在此闭锥上有有界一阶偏导，先投到此锥或作截断即可。等式 (4) 省去了对 $\delta(cV)$ 再求一阶微分。

## 对数与两枚近本征函数

取一或两份 $v_j\in\operatorname{Dom} B_c\cap L^q$，$q>2$ 及该范数可随输入变化。令 $v=\sum v_j$，$F=Dv_1$，$G=Dv$，要求每份梯度非负，$\|v_j\|_2\le C_0$。取 $0\le\lambda\le C_0$，设
$\sum_j\|(B_c-\lambda)v_j\|_2\le e\le1$。当 $0<b\le1$，有

$$
 \boxed{\begin{aligned}
       \mathcal E_c(\log(G+b))&\le C(1+e/b)^2,\\
       \mathcal E_c^{G+b}\left(\frac F{G+b}\right)&\le C(b+e).
 \end{aligned}}                                                     \tag{5}
$$

常数只依赖候选输入和 $C_0$。先证第一行。用 (3) 取 $V=G+b$、$Vr=1$，由 $(s-t)^2/(st)\ge|\log s-\log t|^2$，左边 $\mathcal L$ 满足

$$
 \mathcal L\le
 \mathfrak h_c(1,1)-\mathfrak h_c(G+b,1/(G+b)).
$$

按 (1) 第二项中来自 $\lambda v$ 的配对为 $\lambda\int c G/(G+b)d\mu\ge0$，其余项的绝对值至多 $(e/b+C)\sqrt{\mathfrak h_c(\phi,\phi)}$，$\phi=b/(G+b)$。因 $\phi$ 作为 $\log(G+b)$ 的函数为一压缩，(4) 取 $V=1$ 给 $\mathfrak h_c(\phi,\phi)\le C(1+\mathcal L)$。解此二次不等式即可。

再取 $r=F/(G+b)$，记第二行左侧为 $\mathcal R$。由 (3) 得

$$
 \mathcal R=\|B_c v_1\|^2-\langle B_c v+b B_c h,\delta(c F r)\rangle .
$$

第一项与 $\lambda\int cF^2 d\mu$ 相差至多 $C e$，第二项中来自 $\lambda v$ 的配对为 $\lambda\int cG F^2/(G+b)d\mu$。两者主项之差最多 $C b$，因为 $F^2/(G+b)\le F$ 且 $\int c\,d\mu$ 统一有界，见[参考窗 (1)](../review-heat/regular.md)。由 (4) 得 $\|\delta(c F r)\|^2\le C(1+\mathcal R)$，这里 $\mathcal E_c^F(r)\le\mathcal R$。故
$\mathcal R\le C(b+e)(1+\sqrt{\mathcal R})$，即证。两项都没有用于所有联合边的额外谱隙假设。

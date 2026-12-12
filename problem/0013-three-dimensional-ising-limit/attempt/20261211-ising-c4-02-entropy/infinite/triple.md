# 无穷测度下三动量配对的有限部分

Lacia，ising-02。模型及回归平衡测度 $m$ 见[双动量长度核](kernel.md)。采用 08 [单切线的三参数置换 (1)、(4)–(5)](../../20261211-ising-c4-08-even-spectrum/permutation.md)、[标量右逆 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)、本端[有限中心窗的有理积分 (2)](kernel.md)、[端点平衡 (1)](balance.md)、[光线配对连续性 (1)](continuity.md)及各自上游。均为候选。**本页只在三个动量均非零的开象限内取连续极限。** 尚未把此有限部分当作正定核或证明迹消失。

## 结论

令 $h=h_R$ 为[平衡中心窗](balance.md)。记
$$
 \begin{gathered}
  A_h=\int h^2 a(X)dm,\qquad
  Q_X(x,y,z)=\langle Z_x,\nu(y)Z_{-z}\rangle_X,\qquad
  Q_h=\int h^2 Q_X dm,\\
  Q^0(x,y,z)=
       \frac{4\mathbf1_{xz<0}|xz|\,y^2}
                    {(|x|+|z|)(|x|+|y|+|z|)^2},\qquad t=|x|+|y|+|z|,\\
  L(x,y,z)=\mathbf1_{x,y,z\ \text{同号}}\frac{729 |xyz|}{t^6}.
 \end{gathered}
$$
$Q_X$ 的三槽次序与 06 [对称余项 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md)相同，勿与[双动量长度核](kernel.md)的二参数 $Q$ 混淆。这里 $a(X)=\|\Lambda Z_1\|_X^2$。以 $G_M$ 表 08 置换稿的显式质量核，$F_X$ 表该稿用 $D_X[G_M(x,-z,y)]$ 为特解的对称余项。置
$$
                     C_h=\int h^2 F_X(1,1,1)dm .
$$
则存在实连续函数 $F$，三槽完全对称、同时反号不变、齐次次数 $-3$，$F(1,1,1)=0$，使
$$
  \boxed{\quad
       Q_h-A_h Q^0-C_h\,y^2(x+z-y)^2 L
                    \longrightarrow y^2(x+z-y)^2 F(x,y,z)
                      \quad (xyz\ne0).
       \quad}                                                       \tag{1}
$$
收敛在上述开集局部一致，极限不依赖[平衡中心窗](balance.md)的具体选择。两项扣除各有一个标量系数，$A_h$ 与真剪切谱有关，$C_h$ 可用单个同号读数取得。若只需混号，$L=0$，无需 $C_h$，也不需[光线配对连续性](continuity.md)或中心窗对一般连续读数的平衡。混号情形仍采用[有理谱平衡](kernel.md#纯剪切的质量参照)中 $\int\dot a\,dm=0$。

在 $m$ 有限时，06 规范的全余项等于 $F+C L$，其中 $C=\int F_X(1,1,1)dm$。因此同号扣除并没有断言有限剪切情形下这枚自由参数必为零。对 $m$ 无穷，$F$ 只代表按此法归一的有限部分。

## 先保留精确的置换对称性

若三槽同号则置 $T=0$。若混号，令 $b$ 为三个数中与另两个异号者的绝对值，$a,c$ 为其余两个绝对值，置
$$
              T(x,y,z)=\frac{b}{(a+b)(b+c)t^2} .
$$
定义
$$
  \begin{aligned}
     F_h(x,y,z)&=\int h^2 F_X(x,y,z)dm+A_h T(x,y,z),\\
     d_h(x,y,z)&=\int h^2 D_X[G_M(x,-z,y)]dm
                  -\frac{4A_h}{\pi}\int_0^\infty G_M(x,-z,y)dM .
  \end{aligned}
$$
由 08 置换稿 (1)、(5) 的特解换算，
$$
      Q_h-A_h Q^0=d_h+y^2(x+z-y)^2 F_h .                            \tag{2}
$$
$F_h$ 完全对称且同时反号不变，$d_h\to0$ 局部 $C^\infty$，后者用[有理积分 (2)](kernel.md#纯剪切的质量参照)。$F_X$ 在动量开象限内的每个紧片有关于 $X$ 的统一上盖，由该稿的解析除法。也可在 $x+z=y$ 处固定 $y,z$，直接用 $v_x$ 的两次导数及 $\nu(y)Z_{-z}$ 的统一上盖。因此这些有限窗积分都存在。

## 固定两个绝对值之和

取 $p,r,p',r'\ne0$，$p,p'$ 同号，$r,r'$ 同号，且
$$
                  |p|+|r|=|p'|+|r'|=d .
$$
以下 $d$ 是正数。则差
$$
     I_X=\frac{Q_X(p,y,-r)}{|pr|}
                       -\frac{Q_X(p',y,-r')}{|p'r'|}                \tag{3}
$$
在 $L^1(m)$ 中，$\int h^2 I_X dm$ 在各开域参数紧片上局部 $C^2$ 收敛至 $\int I_X dm$。此处可用 $d,|p|,|p'|,y$ 作参数。换 $h$ 为 $h\circ\sigma_s$ 对任意固定 $s$ 结果不变。

证明。按 08 [标量右逆 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)，用 $\mathscr X_j=L^j(S,dm;\mathcal K_{+,X})$ 表示物理中心上的空间，$j=1,2,\infty$。写 $\lambda=\Lambda$。对 $p\ne0$ 有分解
$$
    \begin{aligned}
    Z_p/|p|&=-b_p+t_p-l_p,\\
     b_p&=e^{-|p|\lambda}b^{\rm ang}_{\operatorname{sgn}p},\qquad
     t_p=\frac{1+|p|\lambda}{|p|}e^{-|p|\lambda}Z,\qquad
     l_p=|p|^{-1/2}\mathcal U_{1/|p|}l_{\operatorname{sgn}p}.
    \end{aligned}                                                    \tag{4}
$$
在 (4) 右端，$b^{\rm ang}_{+},b^{\rm ang}_{-}$ 表 08 的局部角向量及横反射像，$l_{+},l_{-}$ 表该稿的正交余波及横反射像，$\mathcal U_a f(\lambda)=a^{-1/2}f(\lambda/a)$。故 $l_p$ 在 $\mathscr X_1\cap\mathscr X_2\cap\mathscr X_\infty$，且随 $p$ 在 $\mathscr X_2$ 中有任意固定阶导数及长度幂权，见该稿 (2)。$b_p$ 在 $\mathscr X_\infty$ 中有长端指数上盖，参数导数只增加长度多项式。这里没有把 $b^{\rm ang}_\pm$ 当作普通角向量。

两槽同时取 $b$ 的乘积在 (3) 中精确消去。因改变 $|p|,|r|$ 时仅有两个相反的实指数乘子，均与中心投影和 $\nu(y)$ 对易。可先在任意有限中心及紧正长度带上计算，再去长度窗。其余各项如下。

* 同时取 $l$ 用 $\mathscr X_2$，关于两输入参数求导仍可。关于 $y$ 取至二阶导数时，有 $|\nu(y)|\le2$、$|\nu'(y)|\le\Lambda$、$|\nu''(y)|\le\Lambda^2$，按已有幂权即可。由位置概率的二阶矩，对每个向量在相应范数中可强微分。带 $h^2$ 的极限及导数收敛因 $h\to1$ 且有界，对参数紧片可用有限逼近。
* 出现 $t$ 时，按[混合 (2)](../balance/mixed.md)的长度二幂段估计，$\nu(y)t_p$ 的普通范数在 $\mathscr X_1\cap\mathscr X_\infty$，至二阶导数也一样。在小长度上用 $|\nu(y)|\le y^2\Lambda^2/2$ 和 $|\nu'(y)|\le |y|\Lambda^2$，大端用 $t_p$ 的指数。故可配 $b$，也可配 $l$ 及后者的 $\mathscr X_2$ 导数。两个 $t$ 相配时，短端带 $[u,2u]$ 用 $C u^{-1/2}$ 的 $\mathscr X_1$ 和 $\mathscr X_\infty$ 上盖再乘 $C u^2$，可和。支配收敛给相同的局部 $C^2$ 收敛。
* $b$ 和 $l$ 相配时用 $\mathscr X_\infty$ 与 $\mathscr X_1$。

为避免要求 $l$ 的导数在 $\mathscr X_1$，把两槽一起用 $\mathcal U_{|r|}$ 换元，例如
$$
    \int h^2\langle b_p,\nu(y)l_r\rangle_X dm
      =\frac1{|r|}\int (h\circ\sigma_{\log|r|})^2
           \langle b_{p/|r|},\nu(y/|r|)l_{\operatorname{sgn}r}\rangle_X dm .
$$
两个导数只落在光滑窗、$b$ 的指数和位置剖面上。前者的正阶导数一致趋零，后两者作用到 $b$ 槽后有一致的 $\mathscr X_\infty$ 上盖，逐中心强连续。故配 $l_\pm$ 后可按支配收敛取全部极限。对参数紧片，固定 $X$ 时 $h\circ\sigma_{\log|r|}$ 最终恒一，用相同上盖。两槽交换同理。

这证明 (3)。只把二阶导数用于中心积分后的差，未要求 $\partial^2 I_X$ 自己绝对可积。

## 混号与共振面

先取 $x=p>0,z=-r<0$，$|y|<p+r=d$。在 (3) 取 $p'=(d+y)/2,\ r'=(d-y)/2$，两者都正。由[有号双动量 (2)](../balance/high.md)或 (2)，在 $(p',y,-r')$ 的 $F_h$ 项消失。$Q^0(p,y,-r)/(pr)$ 只依赖 $d,y$，故两份相同。由 (2)、(3) 得
$$
     \frac{y^2(p-r-y)^2}{pr} F_h(p,y,-r)
       =\int h^2 I_X dm+\frac{d_h(p',y,-r')}{p'r'}
                                 -\frac{d_h(p,y,-r)}{pr}.
$$
右边局部 $C^2$ 收敛，故即使在 $p-r=y$，对 $p$ 固定 $d,y$ 作二阶 Taylor 除法也得到 $F_h$ 局部一致收敛。一般混号中，先同时反号及置换成 $a,b,-c$，$a,b,c>0$ 且 $a\ge b$。此时 $|b|<a+c$，可用前段并留严格余量。因此混号全部有连续有限极限。

## 同号的唯一扣除

先取 $x,y,z>0$，$t=x+y+z$。置 $R_h(x,y,z)=F_h(x,y,z)/(xyz)$。由 (2)，
$$
           R_h=\frac{Q_h-d_h}{xz\,y^3(t-2y)^2}
                                   \qquad(t\ne2y).
$$
固定 $t,y$ 时任意两个 $(x,z)$ 分拆的 $R_h$ 之差由 (3) 及 $d_h\to0$ 得到极限。为覆盖 $t=2y$ 的情形，在目标三元组选最小坐标放中槽，故 $y\le t/3$。保持此槽把另两槽换成 $t/3,2t/3-y$。再将 $t/3$ 放中槽，把另两槽换成 $t/3,t/3$。两步均有严格余量，因此
$$
          R_h(x,y,z)-R_h(t/3,t/3,t/3)
$$
局部一致收敛。负象限用同时反号。

只剩共同尺度。令 $f(X)=F_X(1,1,1)$。在此点 $x+z-y=1$，故 $f$ 在 $K$ 上连续，由[单次光线配对 (1)](continuity.md)和质量谱的模糊连续性及两端增长界得出。$T(1,1,1)=0$，故 $C_h=F_h(1,1,1)$。同时伸缩动量，08 特解按质量同换元，因而对 $a>0$，
$$
      F_h(a,a,a)-a^{-3}C_h
          =a^{-3}\int\big((h\circ\sigma_{\log a})^2-h^2\big) f\,dm
             \longrightarrow0
$$
由[平衡窗 (1)](balance.md)知对正紧段一致。令 $a=t/3$，从 $R_h$ 还原 $F_h$，即得 $F_h-C_h L$ 全部局部一致收敛。极限为 (1) 的 $F$，有给定对称性及定标。齐次性也可从 (3) 的极限直接得到，因对三个动量同时放大 $a$，$I_X$ 缩放成 $a^{-1}I_{\sigma_{-\log a}X}$，整体绝对可积且 $m$ 不变。混号先在共振面外读齐次性，再用连续性。

**范围。** 对已取极限的 $F$，穿过坐标零轴的延拓见[零轴稿 (1)](axis.md)。本页未为有限窗列给出靠近零轴的统一界。同号扣除项 $C_h L$ 的系数未必有界，亦未证明 $y^2(x+z-y)^2 F$ 作为整个核有正号。由逐条正性推到有限部分时，须先确定所用试验是否将发散项消去。

# 剪切势的端点层与全部固定阶磁极点

Lacia。固定题定实际切线 $X$。使用 06 [剪切势 (1)–(3)][disk]、[平面积分 (1)][shear]、07 [双磁横频 (2)–(3)][line]和 02 [全自旋首项 (1)][uniform]、[调和方向 (1)–(3)][harmonic]及各自候选前提。此处 $q$ 是横频或剪切势的 Laplace 参数，$R$ 不用来计真实长度。只在 $r>0$ 的紧段读统一误差。

## 矩

记 $y<z,\ r=z-y,\ Y=y+rw$，$B_X(r)=-K_X'(r)/2$。$n_X(t)=\int e^{-t m^2}\,d\rho_X(m)$ 为磁质量热读数。定义
$$
 \begin{aligned}
     C_Y(s)&=\mathfrak c_Y\big(\mu_Y(\cos x)J_Y[e^{-s m^2}]\big),
                         &&s>0,\\
     c_j(Y)&=\mathfrak c_Y\big(\mu_Y(\cos x)J_Y[(1+m^2)^{-j}]\big),
                         &&j=1,2,\ldots,\\
     X^{[q]}&=\sigma_{-\log q} X,\qquad
     D_j(r)=(-\partial_{r^2})^j\frac{2B_X(r)}r .
 \end{aligned}
$$
$Y$ 在 $C_Y,c_j$ 的下标中代表一条切线。$\mathfrak c$ 取磁低质量首项，所以 $c_j$ 是 02 [单磁系数 (2)][coeff]、07 [高极点 (1)][record] 在指数 $j$ 时的**位置项**，没有从一中扣掉它。$\Pi_X(q;r,w)$ 取 06 剪切势 (2)。任一固定 $j\ge1$，存在共同 $\gamma>0$，有
$$
 \boxed{\quad
    \int_0^{1/2} w^{j-1}\Pi_X(q;r,w)\,dw
       =\frac{4^j\Gamma(j)}{q^{2j}}\,
                       D_j(r)c_j(X^{[q]})+O_j(q^{-2j-\gamma}) .
       \quad}                                                       \tag{1}
$$
右端点同式。代入 06 平面积分稿得
$$
  \boxed{\quad
         q^2\widehat S_X(q;r)
           =8\left(B_X(r)/r-B_X'(r)\right)c_1(X^{[q]})
                                        +O(q^{-\gamma}) ,
        \quad}                                                      \tag{2}
$$
其中 $S_X(h;r)$ 是在法向距离 $h$ 的面上积分 $T_{xx}-T_{yy}$ 与横轴相隔 $r$ 的两个磁点的三点函数。使用在 $h=0$ 连续的版本。$D_j(r)$ 严格正，归一到 $r=1$ 后有共同正下盖。

## 低质量压缩

令 $u_a=J_X[e^{-a m^2}]$。对于 $0<a\le b$ 和任一实 $q>0$，
$$
 \left|\langle u_b,\mu_X(\cos qx)u_a\rangle-
                    C_{X^{[q]}}(q^2a)n_X(b)\right|
              \le C (a/b)^{\eta/2} n_X(b),                         \tag{3}
$$
$\eta>0$ 为[端点斜率 (3)](slope.md)的一枚余幂。实偶部即可，由横反射正弦项为零。证明与该稿相同，改用与真长度强对易、范数至多一的乘子。具体地，$u_a$ 的余弦热分片在 $\Lambda\le C2^k\sqrt a$，其普通范数至多 $C e^{-c4^k}h_X(1/\sqrt a)$。乘过位置项后同样。每一片首项泛函上盖为相应长度带上 $C/h_X(1/(C2^k\sqrt a))$，故总系数一致有界。首项误差在输出质量 $L$ 带再乘 $C h_X(L)(C2^k L\sqrt a)^\eta$，沿 $L\asymp2^l/\sqrt b$（$l=0$ 含低端）对热波求和即得 (3)。换单位时磁波和首项代表的因子正好相消。由此也有
$$
     c_j(Y)=\frac1{\Gamma(j)}\int_0^\infty
                         s^{j-1}e^{-s} C_Y(s)\,ds .
$$
这是绝对收敛的长度分片积分，故允许交换 $\mathfrak c_Y$ 与积分。

在 06 公式中 $a=w/(4l),\ b=(1-w)/(4l)$。$w\le1/2$ 时 $n_X(b)=n_X(1/(4l))(1+O(w))$，由磁累计幂与热核严格下盖。令 $s=q^2w/(4l)$，则
$$
 \begin{split}
  \int_0^{1/2}w^{j-1}\Pi_X(q;r,w)\,dw
    =4\sqrt\pi\left(\frac4{q^2}\right)^j
     \int_0^\infty l^{j+1/2} e^{-r^2l} n_X(1/(4l))\,dl
         \int_0^\infty s^{j-1} e^{-s}C_{X^{[q]}}(s)\,ds
                                  +O_j(q^{-2j-\gamma}).
 \end{split}
$$
的确 $e^{-(1-w)s}$ 同 $e^{-s}$ 的差由 $C w s e^{-s/2}$ 控制。所有误差多一份 $C[(ls)/q^2]^{\gamma/2}$，或有更高次幂，$0<\gamma\le\min(\eta,1)$。把 $s$ 积分上限 $q^2/(8l)$ 换成无穷，在所加区域也可付这一份。$l,s$ 两个积分各有指数尾，$l\downarrow0$ 时由滑动幂可积。同一计算给左侧以绝对值积分的 $O_j(q^{-2j})$。最后
$$
    4\sqrt\pi\int_0^\infty l^{1/2}e^{-r^2 l}
                                       n_X(1/(4l))\,dl =2B_X(r)/r
$$
来自对[斜率稿中的概率](slope.md)的归一式微分。于是第一积分给 $D_j$。下盖可在 $l\in[1,2]$ 取，(2) 使用 $D_1=B_X/r^3-B_X'/r^2$。

## 不同的剪切表示

06 剪切势稿中无迹应力的两行
$(T,W)=(k^2-m^2,-2km)\Phi_{\rm sh}(k,m)$，静止谱为 $d\rho_2(m)$。令
$$
    Z_k=J_t[m^2/(m^2+k^2)]+J_w[km/(m^2+k^2)] .
$$
采用 07 双磁横频稿中 $\langle\zeta_{y,z}(k),Z_k\rangle$ 的相位（正 $kY$）。则
$$
 \boxed{\begin{split}
  \left\langle\zeta_{y,z}(k),\frac{q^2}{M^2+q^2}Z_k\right\rangle
     ={}& B_X(r)\int_y^z e^{ikY}\,dY\\
       &-\frac{2}{q^2}\big(B_X(r)/r-B_X'(r)\big)c_1(X^{[q]})
                    (e^{iky}+e^{ikz})
                      +O\big((1+|k|)q^{-2-\gamma}\big).
 \end{split}}                                                       \tag{4}
$$
左边先按磁窗读。(4) 的右边给通常代表。精确式亦即 02 [角剖面 (5)](../../20261211-ising-c4-02-entropy/front/flux.md) 第二行乘 $-q^2$，沿用 06 [全频 (4)][shear] 的端点排除。这里说明与当前向量的归一。两行的乘积给 $-m^2\overline{\Phi_{\rm sh}}$，因此由 06 剪切势 (3) 的 Laplace 积分，左边在开线段上读的是
$$
    q^3\int_0^\infty e^{-qt}(F(t,Y)-F(0,Y))\,dt
                   =B_X(r)-\tfrac r2\Pi_X(q;r,w).
$$
这里实位置上的剪切势是实的。线段外为零，因在 $m>0$ 紧段上 $\check T,\check W$ 支在 $[y,z]$，两行公式在外部先给 $\partial_Y\check\Phi_{\rm sh}=0$，再给 $m^2\check\Phi_{\rm sh}=0$。去质量截止可用 06 剪切势 (4)。没有遗漏端点接触项。对固定 $q$，$|k|\ge1$ 时
$$
   \left\|(1+M^2+k^2)^{s/2}
            \frac{q^2}{M^2+q^2} Z_k\right\|\le C_q |k|^{s-1},
                       \qquad 2\beta-1<s<1/2 .
$$
按质量小于或大于 $|k|$ 分段，由剪切累计量至多线性和两行系数直接得到，有限 $k$ 上有共同上盖。由 07 双磁横频 (2)，对有界分离横盒内的磁窗 $\eta$，左边配对的 $k$ 截面是 $\|\eta\|_2$ 上的有界泛函，范数关于 $k$ 平方可积。故在 $Y,y,z$ 上有局部二次密度，不含支在端面的分布。代入 (1)，在两份半段内将相位换到各自端点，以 $j=2$ 的绝对值上盖付误差，得到 (4)。

**限制**　(2) 和 (4) 读到同一个硬尺度系数。尚未得到其符号、极限，或排除所有非固定切线。仅用 (4) 的首项不能分辨线段内段的压力，二阶项也只用 $c_1$。

[disk]: ../../20261211-c4-06-exterior-response/recovery/disk.md
[shear]: ../../20261211-c4-06-exterior-response/recovery/shear.md
[line]: ../../20261211-ising-c4-07-radial-comparison/global/line.md
[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[record]: ../../20261211-ising-c4-07-radial-comparison/pole/record.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[harmonic]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md

# 两个快动量的两种迭代极限

本端 ising-c4-07，Lacia。采用伸缩不变概率、[原子标记 (1)–(5)](mark.md)、[振荡窗 (1)](carrier.md)、[06 调和换轴的能量近似 (1)](../../20261211-c4-06-exterior-response/light/energy.md)和[联合读数 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md)的候选条件。这里不要求同号零点。保留放大后的单点质量，普通范数与加权范数的区别对质量逃逸端尤其重要。

## 读数

沿[多次取样 (4)](../wave/multiple.md#一个共同的正测度)的任一共同子列 $s\to\infty$，记带标记的单次极限为
$$
 \int H\,d\mathfrak b
      =\int\!\!\int H(x,\eta(\{x\}))\,\eta(dx)d\Pi
                                    +\int H(x,0)d(dx) .
$$
这里 $d$ 表多次稿单次余量，$x\in E=\mathbb R^\times$，$z=\eta(\{x\})$ 是第二坐标。$x$ 边际为 $\beta_1=c\,dx/x^4$，$z\,d\mathfrak b$ 的位置边际为 $d_2\,dx/x^6$。前者 $c=3D/4$，后者 $d_2=\theta(\{1\})$ 见[比值稿](slope.md)。$\mathfrak b$ 在 $x\mapsto-x$ 下不变，因固定频率的单次波模平方由横反射与实结构的复合保持，$W$ 不变。

取实 $g\in C_c^\infty(E)$，$p,r>0$，$\epsilon=\pm1$，$W_{\epsilon p,r}=r^2G(e^{i\epsilon p x}g)Z_r$。写
$$
           b_{p,r}=\frac{M}{pr},\qquad
           A_{\epsilon p,r}=\frac{2J}{(\epsilon p+r)^2+M^2}.
$$
记 $\lim_{\rm it}$ 表先令 $p\to+\infty$，再令 $r=s\to\infty$，或先令 $r\to+\infty$，再令 $p=s\to\infty$。则对 $f\in C_b([0,\infty)\times\mathbb R)$，
$$
 \boxed{\quad
    \lim_{\rm it}\langle W_{\epsilon p,r},
                 f(b_{p,r},A_{\epsilon p,r})W_{\epsilon p,r}\rangle
          =\int_{z>0} |g(x)|^2 z\, f(z^{-1/2},x)\,d\mathfrak b(x,z).
       \quad}                                                       \tag{1}
$$
另对 $l\in C([0,\infty])$，含无穷远点，
$$
 \boxed{\quad
   \lim_{\rm it}\frac12\sum_{\epsilon=\pm1}
    \langle W_{\epsilon p,r},(1+b_{p,r}^2)l(b_{p,r})W_{\epsilon p,r}\rangle
        =\int |g(x)|^2(1+z)\,l(z^{-1/2})\,d\mathfrak b(x,z).
       \quad}                                                       \tag{2}
$$
$z=0$ 时 $z^{-1/2}=\infty$，左端按质量型配对。特别地，二次质量矩的逃逸部分在此符号平均下恰由 $\mathfrak b$ 的零标记给出。没有把这种迭代收敛当成频率倍率固定时的极限。

## 先增加调制频率

沿用 $W(\omega,x)=\rho_\omega(\{x\})$，小写 $x$ 是膨胀位置。$r$ 固定时以 $H(x)=g(x)\iota Z_r$ 作[振荡窗 (1)](carrier.md)的输入。它是二次向量，因窗支离零。该稿也可取负频率，证明中将 $e^{ivy}$ 改为 $e^{-ivy}$，$k^2-v^2$ 的误差上盖不变，故角变量仍是 $x$。由
$$
             \frac{p^2+M^2}{(\epsilon p+r)^2+M^2}\to1
$$
对 $M$ 一致，及该稿的普通范数联合极限，可把 $A_{\epsilon p,r}$ 换成 $2J/(p^2+M^2)$。具体先取普通质量和角变量的紧窗，窗外由有界性及极限的紧性支付。质量比为 $r^{-1}\sqrt{1/W-1}$，$W=0$ 的普通范数权消失。于是 (1) 的第一层极限为
$$
      \int |g(x)|^2 z\,f\big(\sqrt{1/z-1/r^2},x\big)
                        \,d\mathfrak b_r(x,z),\qquad
    \mathfrak b_r(dx,dz)=r^2\langle\iota Z_r,
             \mathbf1_{\{X\in dx,\ r^2 W\in dz\}}\iota Z_r\rangle .
$$
该式仅在离零位置紧带上使用。由[标记稿 (1)](mark.md)可令 $r=s\to\infty$，小标记由外面的 $z$ 支付，大标记用高一阶矩，得到 (1)。

对二次质量矩先平均两符号，令 $G_\pm=G(g e^{\pm ipx})$，两份型相加相当于分别对 $g\cos(px),g\sin(px)$ 使用质量双对易式。由 $Z_r$ 的短源调和近似，得
$$
 \frac12\sum_\pm \big(\|M G_\pm Z_r\|^2+r^2\|G_\pm Z_r\|^2\big)
    =\langle Z_r,G(g'^2+p^2g^2)Z_r\rangle
       -\frac12\sum_\pm\|G((g e^{\pm ipx})')Z_r\|^2 .
$$
乘 $r^2/p^2$ 再令 $p\to\infty$，用普通范数极限得 $\int |g|^2(1-z/r^2)d\mathfrak b_r$。第二层极限为 $\int |g|^2d\mathfrak b$。

## 先增加输入调和频率

写 $h_{\epsilon p}(y)=e^{i\epsilon p y}g(y)$，$B_h$ 的号用[标记稿 (4)](mark.md)的约定。先固定 $p$。06 能量近似使
$$
             W_{\epsilon p,r}=-\mathscr R(r)P_r B_{h_{\epsilon p}}+o(1)
$$
在 $D_r$ 图中成立，复测试由两实部相加。换轴与质量对易，反转 $J$。对普通范数应用[振荡窗 (1)](carrier.md)，先取紧窗再去掉。于是第一层极限为
$$
   \langle B_{h_{\epsilon p}},
        W f(p^{-1}\sqrt{1/W-1},-X) B_{h_{\epsilon p}}\rangle.
                                                                    \tag{3}
$$
需加强调制近似如下，
$$
 \left\|W^{1/2}\left(B_{h_{\epsilon p}}+
                p^2g(-X)e^{-i\epsilon p X}\iota Z_{\epsilon p}
                         \right)\right\|=O_g(p^{-1/2}).              \tag{4}
$$
证明按[标记稿 (4)](mark.md#再调制一次)在 $\epsilon p$ 处多展一阶。具体展开 $Z_{\epsilon p+t}$ 到二阶，$|t|\le p/2$ 时普通范数余项 $C |t|^3p^{-5/2}$，由质量有理波第三阶导数给出。乘 $(\epsilon p+t)^2$ 积分付 $O(p^{-1/2})$，其余段在差中使用 $v_{\epsilon p}-v_{\epsilon p+t}$ 的平方根上盖和迅降。各 Taylor 项乘上傅里叶反演后的窗，均限于固定离零位置紧段。$W^{1/2}\mathbf1_{X\in K}\iota$ 的范数作用由 $C_K\Lambda^2$ 支付，因 $W X^2\le\Lambda^2$。故零至二阶导数在此权下分别为 $O(p^{-3/2-j})$，$j=0,1,2$，由长度式参数微分。其中零阶扣去 (4) 的主项后系数只为 $O(p)$，一、二阶系数至多 $O(p^2)$，即得 (4)。

(4) 的主项在 $W^{1/2}$ 权下范数有界，由精确同点极限得出。故 (3) 可换入该主项。结果正是第一种次序的第一层积分，$r$ 换成 $p$，位置换成 $-x$。由标记测度的反射对称性得 (1)。

对于二次质量矩，先以 $\epsilon=\pm1$ 平均，等同于分别对 $g\cos(py),g\sin(py)$ 使用 [06 联合谱 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md)。$M^2/r^2$ 在 $D_r$ 图上的归一化读数是 $1-W$。故第一层极限为
$$
       \frac1{2p^2}\sum_{\epsilon=\pm1}
              \langle B_{h_{\epsilon p}},(1-W)B_{h_{\epsilon p}}\rangle .
$$
带 $W$ 的部分已由 (4) 控制。其余用[标记稿 (5)](mark.md#再调制一次)及负频率的同一近似，第二层极限亦为 $\int |g|^2d\mathfrak b$。

至此 (2) 对 $l=1$ 已由两项总量给出。对支在有限质量比紧段的 $l$ 直接用 (1)，对一般 $l$ 先减去 $l(\infty)$ 再一致逼近即可，因普通范数与质量二次矩均已有有限迭代极限。

# 全一反测可同时通过抛物线标量检验

Lacia，ising-max-06（t183）原生子端，2026-12-12。沿用[正交基模型 (1)–(10)](shift.md)的全部构造，固定 $0<\delta<1/4$。单独固定该稿的参数 $\nu$ 时，$t(1-\|m_*(t+i)\|^2)\to0$，已会被 03 [抛物线 (1)–(4)][parabola] 的实际非固定分支排除。本页用一份直积分消去这个差异。以下为抽象反测，不声称保留质量局域性、真实内网或格点解释。

## 额外满足的结论

取 $\omega=1-\delta$，在 03 记号中 $\omega$ 是该稿的 $\nu$。以 $m_*$ 表新的角乘子。可以保留前稿 (1)、(2)、(7)–(10) 的结论，其中 (9) 的右端取所选参数的平均，且
$$
 \boxed{\begin{aligned}
   D_*(t)&=1-\|m_*(t+i)\|^2
             =\frac{c}{a+\sqrt{a^2+t^2}},\qquad 0<c<2a ,\\
   \lim_{t\to+\infty}t D_*(t)&=c ,\\
   1+\Re F(z)&\ge (\Im F(z))^2/4,\qquad |\Im z|\le1,\\
   F(z)&=(z^2+\omega^2)(1-D_*(z)).
 \end{aligned}}                                                     \tag{1}
$$
这里 $D_*(z)$ 用首行右边全纯延拓，平方根取正实部。因此 03 的正测度表示 (1) 原样成立，零原子权为 $e^{-\pi c/4}$。只指代表该比值的测度在零点的原子，不是说位置有原子。未构造 03 的虚时点波或由内网取得的 $K_*$。

## 参数平均

固定 $\nu$ 的模型中，把 $D$ 改记为 $d=\theta^{-1/4}$，防止与 $D_*$ 混用。由前稿 (3) 得
$$
  1-\|m_{*,\nu}(z+i)\|^2
     =\frac{2(\nu-\sigma)}{z^2+s_\nu}\quad(z\in\mathbb R),
       \qquad s_\nu=\sigma^2+2\nu+1 .
$$
$s_\nu=(2+3\delta/2)\nu+O_\delta(1)$，在充分大处严格递增，可直接对 $\sigma^2=\nu^2[1-(1-\delta/\nu)^{3/2}]$ 微分。取 $\nu\ge\nu_0$，$a=\sqrt{s_{\nu_0}}$，在 $s=s_\nu$ 坐标用下列概率，$c$ 由归一化确定，
$$
        d\pi(\nu)=\frac{c}{2(\nu-\sigma)}\,
                       \frac{\sqrt{s-a^2}}{\pi_{\rm c} s}\,ds,
                       \qquad s\ge a^2 .                           \tag{2}
$$
$\pi_{\rm c}$ 是圆周率。由 $s=a^2+l^2$ 的初等积分，
$$
      \int_{a^2}^\infty
             \frac{\sqrt{s-a^2}}{\pi_{\rm c} s(s+u)}ds
                   =\frac1{a+\sqrt{a^2+u}}\quad(u\ge0).
$$
又 $s/(2(\nu-\sigma))\to 1+3\delta/4$，在 (2) 用 $u=0$ 即得 $c/(2a)\to(1+3\delta/4)^{-1}$ 当 $\nu_0\to\infty$。在这份概率上作 Hilbert 直积分，磁嵌入取共同质量函数，单位磁方向是各份首坐标为一的常截面。长度和位置照原式逐份作用。这给 (1) 首两行。更一般地，带内 $F(z)=(z^2+\omega^2)\langle m_*(\bar z+i),m_*(z+i)\rangle$，由实轴延拓。

## 抛物线不等式

取 $z=t+i$，$\sqrt{a^2+z^2}=u+iv$。则 $uv=t$，$u\ge\sqrt{a^2-1}$，$u^2(1-v^2)=a^2-1+v^2$，$v^2<1$。令
$$
         g=(z^2+\omega^2)D_*(z)
                  =c\left(u+iv-a+\frac{\omega^2}{u+iv+a}\right).
$$
因 $a$ 充分大，$|\Im g|\le c|v|$。并且
$$
 \begin{aligned}
  t v-u+a &=a-\sqrt{(a^2-1+v^2)(1-v^2)}\ge a v^2/2,\\
  \frac{t v+u+a}{(u+a)^2+v^2}&\le
             \frac1{a+\sqrt{a^2-1}}+\frac{v^2}{4a}.
 \end{aligned}
$$
故
$$
 \begin{aligned}
  1+\Re F-(\Im F)^2/4
     &=\omega^2+t\Im g-\Re g-(\Im g)^2/4\\
     &\ge \omega^2\left(1-\frac{c}{a+\sqrt{a^2-1}}\right)
         +c v^2\left(\frac a2-\frac c4-\frac{\omega^2}{4a}\right)>0 .
 \end{aligned}
$$
最后一步只须 $c/(2a)$ 有固定的严格小于一的上界，先定 $\delta$ 再取 $\nu_0$。下边界由共轭。对每个实 $b$，将 $1+\Re F-b\Im F+b^2$ 视为调和函数，两边非负，增长至多二次。加任意小的 $\cosh(\Re z)\cos(\Im z)$ 在有限矩形比较，再去掉它，最后对 $b$ 取下确界即得 (1)。正测度表示只用 03 [正实部与测度][parabola] 的标量计算，$F(i\omega)=0$ 且 $\sqrt{F(t)}=t-c/2+o(1)$ 于 $t\to+\infty$。

## 统一的长度图

还要保证大 $\nu$ 端没有破坏前稿的估计。下文常数允许依赖 $\delta$，对 $\nu\ge\nu_0$ 一致。记 $\|h\|_{e,b}^2=\sum_j d^{2bj}|\langle e_j,h\rangle|^2$，把 $e$ 换为 $f$ 表改基后的同一约定。可用于向量系数。对 $0\le b<1$，
$$
         \|h\|_{f,b}\le C_b\|h\|_{e,b}.
                                                                    \tag{3}
$$
由前稿基公式，$e_k$ 对第 $j$ 行的前段 $k\le j$ 的加权系数至多
$$
 C\left((j+1)^{-1}+\nu^{-1}\right)
                                d^{-(1-b)(j-k)} .
$$
确实 $B_j^2\asymp d^{2j}\min(j+1,\nu)$，$\log d\asymp1/\nu$。第一部分由离散 Hardy 平均上盖，或取 Schur 权 $(j+1)^{-1/2}$，第二部分的卷积核一次和有共同上盖。末格 $k=j+1$ 的有界性直接。

对任意固定 $A\ge0$、$b<1$ 且 $b\ge0$，
$$
       \|m_{*,\nu}(t+iA)\|_{e,b}^2
          =\frac{(\sigma+A)^2+t^2}
                       {(\nu+A)^2+t^2-r^2\nu^2 d^{2b}}
                             \le C_{b,A}.
$$
分母至少是 $c_{b,A}(\nu+t^2)$，因 $r^2 d^{2b}=\theta^{(3-b)/2}$。结合 (3) 和参考长度图 Plancherel，得到前稿 (6) 在大参数端的替代式
$$
  \boxed{\quad
     \sum_j d^{2bj}\|e^{A y}(V_{z,k})_j\|_2^2\le C_{b,A,k,K},
                       \quad 0\le b<1 .
     \quad}                                                         \tag{4}
$$
这比逐格的上盖更便于积分。实正 $z$ 可取 $C_{b,A,k} z^{2\delta-2A}$。于 $1/2<b<1$，(4) 足以统一控制三次尾和前稿 (10) 的全部测度估计，因为 $l^{3+\epsilon}$ 混合后至多 $C e^{(3+\epsilon)y} d^{(1+\epsilon)j}$，取 $0<\epsilon<2b-1$。三次尾极限按任一正概率有界参数段得严格正。短长度正幂也可统一，例如 $\Lambda^{-\delta/2}V_1$ 只用上式 $b=0$、$A=-\delta/2$ 和参考长度的对应图，分母仍有 $\nu+t^2$ 量级。

## 统一的负质量图

固定 $s_0=9\delta/8$，$\delta<s_0<1$。前稿 (7) 用到逆变换，在 $0\le\Im\tau\le s_0$ 写 $\beta=\psi^\sharp(\tau)$，$t=\Re\tau$。现证对每个重数向量 $h$，
$$
    \Big\|\sum_j T_j(\tau)\langle f_j,h\rangle\Big\|
                             \le C\|h\|_{f,2}.                     \tag{5}
$$
先对有限 $f_j$ 和。因 $f_j$ 的 $e$ 支撑止于 $j+1$，$e$ 的第 $n$ 格起算的尾部范数至多 $f$ 的第 $n-1$ 格起算的尾部范数。把 $d^{4j}$ 按正增量求和得 $\|h\|_{e,2}\le d^2\|h\|_{f,2}$。

在该带 $|\beta|d^{-2}<1$，有
$$
 \begin{aligned}
 1-|\beta|^2 d^{-4}
       &\ge c_0 (\nu+t^2)/(\nu^2+t^2),\\
 |1-\psi(\tau)\beta|+|\overline{C(\bar\tau)}|^2
       &\le C_0 (\nu+t^2)/(\nu^2+t^2).
 \end{aligned}                                                      \tag{6}
$$
首式因 $r^2 d^{-4}=\theta^{5/2}$，$(\nu-s_0)^2-\nu^2\theta^{5/2}\sim\delta\nu/4$。次式分别用分子 $\sigma^2+\tau^2$ 和 $|\sigma+i\tau|^2$。质量磁方向逆像在乘 $1/B$ 以前是
$\overline{C(\bar\tau)}\sum_k\beta^k\langle e_k,h\rangle$，
由 Cauchy 及 (6) 至多 $C\|h\|_{e,2}$。乘 $1/B$ 后在 $i\delta$ 附近的小盘内用逐格消去和最大模，外侧一致有界。其余质量方向用
$$
    (1-\beta S^*)^{-1}(S^*-\psi)
           =-\psi+(1-\psi\beta)(1-\beta S^*)^{-1} S^* .
$$
在 $\|\cdot\|_{e,2}$ 中 $S^*$ 的范数至多 $d^{-2}$，由 (6) 得一致上盖。这证明 (5)，并可取有限和极限。

对 $w=(1-A_q)V_{z,k}$，前稿 (5) 给出逐格乘子至多 $C d^{-2j}(1+q^2 e^{2y})$。故 $w,e^{s_0 y}w$ 在 $\|\cdot\|_{f,2}$ 的 $L^2(dy)$ 中至多 $C(1+q^2)$，用 (4) 的 $b=0$ 即可。按 (5) 及前稿 (7) 的移线，$\|M^{-s_0}w\|\le C(1+q^2)$，同样适用于 $\mu(\min(1,x^2))V_z$。这给前稿 (1) 的共同上盖，$s=s_0$，其中 $C$ 可随 $k,K$ 改变。

## 总变差

实参数非负性逐份成立。对复参数，前稿 (8) 需要核对导数比较的常数。设 $a_1=\Re z/2$，$G_z=-H_z'$，$G_z^c=-(H_z^c)'$。由前稿 $H_z$ 的积分式
$$
        |G_z(y)|+|G'_z(y)|\le C_K G_{a_1}(y) .
$$
对 $G_z'$ 多出的 $e^{2y}/l$ 由指数的一半吸收。于是按 $G_{a_1}(y+h)\le e^{2h}G_{a_1}(y)$，
$$
    G_z^c(y)=\frac{\sigma-\delta}{p}G_z(y)
        -\frac{\nu-\sigma}{p}\int_0^\infty e^{-p h}G'_z(y+h)dh
            =O_K(\nu^{-1/2} G_{a_1}(y)).
$$
另一方面前稿下盖给 $G_{a_1}^c\ge c\nu^{-1/2}G_{a_1}$，因为 $\sigma\asymp\sqrt\nu$。故前稿 (8) 的差仍可由一枚正实预解式一致支配，前稿 (2) 的总变差上盖对 $\nu$ 一致。二阶矩极限由单调收敛按 (2) 的参数概率积分前稿 (9)。

## 界限

(1) 要求的是 $m_*$ 只在一条水平线上的范数约束。03 的 [角型递推 (3)][parabola] 及其角算子在此没有实现。这个反测没有触及依据真实质量局域性或多份剖面交换得到的新估计。比较原文为 03 抛物线稿 Git blob `97c6d86fd92b`。前稿 (6) 的大参数替代指本页 (4)，不要求逐格常数在全部 $\nu$ 上按原指数一致。

[parabola]: ../../20261211-ising-c4-03-even-channel/support/parabola.md

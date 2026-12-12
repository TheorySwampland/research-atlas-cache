# 两个不同光面上的共同纵移

ising-max-03，Lacia 的原生子任务。2026-12-12 UTC。数学候选。逐枚实际磁切线，模型、增广网、$D,b,Q,n,V_g$ 和剖面代数输入均见[共同位移](slide.md)。另用 02 [二重对易子 (1)、(3)](../../20261211-ising-c4-02-entropy/metric.md)，`32d4d6a4`，及固定 $b$ 带上的型链式法则，参见 07 [抛物线 (3)](../../20261211-ising-c4-07-radial-comparison/lattice/parabola.md)，`262931ba`，08 [谱截断 (4)](../../20261211-ising-c4-08-even-spectrum/screen/tight.md)，`b5f87a1b`。下文只用二重对易子的上界，允许 $R_g\ne0$。采用各稿候选前提和勘误，不假定尺度律。

## 只需两枚单侧截锥

写 $r=-u$，$s=v$，$j_W(r,s,y)=(-r,-s,y)$。令 $L$ 充分大，$0\le l\le L^{1/16}$，$H\ge L$。取
$$
 \begin{split}
 C_+&=\{l<r<l+H,\quad s>L/8+y^2/[2(H+l-r)]\},\qquad C_-=j_W C_+,\\
 E_+&=\{L<r<H/4,\quad s>L,\quad y^2<Hs/4\},\qquad E_-=j_W E_+ .
 \end{split}
$$
前者在 $u=-l$ 的基面上是剖面 $L/8+y^2/(2H)$ 的楔。这由 [08 剖面几何 (1)](../../20261211-ising-c4-08-even-spectrum/cut.md) 的上确界配方得到。$C_+$ 满足 $r>l$、$s>L/8$、$r\le 9(H/L)s$ 与 $|y|\le4\sqrt{H/L}\,s$。固定 $H$ 时仍允许 $s$ 无上界。

取 $w$ 为单位向量，$J=1+\|\sqrt D w\|<\infty$。记
$$
        \epsilon=\max_\pm
         \|\omega_w-\omega_\Omega\|_{\mathcal M(C_\pm)_*},
       \qquad q=\|\min(2,L^{-1/2}Q)w\| .
$$
则对 $F\in\mathcal M(E_-),B\in\mathcal M(E_+)$ 的任意收缩，
$$
 \boxed{\qquad
  \sup_{|t|\le L/16}
    |\omega_w(\tau_{tn}(FB))-\omega_w(FB)|
                 \le C\big(\sqrt\epsilon+q+J^2 L^{-1/32}\big) .
       \qquad}                                                     \tag{1}
$$
常数不依赖 $l,L,H$。区域代数取内菱形生成。这里 $\epsilon$ 也可换成两份交换子制备误差的平方，即有收缩 $A_\pm\in\mathcal M(C_\pm)'$ 使 $\|A_\pm\Omega-w\|\le\sqrt\epsilon$ 即可。用态距离时由[交换子制备 (6)](../../20261211-ising-kac-fold/modular/rank.md) 取出相应两份 $A_\pm$。若直接有有界制备，算子界为固定的 $K$，只须将常数放宽为依赖 $K$ 的常数。上式不对 $\epsilon,q$ 作速率预设。

## 剖面要先截掉一个谱尾

令 $a$ 为 $u$ 平移动量，$2ab=k^2+M^2$，$D=(a+b)/\sqrt2$。对算子 $Z$ 记 $Z(d)=e^{ida} Z e^{-ida}$，表示将基面移到 $u=d$。取
$$
         \rho=L^{3/4},\qquad
         g(y)=t\,\psi(y/\rho),\qquad
         \chi(y)=\chi_0(y/\rho)^2 .
$$
其中 $0\le\psi,\chi_0\le1$ 光滑，$\psi$ 在 $[-1,1]$ 为零，在 $[-2,2]$ 外为一，$\chi_0$ 支在 $1/2<|y|<3$，在 $1\le|y|\le2$ 为一。令 $C_0=H_\chi$，则 $C_0\ge0$，$(\chi')^2\le C\chi/\rho^2$。取实光滑 $0\le\sigma\le1$，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零，令
$$
       S=\sigma(L C_0),\qquad Z_f=S V_f,
       \qquad f=g\ \text{或}\ f=\lambda\chi,\quad |\lambda|\le L/16 .
$$
共同乘法谱中，$|H_f|+L C_0\le C L\rho^{-2} Q$。令 $P$ 是 $Z_f$ 的实部或虚部，则有型上界
$$
       0\le\Gamma_a(P)=\tfrac12[P,[a,P]]
                              \le C L/\rho^2 .                     \tag{2}
$$
为核对 (2)，固定 $b$ 有界带，在该带 $C_0,H_f$ 均为有界自伴并保持 $\sqrt a$ 型域。由二重对易子 (1)、(3)，
$$
     0\le \Gamma_a(H_k)\le\tfrac12 H_{(k')^2}
$$
对所用实剖面 $k$ 成立。右式系数来自 $a=\mathsf L/(2b)$。混合项极化后与各剖面荷对易。故 $P=P(C_0,H_f)$ 的二重对易子为两个偏导按该矩阵的二次式，按型至多为两倍对角和。这可先对多项式用乘积法则，再对光滑函数用共同谱紧段上的 Fourier 级数。每个指数乘子由二次共轭式在 $\sqrt a$ 图上只有频率一次增长，故可逐项极限。于是
$$
 \Gamma_a(P)
   \le C\mathbf1_{LC_0\le2}
                \big(L^2 H_{(\chi')^2}+ H_{(f')^2}\big)
   \le C\mathbf1_{LC_0\le2}\, L^2 C_0/\rho^2 .
$$
这给 (2)。去掉 $S$ 时一般没有这个小上盖。

写 $N(\xi)=\|(1+a)^{1/2}\xi\|$。由 (2) 及 $e^{-ihP}ae^{ihP}$ 对全部实 $h$ 为非负二次式，
$$
 |\langle\xi,i[a,P]\xi\rangle|\le
             C\sqrt L\rho^{-1}\|\xi\|\|\sqrt a\,\xi\| .
$$
极化、重标两槽并积分，得到
$$
 \begin{split}
 |\langle\eta,(Z_f(d)-Z_f(d'))\xi\rangle|
                  &\le C |d-d'|\sqrt L\rho^{-1}N(\eta)N(\xi),\\
             N(Z_f(d)\xi)&\le C N(\xi).
 \end{split}                                                       \tag{3}
$$
第二行可由 $aP=Pa+[a,P]$ 的型配对直接得到。具体在 $\|\cdot\|_{N}$ 图中，
$N(P\xi)^2$ 为 $\langle P\xi,P(1+a)\xi\rangle$ 加一项对易误差。为避免右端 $P^2\xi$ 的型域上盖循环，亦可直接将恒等函数在 $[-1,1]$ 上光滑延拓为紧支函数，作 Fourier 反演。由 (2)，$N(e^{ihP}\xi)\le N(\xi)+C|h|\sqrt L\rho^{-1}\|\xi\|$，积分即给第二行。所有上界在 $b$ 带上一致，穷尽即得全空间结论。

特别对 $|d|\le l$，
$$
        \|(V_f(d)-1)w\|
                 \le C\big(q+J(l\sqrt L/\rho)^{1/2}\big)=:e_0 .
                                                                    \tag{4}
$$
确实 $1-\sigma(LC_0)\cos H_f\le C\min(2,L^{-1/2}Q)^2$，用到了 $L/\rho^2=L^{-1/2}$ 及 $\sigma$ 在零附近恒一。由 (3) 首行把该式在 $w$ 上的期望搬到 $d$。最后用 $1-\cos x\le2(1-b_0\cos x)$，$0\le b_0\le1$。这里比较的是截后实部，未在 $w$ 或其它能带向量上假设未截的 $Q$ 矩。

## 单侧真空腿

在 (1) 两项中各自磨光 $F,B$，沿物理时间以宽度 $h=L^{1-1/32}/32$ 的光滑紧支概率核作卷积，记所得为 $F_h,B_h$。如[共同位移 (4)](slide.md)，总误差至多 $C(\sqrt\epsilon+h/L)$。这里的几何可逐项核对。以 $B$ 为例，额外时间位移 $|s_0|\le L/16$ 后仍有
$$
    l<r'<H/3,\qquad
     s'>L/2+\frac{y^2}{2(H+l-r')} .
$$
因为 $|r'-r|,|s'-s|\le L/16$，且 $y^2/[2(H+l-r')]\le3s/16$。再沿 $v$ 移动 $|t|\le L/16$ 仍在 $C_+$。这也保证与 $F$ 的相应移动类空。磨光后同样可将 $B_h$ 在 $u=-l$ 的基面上按 $f$ 或 $-f$ 作剖面共轭，结果仍在 $\mathcal M(C_+)$，由剖面代数等式和 $\|f\|_\infty\le L/16$ 即得。$F_h$ 用 $u=l$ 和反射几何，剖面符号相反也允许。

令 $X=B_h,d=-l$ 或 $X=F_h^*,d=l$。记 $t_f=t$ 若 $f=g$，$t_f=0$ 若 $f=\lambda\chi$。则
$$
   \| V_f(d) X w-\tau_{t_f n}(X)w\|
            \le C(\sqrt\epsilon+ e_0 + L^{-1/16})=:e_1 .           \tag{5}
$$
事实上先用 (4) 在最右补上 $V_f(d)^*$，再用该侧的交换子制备，把所得向量改为 $A_\pm V_f(d) X\Omega$。与 $A_\pm e^{it_f b}X\Omega$ 的差只在真空腿计算。$e^{-ida}$ 保持物理能带。在 $D\le d_*=L^{-1+1/16}$，由[共同位移 (3)](slide.md)，$f-t_f$ 支于 $|y|\le3\rho$ 的费用至多 $C(L\rho d_*^2)^{1/2}=CL^{-1/16}$。带外用 $C_m(hd_*)^{-m}$ 及磨光核。换回该侧制备得 (5)。这一步使用 $A_+$ 与 $B_h$ 所在的 $C_+$ 对易，$A_-$ 与另一侧对易，两侧的基面各自匹配。

令 $\xi=X w$。以 $f=\lambda\chi$ 在 $[-L/16,L/16]$ 均匀平均 (5) 的平方，有
$$
                  \|(1-S(d))\xi\|\le C e_1 .                        \tag{6}
$$
因为 $2-2\sin(x/16)/(x/16)$ 在 $|x|\ge1$ 有严格正下盖。再用 $f=g$，(5) 的第一项中 $V_g(d)$ 可换成 $Z_g(d)$，只多付 (6)。$N(\xi)\le C J$，因为磨光算子与 $D$ 的一次交换子为 $O(1/h)$，从 $D$ 图插值到半阶图即可。

## 两份基面合并

取 $\eta=F_h^*w,\ \xi=B_hw$。由 (5)–(6)，共同纵移后的乘积期望为
$$
        \langle Z_g(l)\eta, Z_g(-l)\xi\rangle+O(e_1).
$$
按 (3) 两行，第二槽可从 $-l$ 换到 $l$，费用至多 $C J^2 l\sqrt L/\rho$。在同一张基面 $Z_g(l)^*Z_g(l)=S(l)^2$，按 (6) **只在第一槽**撤去平方，费用 $C e_1$。此后得到 $\langle\eta,\xi\rangle$。由 $l\sqrt L/\rho\le L^{-3/16}$，连同磨光费用即得 (1)。

**边界。** 直接将 $V_g(l)^*V_g(-l)$ 换为单位会漏掉法向代价。这里用局部在剖面过渡位置的 $C_0$ 先在真空腿测，再在真实腿上截断，只要求各自基面的那一侧误差。由 (1) 到全律唯一性还要给出可用的两侧边际和谱尾、处理不同轴及逐积转整体等环节。此处未证明完整 C。

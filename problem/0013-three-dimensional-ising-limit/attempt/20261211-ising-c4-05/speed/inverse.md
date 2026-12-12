# 单一中心化磁窗的逆长度

ising-05 · Lacia。采用 03 [速度 (1)–(2)](../../20261211-ising-c4-03-even-channel/speed.md)、[点源与逆矩 (1)–(5)](../../20261211-ising-c4-03-even-channel/rellich.md)、02 [每条切线的二阶矩 (1)](../../20261211-ising-c4-02-entropy/review/orbit.md)、本端[归一位置强极限 (1)–(2)](../boost/strong.md)及其候选上游。以下固定一枚实际磁切线，统一使用内菱形增广网。对负次幂采用正谱上的通常定义，非零的核分量令相应逆矩为无穷。

## 只取明确的向量

写 $M$ 为内部质量，$G=M^2+q$，$q>0$，$\Lambda$ 是内部位置概率的均方根，$J$ 为单磁嵌入。取 $f(m)=(m^2+q)^{-1}$、$F_j=\int f^j\,d\rho$、$c=F_3/F_2$，
$$
 \begin{gathered}
       w=Jf,\qquad v=J(f^2-cf),\qquad
       h=G^{-1}v=J(f^3-cf^2),\\
       V=\|v\|^2=F_4-F_3^2/F_2>0,\quad
       k=\|\Lambda w\|^2,\quad I=\|\Lambda^{-1}h\|^2\in(0,\infty].
 \end{gathered}
$$
$v\perp w$，而 $h$ 对质量测度的积分为零，即 $\langle J1,h\rangle=0$。若在每条实际切线上 $q=1$ 时均有
$$
                  \boxed{\qquad 8q I\le V,\qquad}                    \tag{1}
$$
则得完整 Comparator C。此处既不用全内部空间的逆平方不等式，也不用假设零长度没有重数。(1) 待证。

的确若 $I<\infty$，$A=\overline{\Lambda G}$ 的伴随是 $G\Lambda$，且 $z=\Lambda^{-1}h$ 满足 $\Lambda z=h\in\operatorname{Dom}G$，故
$$
           v=A^*z,\qquad \mathbf1_{\ker A}v=0,\qquad
           \langle\Lambda w,z\rangle=\langle w,h\rangle=V .
$$
第一行已消去 03 二分的额外点源项。由 Cauchy 不等式，$k I\ge V^2$，所以 (1) 给 $k\ge8qV$，即速度式。更精确地
$$
        \boxed{\quad k-8q V
          =\|\Lambda w-8q\Lambda^{-1}h\|^2+8q(V-8q I).\quad}         \tag{2}
$$
(1) 可能强于速度式。若关心的只是消去额外点源，不需 (1) 中的常数，只要 $I$ 有限。反过来，$v\perp\ker A$ 只给 $v$ 在 $A^*$ 的值域闭包，不能据此取出这样的 $z$。

## 真面操作

用 $b>0$、横位置 $Y$，外测度 $db\,dY/b$。固定 $\alpha$ 光滑紧支于正半轴且 $\int|\alpha|^2db/b=1$。取
$$
       \Psi(b,Y)=\alpha(b)\,\pi^{-1/4}e^{-Y^2/2} h.
$$
这里 $h$ 是同一枚磁波，乘积按外部 Fourier 表示。真面上 $I_0=D A_{\rm phys}^{-1/2}$ 是去常数空间到标记空间的等距梯度，取 $F_L(x,y)=\min(y^2,L)$，$Q_L=I_0^*F_L I_0$，$B_\epsilon$ 为[推进稿](../boost/strong.md)的推进。在普通二次空间中定义
$$
       C(t)=\lim_{L\to\infty}\lim_{\epsilon\downarrow0}
            \langle B_\epsilon^*\Psi,
                       e^{-t Q_L} B_\epsilon^*\Psi\rangle .
$$
有扩展值恒等式
$$
       \boxed{\quad C(t)=(1+t)^{-1/2}\langle h,e^{-t\Lambda^2}h\rangle,
                    \qquad I=\int_0^\infty\sqrt{1+t}\ C(t)\,dt .\quad} \tag{3}
$$
对固定 $L$，归一位置强极限给指数强极限，理由是算子界不超过 $L$，可以多项式逼近。随后在共同谱上由位置概率的质心与二阶矩，$G_{F_L}\uparrow Y^2+\Lambda^2$。指数为有界乘子，送 $L$ 后积分外部 Gaussian 即得第一式。余下对 $t$ 用 Tonelli 即可。无需把未截断 $y^2$ 直接当成真面有界算子，也不对极限之前的时间尾作支配假设。

另有单个正则化参数的公式。令
$$
       I_\eta=\langle h,(\eta+\Lambda^2)^{-1}h\rangle,\qquad \eta>0 .
$$
则
$$
 \boxed{\begin{aligned}
 I_\eta&=\lim_{l\downarrow0}\lim_{L\to\infty}\lim_{\epsilon\downarrow0}
          \langle B_\epsilon^*\Psi_l,
                     (\eta+Q_L)^{-1} B_\epsilon^*\Psi_l\rangle,\\
 \Psi_l(b,Y)&=\alpha(b)\,(\pi l^2)^{-1/4}e^{-Y^2/(2l^2)} h .
 \end{aligned}}                                                     \tag{4}
$$
与 (3) 一样先取前两极限，最后把 $Y=l y$ 代入，以 $\eta^{-1}$ 支配。因 $I_\eta\uparrow I$，(1) 等价于对所有 $\eta>0$ 的 (4) 右侧取同一上盖。真面梯度间保留闭梯度投影，不能将 $Q_L$ 的逆与标记位置函数的逆等同。

## 小长度反测

令 $E_r=\mathbf1_{\Lambda\le r}$，则
$$
     I=2\int_0^\infty r^{-3}\|E_r h\|^2\,dr .
                                                                    \tag{5}
$$
故 03 的磁可见额外点源存在于本 $v$ 时，必有
$\sum_{j\ge0}4^j\|E_{2^{-j}}h\|^2=\infty$。甚至可在普通位置读数上作必要检验。内部位置概率为 $\mu$，取任意固定整数 $n\ge1$ 和 $L>1$，有
$$
   \|E_r h\|^2\le (1-L^{-2})^{-n}
                \langle h,\mu([-Lr,Lr])^n h\rangle .
                                                                    \tag{6}
$$
因在 $\Lambda\le r$ 的共同谱点，区间外的位置概率至多 $L^{-2}$。这一步允许同一条件剖面抽取任意多个位置。单次抽取只能看到边际，即使高阶抽取也不能把右侧无条件认成左侧。

本页的比较在单径向 Bessel 模型取等。[两种反测](jacobi.md)给出有额外径向变量时退化的确切位置。

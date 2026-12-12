# 伸缩不变平均中的磁极点与三个正读数

用[磁坐标 (1)–(3)](charge.md)、02 [单磁输入 (1)][input]与[全尺度系数][pole]、06 [硬动量 (1)–(4)][hard]、07 [共同扇区][sector]和各自候选前提。取实际切线上的**普通伸缩不变概率** $\pi$，不把它与按磁二点换元的概率混用。记 $\overline c_k=\int c_k(X)\,d\pi(X)$，$c_k(X)$ 是 07 的 $a_X(1-z)$ 中 $z^{k-1}$ 项，$k\ge1$。固定阶的归一见 02 稿的高阶接口。

## 磁首项的张量

<!-- dag
id: mirror-magnetic-coefficient
claim: 取普通伸缩不变概率。T(x)X(0) 的第 j 阶单磁导数首项在此平均下有齐次张量分解。每个固定 j 至少为二时，第 j 减一枚等虚度磁极点的平均系数恰为负四倍圆周率乘 (j−1)! 及张量系数 j A_j/3+B_j。由双镜应力方向及严格性，第一枚磁极点平均有统一严格正下界。尚未得到严格小于一的上盖。
use: [mirror-charge-translation, mirror-charge-strict, ../../20261211-ising-c4-02-entropy/front/magnetic.md#约定及结论, ../../20261211-c4-06-exterior-response/jet/hard.md#一枚小环上的双镜, ../../20261211-ising-c4-07-radial-comparison/pole/sector.md#结论]
-->

取 $x\ne0$，$r=|x|$，$u=\xi\cdot x$，$\xi\cdot\xi=0$。由[磁坐标](charge.md#磁坐标的平移)以及 t16w [应力换单位][unit]，
$$
 \begin{aligned}
     F_{j,ab}(x,\xi)
       &:=\int L_j(T_{ab}(x)X(0);\xi)\,d\pi(X)\\
       &=A_j\,r^{-5}x_a x_b u^j
        +B_j\,r^{-3}(x_a\xi_b+x_b\xi_a)u^{j-1}\\
       &\hspace{10mm}+C_j\,r^{-1}\xi_a\xi_b u^{j-2}
                     +D_j\,r^{-3}\delta_{ab}u^j .
 \end{aligned}                                                       \tag{1}
$$
负指数的 $u$ 项略去。确实支撑在 $r$ 单位的两点先用互离小壳，有一致上盖 $C_j r^{j-3}$。$L_j$ 的换单位因子中 $1/g(r)$ 抵掉磁点自己的单位。于是对伸缩不变平均得到这个齐次次数，转动与反射协变给分解，分离点的连续性见磁坐标稿。分离的应力守恒给
$$
 \begin{aligned}
        (j-1)A_j=3(B_j+D_j),\qquad C_j=j(B_j+D_j)
                                                     &&(j\ge2),\\
        A_0=-3D_0,\qquad B_1+D_1=0,\qquad
                     A_1+3 B_1=-3/(4\pi_{\rm c}) .
 \end{aligned}                                                       \tag{2}
$$
这里 $\pi_{\rm c}$ 为圆周率。前两式由对第一下标散度后比较 $x_b r^{-5}u^j$ 与 $\xi_b r^{-3}u^{j-1}$ 得到。$j=1$ 还用 t16w [平移 Ward (5)][ward] 对 $X(0)$ 的通量。以常值速度截到球外，散度积分为 $-\xi_b$，而单位球积分的左侧正为 $\frac{4\pi_{\rm c}}3(A_1+3B_1)\xi_b$。可先对有限外磁窗作该等式，包含点的区域仅用平移，故不需定义一般的重合插入。各磁读数对相距正数的代表相容，送远端并取平均合法。

## 全部固定阶的公式

对每一固定 $j\ge2$，
$$
   \boxed{\qquad
     \overline c_{j-1}
          =-4\pi_{\rm c}(j-1)!
                            \left(\frac{j}{3}A_j+B_j\right).
         \qquad}                                                     \tag{3}
$$
若形式取 $c_0=1$，(2) 给同式的 $j=1$ 情形。这里没有对 $j$ 作极限。

依照 [02 的标量平移接触][input]，取硬空间轴 $e$，零方向 $n$，$p\cdot n=b$，第一动量 $k=\lambda n+q e$。置 $l=j-2$，$q>0$。对 $\mathcal U_{nn}$ 在 $\lambda=0$ 求 $l$ 次导数，由 (1) 的内表示得到
$$
       2(-2)^l l!\, b^j q^{-2l-2}
             \mu(e^{iqx_{\rm int}})
             J[(1+m^2/q^2)^{-l-1}]
$$
加上在固定能带、乘回 $q^{2l+2}$ 后 $O(q^{-1+\delta_+})$ 的误差，$\delta_+=\beta_X-1/2<1/4$。此处 $x_{\rm int}$ 为内部位置，$m$ 为输入磁质量。把 $q^2-M^2-2vq$ 换成 $q^2$ 的证明与[混合迹稿](pole.md#物理槽到内部质量)相同，这里用单磁质量上盖。由[全尺度极点](../../20261211-ising-c4-02-entropy/front/coefficient.md#高阶接口)，内波在同一能带上为 $c_{j-1}(X^{[q]}) X(0)\Omega$ 加统一负幂。$X^{[q]}=X(\cdot/q)/g_X(1/q)$。$b^j X(0)\Omega$ 在某固定普通能带的范数有共同正下界，由[径向磁谱][mass]及 $K_X(1)=1$，可先固定充分大的质量截断，再取 $b$ 的正紧段和有限横动量。

在欧氏侧，令 $\mathfrak n=(-i,1,0)/\sqrt2$，$e$ 为余下一轴，$\xi=\overline{\mathfrak n}$。不含任何场乘子的相对 Fourier 权是 $e^{iq e\cdot x}(i\mathfrak n\cdot x)^l$。沿用 [06 的小环与去磨光证明][hard]，以[绕轴磁秩](spin.md#绕一根轴)代双镜磁秩。半径 $s$ 的测试代表界为 $C_{N,l}s^l g(s)(1+qs)^{-N}$，角频率恰为 $j$，故首项系数至多 $C_{N,l}s^{j+l}(1+qs)^{-N}$，余项多付 $s^\delta$。对所有正半径按二幂求和，固定大端以外的系数之和为任意逆幂，固定小球外的实际振幅同样由 [06][hard] 的去磨光给出。$l\ge1$ 时常数接触由微分消掉，$l=0$ 时由 06 已给。极化首项是 $\partial_{\mathfrak n}^j X$，因为只有这一频率，且 $\mathfrak n\cdot\xi=1$。其物理真空波为 $(i b)^j X(0)\Omega$，相对点的 $l$ 次微分另有 $i^l$。于是两份首项系数相减为统一负幂误差，**可先在每一条切线上消去磁真空波，再平均数值系数**。这一步不取不同波范数的比值平均。

对 (1) 作 $\mathfrak n\mathfrak n$ 收缩并乘 $(\mathfrak n\cdot x)^l$，去掉两份 $i$ 的幂后，平均的 Fourier 积分为
$$
               A_j I_{j,5}+2B_j I_{j-1,3}+C_j I_{j-2,1},\qquad
 I_{h,t}=\int e^{iq e\cdot x}|x|^{-t}
                     (|x_\perp|^2/2)^h\,d^3x ,
$$
其中 $x_\perp$ 是垂直 $e$ 的二维部分。各积分按远端分环理解，或在非零动量读取温和 Fourier 变换。近点局部可积，远环有任意阶 $e$ 导数衰减。平面两坐标分部给
$$
        I_{h,t}=\frac h{t-2}I_{h-1,t-2},\qquad
        I_{l,1}=4\pi_{\rm c}\,2^l(l!)^2 q^{-2l-2}.
$$
首式用 $t=5,3$，分部量为 $x_\perp (|x_\perp|^2/2)^{h-1}|x|^{2-t}$。次式是在 $4\pi_{\rm c}/|k|^2$ 上作用 $(-\Delta_{k_\perp}/2)^l$ 后令 $k_\perp=0$，符号为正。用 (2)，上述平均为
$2(j-1)(jA_j/3+B_j) I_{l,1}$。乘回 $i^{l+j}=(-1)^{j-1}$，与内波一侧比较，乘 $q^{2l+2}$ 后送无穷。由 $\pi$ 的伸缩不变性，得 (3)。

## 第一枚极点的严格正下界

记 $a=-A_0,\ b_*=-B_1,\ c_*=3/(4\pi_{\rm c})$。有
$$
   \boxed{\qquad
        a>0,\quad b_*>0,\quad a+2b_*\le c_*,\qquad
                          \overline c_1>4\pi_{\rm c} b_*>0 .
       \qquad}                                                       \tag{4}
$$
各严格正间距可取切线族统一的正下界。确实取单位向量 $y$，由[平移 (1)](charge.md#磁坐标的平移)，按相应颜色读 $T_{12}(0)X(y)$，三个平均系数分别为
$$
 \begin{aligned}
      -a\,y_1 y_2,\qquad
      y_1 [\, b_*+(c_*-3b_*-a)y_2^2\,],\qquad
      C_2+(B_2-B_1)(y_1^2+y_2^2)
                    +2(A_2-A_1+A_0/2)y_1^2 y_2^2 .
 \end{aligned}
$$
这里按未投影的 $X(y)$ 书写，第一、三式投到 $Z_{11}$ 和取带负号的 $L_{2,12}$ 时分别反号。由[严格性 (2)](charge.md#与交叉应力配对的三个读数)，第一式给 $a>0$；第二式取 $y=e_1$ 得 $b_*>0$，令 $y_2\to1$ 得 $a+2b_*\le c_*$；第三式取 $y=e_1$ 得 $C_2+B_2-B_1<0$。由 (2)–(3)，这正是 (4) 的末式。这里给出的是下界，未将 $c_1=1$ 的情形排除，更没有将各阶首项相等认作已证。

[input]: ../../20261211-ising-c4-02-entropy/front/magnetic.md#约定及结论
[pole]: ../../20261211-ising-c4-02-entropy/front/coefficient.md#高阶接口
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md#结论
[hard]: ../../20261211-c4-06-exterior-response/jet/hard.md
[unit]: ../../20261211-conformal-locality/stress/separated.md#单位换算
[ward]: ../../20261211-conformal-locality/stress/contact.md#归一化改进与分布的符号
[mass]: ../../20261211-conformal-locality/light/scalar.md

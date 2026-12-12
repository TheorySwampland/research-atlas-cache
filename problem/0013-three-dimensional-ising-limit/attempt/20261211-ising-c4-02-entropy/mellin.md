# 一份磁标量截锥投影的对数条件

ising-c4-02，Lacia。本页把 [截锥极限](charge.md) 化为显式单变量估计。$L:L^2(\mathbb R_+,dR)\to\mathcal K$、$\Lambda$ 满足 [磁标量比较 (5)–(6)](scalar.md)。定义

$$
    A=\mathbf1_{[0,1]}(\Lambda)L\mathbf1_{(1,\infty)},\qquad
    D(\xi)=2\left\|A\left[\mathbf1_{R>1}R^{-3/2+i\xi}\right]\right\|^2 .
$$

**结论。** $0\le D\le1$。若 $\operatorname{supp}\mu$ 含有不满足维数 $d$ 伸缩律的切线，则有 $c>0$ 使对一切充分大的 $N$，
$$
                    \boxed{\displaystyle
                    \int_1^N D(\xi)\,d\xi \ \ge c\log N .}           \tag{1}
$$
因此排除该对数下界就能在加权概率支撑上得到逐条尺度律。若 $A$ 为 Hilbert–Schmidt 算子，甚至只要 $A R^{-1}\mathbf1_{R>1}$ 是 Hilbert–Schmidt 算子，就足够。此处 $R^{-1}$ 是在源空间的乘法。未证明实际投影满足这些充分条件。

## 精确的平方差

设 $F\in L^2(dR)$ 且 $RF$ 平方可积。由支撑和等距性，

$$
 \begin{aligned}
 \|RF\|^2-\|\Lambda LF\|^2
  &=2\int_0^\infty l\left\|\mathbf1_{[0,l]}(\Lambda)
                      L\mathbf1_{(l,\infty)} F\right\|^2\,dl\\
  &=2\int_0^\infty l\left\|A[\sqrt l\, F(l\,\cdot)]\right\|^2dl\\
  &=\int_{\mathbb R}D(\xi)
     \left|\int_0^\infty R^{1/2-i\xi}F(R)\,dR\right|^2
                         \frac{d\xi}{2\pi}.                          \tag{2}
 \end{aligned}
$$

第一式把两份二次矩写成尾积分。$\mathbf1_{[0,l]}(\Lambda)LF$ 的两个源段正交，因为小段输出已经落在该谱区间。第二式用 (6)。末式把 $l=e^x$，在 $x$ 上对 $A[l^{3/2}F(lR)]$ 用 Hilbert 空间值 Fourier 等距。对紧支、离零的光滑源，取 Fourier 变换后正好分出 $R^{-3/2+i\xi}$，一般情形用二次范数逼近。由 $\|A\|\le1$ 和 $\int_1^\infty R^{-3}dR=1/2$ 得所述范围。加权 Hilbert–Schmidt 条件使 $D$ 在全轴可积，因为 $R^{-1/2+i\xi}$ 在 $R>1$ 上给出对数坐标的 Fourier 分解。

## 截锥读数

取 [磁标量点波 (2)](scalar.md)，$\delta=d-1/2>0$。测 $q(s)$ 时先对点波作 $U_u(-s)$，在质量变量上是 $M^{d-1}e^{-zM^2}$，
$z=(1+is)/(4b)$，另有共同因子 $c_d e^{-b-zk^2}$。参考 $Q_0$ 的期望是 $p(1+s^2)$，直接在该稿 (4) 取 $(z_u,z_v,z_y)=(i-s,i,0)$。横向部分在两边相同，差只在内部 $h$ 项。令
$$
    F_z(R)=(2z)^{-\delta} R^{d-1} e^{-R^2/(4z)}.
$$
则
$$
 \left|\int_0^\infty R^{1/2-i\xi}F_z(R)\,dR\right|^2
  =|z|^{1-\delta}e^{\xi\arg z}
      \left|\Gamma\left(\frac{1+\delta-i\xi}{2}\right)\right|^2 .
$$
这里 Mellin 积分本身为
$\tfrac12(2z)^{-\delta}(4z)^{(1+\delta-i\xi)/2}
  \Gamma((1+\delta-i\xi)/2)$。
由 (2) 及 $Q=b(Y^2+h)$，精确得到

$$
\begin{aligned}
 p(1+s^2)-q(s)
    &= C_d(1+s^2)^{(1-\delta)/2}
       \int_{\mathbb R}D(\xi)e^{\xi\arctan s}
         \left|\Gamma\left(\frac{1+\delta-i\xi}{2}\right)\right|^2
                                  \frac{d\xi}{2\pi},\\
 C_d &= c_d^2\int_0^\infty\int_{\mathbb R}
           (4b)^{\delta-1} e^{-2b-k^2/(2b)}\,dk\,db\in(0,\infty).
\end{aligned}                                                        \tag{3}
$$

即使不用后面的论证，(3) 也给出 $k(s)\ge-p/s$，与 [全锥比较 (2)](charge.md) 相容。

## 从正极限到对数

若支撑中有不服从维数 $d$ 伸缩的切线，由 [全锥判据](charge.md) 得 $k(s)\ge c_0>0$ 于充分大 $s$。由 (3) 左端为 $p+s k(s)$、Stirling 界及 $\pi/2-\arctan s\asymp1/s$，有
$$
        c_1\le s^{-\delta}
                \int_1^\infty \xi^\delta e^{-c_2\xi/s}D(\xi)\,d\xi
                                                   \quad(s\ge s_0).
$$
负频和 $[0,1]$ 的贡献至多 $C s^{-\delta}$，可吸收。对 $ds/s$ 从 $s_0$ 积到 $\sqrt N$。固定 $\xi$ 的权重积分至多
$\int_0^\infty v^{\delta-1}e^{-c_2v}\,dv<\infty$。
$\xi>N$ 的合计由 $D\le1$ 得到 $O(\sqrt N e^{-c_3\sqrt N})$。这证明 (1)。

## 与应力条件的区别

ising-c4-08 的 [应力尾项](../20261211-ising-c4-08-even-spectrum/tail.md) 是给定有界长度源投到大输出半径的泄漏。本页源为磁场，所有有界长度源本就不能超出原半径。本页 (1) 测的是**大长度源投向小输出**，且概率采用 [磁权](weight.md)。不能把两个对数直接相消。

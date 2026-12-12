# 标记跳率的型上盖与椭圆法向速度的共同算子域

用[联合闭型入域](domain.md)、[转动投影 (1)–(3)](projection.md)及所列 c4-07 和 c4-05 候选输入。$A$ 为真实正时间非负生成元，$D$ 为单梯度，$\mu=\pi(d\xi)M_\xi(dy)$。$K$ 为 c4-07 带势标记生成元，$\mathfrak h(v)=\|\sqrt K v\|^2$，$\mathscr V=\operatorname{Dom}\sqrt K$。写 $M_y=M(dy)$、$M_z=M(dz)$，下文双积分总用同一张面。取严格自由壁幂 $1<p<3/2$。

## 结论

对全部 $v\in\mathscr V$ 和 $r>0$，
$$
  \boxed{\qquad
    E\iint_{|y-z|>r} k(y,z)|v(y)|^2 M_y M_z
             \le C\left[\mathfrak h(v)+(1+r^{-1})\|v\|^2\right].
           \qquad}                                                     \tag{1}
$$
这里常数可依赖固定正参考窗 $H$。更重要的是，对任意 $0<\eta<2(p-1)$，
$$
  \boxed{\qquad
    E\iint |f(y)-f(z)|^2 k(y,z)|v(y)v(z)| M_y M_z
             \le C_\eta\left[B^{2-\eta}l^\eta\mathfrak h(v)^{1-\eta}\|v\|^{2\eta} + B l\|v\|^2\right].
           \qquad}                                                     \tag{2}
$$
其中 $f$ 是任意有界实 Lipschitz 位置权，$B=\|f\|_\infty$、$l=\operatorname{Lip}(f)$。这是两端各一份输入的估计，两项均随斜率趋零而消失。证明在一整排正磁窗上使用**凹**的一次齐次函数。$p>1$ 使其在面内二维求和后仍能辨认位置。

在正高度预测上记 $L_f=-\mathcal R_3(f)=D^* f D$。对全部 $u\in\operatorname{Dom}A$ 有 $f D u\in\operatorname{Dom}D^*$ 且
$$
 \boxed{\quad
     \|L_f u\|_2\le B\|Au\|_2
              + C_\eta\sum_{\rho\in\{\eta,1/2\}} B^{1-\rho} l^\rho
                        \|Au\|_2^{1-\rho}\|u-Eu\|_2^\rho .
       \quad}                                                          \tag{3}
$$
特别对 $0<c\le f\le C$，$L_f$ 在 $\operatorname{Dom}A$ 上非负自伴，且与由型 $\int f |D u|^2d\mu$ 给出的算子相同。$A$ 的任意算子核也是 $L_f$ 的算子核。此处正下界和上界都要保留，未由此断言 $f=\operatorname{dist}(\cdot,\ell)$ 时的算子核。

## 正磁窗的覆盖

取一枚固定非负非零光滑磁平均，中心高度二，半宽十分之一。平移至水平位置 $r i$、按尺度 $r$ 改变大小和高度、按该尺度磁单位归一，记所得读数为 $J_i$，$i\in\mathbb Z^2$。写 $b_i=D u_{J_i}$，采用同一参考 $H$。每个固定 $r,i$ 的 $b_i$ 在整个平面上有确定正上下界，见[全局比较](../../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)。有不依赖 $i,r$ 的
$$
             |K b_i|\le C r^{-1} b_i.                                 \tag{4}
$$
确实 $K b_i=b_{A J_i}$，而 $A u_{J_i}$ 由磁窗沿高度平移的负导数预测给出。窗函数微分带一个 $r^{-1}$。在给定任意完整底面后，与一枚更低正小窗的协方差对 $J_i$ 窗内各点一致可比，用[清洁中转 (2)](../../../20261211-ising-c4-05/relay.md)的固定步数 Harnack 即可。因此对导数窗取绝对值至多多付 $C/r$。按整面传递及梯度比极限得到 (4)。

设 $i$ 是距 $y/r$ 最近的格点之一，则
$$
          b_j(y)\le C(1+|j-i|)^{-2p} b_i(y).                           \tag{5}
$$
对于邻近的固定倍用清洁 Harnack。远处令 $s=r|j-i|$。把一枚靠近 $y$ 的低磁窗和 $J_j$ 分别投到两枚互隔的半宽 $c s$ 半盒侧顶面上。给定真面和两壁后独立。第一端振幅至多与 $J_i$ 的条件协方差乘 $C(r/s)^p$，按[逐面分段 (5)–(6)](../../../20261211-ising-c4-03-even-channel/mark.md)及贴壁估计。第二端振幅至多 $C(r/s)^p$，用严格壁臂。证明顺序同[单磁稿 (7) 中的两端比较](magnetic.md)，先在原格上计算再传到切线。相除给 (5)，没有给 $b_i$ 使用与 $r,i$ 无关的绝对下界。

## 凹齐次函数

取 $1/p<\alpha<1$。先将 $i$ 限在任一有限格框 $I$，令
$$
  W=\left(\sum_{i\in I} b_i^\alpha\right)^{1/\alpha},
       \qquad s_i(y)=(b_i(y)/W(y))^\alpha,\qquad
  R(y,z)=\sum_{i\in I}s_i(y)^{1-1/\alpha}s_i(z)^{1/\alpha}.
$$
$W$ 在正正交象限是凹的一次齐次函数。直接求 Hessian，非正性是以 $s_i$ 为概率的加权方差。$\sum_i s_i=1$，由 Jensen，$R(y,z)\ge1$。若 $y,z$ 各自的最近格点都在 $I$，则由 (5) 和 $2p\alpha>2$，最近格点的 $s_i$ 有统一正下界。取距 $z/r$ 最近的指标单独读出，得
$$
           R(y,z)\ge c_\alpha(1+|y-z|/r)^{2p(1-\alpha)}.              \tag{6}
$$
这一步在每份底面记录下成立，常数独立于有限格框。

先取有界实联合型域元素 $v$。记 $W_i'$ 为关于向量中第 $i$ 个坐标的偏导。因每个固定有限格框的 $b_i$ 及倒数有界，可在其共同值域外作平滑断延。下式只用联合型的乘积和一阶链式法则，故 $v^2/W$ 和 $v^2 W_i'/W$ 均为合法测试。由 $\mathfrak h$ 的两部分及势项，
$$
 \begin{split}
  \mathfrak h(v)&\ge \mathfrak h(W,v^2/W),\\
  \mathfrak h(W,v^2/W)-\sum_i\mathfrak h(b_i,v^2 W_i'/W)
    &\ge 2 E\iint k(y,z)v(y)^2\frac{W(z)}{W(y)}
                                  [R(y,z)-1] M_y M_z .
 \end{split}                                                            \tag{7}
$$
首行之差的记录部分是 $\iint W(y)^2|D_z(v/W)(y)|^2 M_y M_z$ 的期望，跳部分是 $\iint k W(y) W(z)|\Delta(v/W)|^2 M_y M_z$ 的期望。第二行的记录部分正好为 $-\iint(v(y)^2/W(y))\operatorname{Hess} W(D_z b(y),D_z b(y)) M_y M_z$ 的期望，非负。这里 $b(y)$ 指整组 $b_i(y)$。势项由齐次性抵消。跳部分利用
$$
              \sum_i W_i'(y)b_i(z)=W(z)R(y,z)
$$
后恰给右端。可在离对角紧片展开，再令截断单调穷尽，因为合并后被积式非负。这同时说明采用凸的欧氏范数替代 $W$ 会得到反向符号。

由 (4)、齐次性及 $W_i'>0$，(7) 中的和下盖于 $-C r^{-1}\|v\|^2$。写 $\eta=2p(1-\alpha)$，选 $K_0$ 充分大。由 (6)–(7)，
$$
  E\iint_{\substack{|y-z|>K_0r\\
              y,z\,\text{最近中心均在 }I}}
      k(y,z)(|y-z|/r)^\eta v(y)^2\frac{W(z)}{W(y)}M_y M_z
           \le C_\eta\big(\mathfrak h(v)+r^{-1}\|v\|^2\big).           \tag{8}
$$
其余位置不亏负项。将两端交换后用 Cauchy，即得去比值并将 $v(y)^2$ 换成 $|v(y)v(z)|$ 的同一上盖。此时可任意扩大 $I$ 至全平面，不需要无穷和 $W$ 本身入域。

## 全部距离

在 $|y-z|>K_0r$ 上去掉正幂，用 $v(y)^2+v(z)^2=(v(y)-v(z))^2+2v(y)v(z)$，并用 $\mathcal J(v)\le\mathfrak h(v)+\|V\|_\infty\|v\|^2$，$V=b_{AH}$。即得 (1)，$K_0$ 吸入常数。仍保留两端不同位置的乘积时，(8) 在半径 $r/K_0$ 后给
$$
       E\iint_{|y-z|>r}|y-z|^\eta k(y,z)|v(y)v(z)| M_y M_z
        \le C_\eta r^\eta
                          \left(\mathfrak h(v)+r^{-1}\|v\|^2\right).
$$
这里不能将正幂 $\eta<1$ 直接用于零距端。在 $|y-z|\le r$ 处改用二次差上盖。用 (8) 去比值后的估计，在下半径 $s$ 的小环带去掉正幂，只付 $C(\mathfrak h(v)+s^{-1}\|v\|^2)$，因而
$$
    E\iint_{|y-z|\le r}|y-z|^2 k(y,z)|v(y)v(z)| M_y M_z
           \le C r^2\left(\mathfrak h(v)+r^{-1}\|v\|^2\right).
$$
在远端用 $|f(y)-f(z)|^2\le (2B)^{2-\eta}(l|y-z|)^\eta$，近端用 $l^2|y-z|^2$。若 $B,l,\|v\|$ 皆非零，取
$$
            r=\frac{\|v\|^2}{\mathfrak h(v)+(l/B)\|v\|^2}.
$$
合并两端得 (2)。一般实 $v$ 由型域中有界测试逼近并用 Fatou，跳核在分离紧片上的两边际对 $\mu$ 绝对连续，故可取共同逐点子列。复 $v$ 对 (1) 直接分实虚部，对 (2) 用模函数及 $\mathfrak h(|v|)\le\mathfrak h(v)$。

## 尖锐的主项常数

先取 $u=u_F$ 为有界正高度紧支读数的实预测，$v=D u$。由交织，
$$
             \mathfrak h(v)=\|Au\|_2^2,\qquad
             \|v\|^2=\|\sqrt A u\|_2^2 .
$$
[转动投影 (1)、(3)](projection.md) 给
$$
     \|L_f u\|_2^2\le\langle L_{f^2} u,A u\rangle
                +E\iint |f(y)-f(z)|^2 k(y,z)|v(y)v(z)|M_y M_z.      \tag{9}
$$
按齐次性，先取 $B=1$。$l=0$ 或 $Au=0$ 时直接成立，以下略去。令
$$
             s=l\|v\|^2/\mathfrak h(v),\qquad
             X_n=\|L_{f^{2^n}}u\|_2/\|Au\|_2 .
$$
将 (2) 用在 $f^{2^n}$，其 Lipschitz 常数至多 $2^n l$。所以
$$
                X_n^2\le X_{n+1}+C_\eta\big((2^n s)^\eta+2^n s\big).             \tag{10}
$$
另有粗上盖 $X_n\le C_{f,u}2^n$，由投影稿 (3)、$b_F,b_{AF}$ 有界及 $|y-z|^2 k$ 的可积性即可。置 $Y_n=X_n/\sqrt{1+2^n s}$。由 (10)，$Y_n^2\le\sqrt2 Y_{n+1}+C'_\eta$。若某一 $Y_n$ 大于充分大的固定常数，则其后逐步满足 $Y_{n+1}\ge Y_n^2/3$，与粗上盖矛盾。故
$$
                            X_n\le C_\eta\sqrt{1+2^n s}.
$$
$s\ge1$ 时已有 $X_0\le C_\eta\sqrt s$。若 $s<1$，取首个 $m$ 使 $2^m s\ge1$。对 $n<m$ 用 $2X_n\le1+X_n^2$ 及 (10)，得
$$
       X_0-1\le 2^{-m}(X_m-1)+C_\eta\sum_{n<m}2^{-n}(2^ns)^\eta
                    \le C_\eta' s^\eta .
$$
恢复 $B$，以 $\|v\|^2\le\|u-Eu\|_2\|Au\|_2$ 即得 (3)。对复测试可在 (9) 用实部，或对两实分量同时作 Hilbert 直和，(2) 右端用 Hölder 合并，主项仍是 $B$。

## 算子域

上述预测是 $A$ 的算子核。[投影稿 (1)](projection.md)在该核上给 $\delta(f D u)=L_f u$。以 (3) 对差逼近，$\delta$ 的闭性给全部 $u\in\operatorname{Dom}A$ 上的等式和上盖。由 Young 不等式，$L_f$ 的相对 $A$ 界至多 $B$，即对每个 $\epsilon>0$ 有
$$
          \|L_f u\|_2\le (B+\epsilon)\|A u\|_2
                                       +C_{f,\epsilon}\|u-E u\|_2 .
$$
这一步没有取相对界严格小于 $B$。

若 $0<c\le f\le C$，置 $d=(C+c)/2$。则 $L_f=d A+L_{f-d}$，后者的相对 $dA$ 界至多 $(C-c)/(C+c)<1$。两者在 $\operatorname{Dom}A$ 对称。为直接核对自伴性，对充分大的 $\lambda$，
$$
       \|L_{f-d}(d A+\lambda)^{-1}\|<1
$$
由上式和正谱演算。于是 $L_f+\lambda$ 在该域上双射且逆有界。其逆对称而处处定义，遂有自伴性。$L_f$ 与 $A$ 的图范数等价，由相对界及三角不等式。权型与 $A$ 的型范数等价且已在 $\operatorname{Dom}A$ 上有该算子表示，故其自伴生成元就是 $L_f$。证毕。

# 共同光荷谱带对普通角和静止角的约束

Lacia，`ising-02`。模型为三维最近邻单位耦合、精确临界、零场、无限体积自由态，取其任意实际磁切线上的增广网。采用 t16y [共同谱带 (1)–(5)](../../20261211-scale-rigidity/traceprobe/band.md)（`db4cb090`）、[单磁径向支撑 (3)](../../20261211-scale-rigidity/traceprobe/radon.md)（`d37e1ff8`）的候选物理前提与 07 [正质量诱导表示](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)。本页只用后一稿的静止轴，质量积分保留实际测度、任意重数，不用 Lebesgue 密度。由共同谱带的定义得出下列必要条件。没有对每个荷先后作锐截断。

## 全角的结论

$Q_n$ 为以原点为顶的各方向二次光荷，取 t16y 稿的两套方向及符号。写
$$
      \mathcal B_\lambda=\bigcap_n \mathbf1_{[0,\lambda]}(Q_n)\mathcal H,
           \qquad \mathbf1_{[0,\lambda]}(P)=P_\lambda
                           =\operatorname{Proj}_{\mathcal B_\lambda}.
$$
$P$ 的存在采用该稿的稠密性和右连续性。$E$ 是物理时间能量，$M>0$ 是内部质量，$S$ 为静止自旋，$J$ 为绕原点的空间转动生成元。以下在正质量部分对 $E,J,S$ 联合取谱，$\Pi_{m,j}$ 取 $J=m,S=j$，$m,j\in\mathbb Z$，不要求 $S$ 与 $P$ 对易。令
$$
      l=|m-j|,\qquad n=|m+j|,\qquad q=l+n=2\max(|m|,|j|).
$$
对每个 $v\in\mathcal B_\lambda,\ \lambda,L>0$，
$$
 \boxed{\quad
    \|\mathbf1_{E\le L}\Pi_{m,j}v\|
       \le \min\left(1,\sqrt{\lambda L}\,
                       \frac{(2\lambda L)^{q/2}}{q!}\right)
                                         \|\Pi_{m,j}v\| .
       \quad}                                                        \tag{1}
$$
同物理空间整体实转动约定时 $l$ 为轨道角绝对值。若只反转其中一个角的记号，交换 $l,n$，(1) 不变。上盖是对联合投影后的**自身**范数，求和不付重数。另有正型下盖
$$
   \boxed{\qquad
     \langle v,Pv\rangle\ \ge\
          c_0\left\langle v,\frac{J^2+S^2}{E}v\right\rangle .
         \qquad}                                                    \tag{2}
$$
其中 $c_0>0$ 为绝对常数。右端在非正质量处取零，均按扩展二次型。下文还给出比 (2) 多保留径向导数的等距压缩。对真空没有限制。

## 适配标架中的四个复点

$P_\lambda$ 与绕原点的普通空间转动对易，先取 $J=m$。在每条质量壳以无旋转推进从静止点选标架，外测度为 $d^2\boldsymbol p/E=dE\,d\phi$，$\phi$ 是空间动量方向。在 $S=j$ 的静止重数方向，普通角频率 $m$ 的振幅取为
$$
                    e^{i(j-m)\phi} f(E) .
$$
这里让静止转动在向量上为 $e^{ij\theta}$，轨道作用将 $\phi$ 换成 $\phi-\theta$。质量和重数暂省略，角测度可统一归一。

用光坐标 $t-x,t+x$，$b=(E-p_x)/2,\ k=p_y$，则
$$
                 E=b+\frac{M^2+k^2}{4b},\qquad
                 Q_+=b(Y^2+\Lambda^2),\qquad Y=i\partial_k
$$
于相应光轴适配标架。$Y$ 和 $\Lambda$ 强对易。由 $v\in\mathcal B_\lambda$，在每个固定的 $b$ 纤维先只留 $|Y|\le\sqrt{\lambda/b}$。此后可以投到 $M,j$ 的重数坐标，因为适配标架中它们与 $Y$ 对易。即使投后不在 $\mathcal B_\lambda$，一维 Fourier 支撑仍在。可先作可数谱片再用 Fubini，得到对几乎每个 $M$、几乎每个 $b$ 的结论。

将光轴 $(1,1,0)$ 无旋转地拉回静止点，其归一化空间方向为
$$
    e^{i\vartheta}=
     \frac{M(E+M)-(p_x+ik)(M+2b)}{2b(E+M)}
        =\frac{2b+M-ik}{2b+M+ik}.
$$
第一式来自逆推进，第二式代入 $p_x=E-2b$。所以在适配标架内，波为
$$
     e^{-ij\vartheta} e^{i(j-m)\phi}f(E),\qquad
       e^{i\phi}=\frac{(k+i(2b-M))(k+i(2b+M))}
                              {4b\sqrt{E^2-M^2}} .
$$
乘相位和标架变换不用对 $f$ 作任何质量导数。写
$$
     F(E)=\frac{f(E)}{(E-M)^{l/2}(E+M)^{n/2}},\qquad E>M .
$$
对实 $k$，上式整个振幅成为一份多项式 $D_b(k)$ 乘 $F(E)$。具体 $D_b$ 除常数外由下表给出。

| 根 | 指数 |
| --- | --- |
| $-i(2b-M)$ | $(l+j-m)/2$ |
| $i(2b-M)$ | $(l-j+m)/2$ |
| $-i(2b+M)$ | $(n-j-m)/2$ |
| $i(2b+M)$ | $(n+j+m)/2$ |

的确 $E\mp M=(k^2+(2b\mp M)^2)/(4b)$，另有 $e^{-i\vartheta}=-(k-i(2b+M))/(k+i(2b+M))$。保留此处正负号即得表中四项，指数全为非负整数。每对相反的根至多取一枚，这一点决定了后面的整性。

取良好 $b\ne M/2$，一维 Fourier 有限带给 $D_b(k)F(E)$ 一份整延拓，模至多 $C_{b,M}e^{\sqrt{\lambda/b}|\Im k|}$。除以 $D_b(k)$ 后为偶亚纯函数，因为在实轴几乎处处是 $k^2$ 的函数。它没有极点，因非零极点必须成相反对，上表不允许。于是下降为 $E$ 的整函数。各个良好 $b$ 得到的延拓在重叠实半轴相同，故相同于整平面。由取 $b$ 使 $b+M^2/(4b)\downarrow M$，所得整函数恢复原 $F$ 几乎处处于 $E>M$。

## 一份等距变换

对 $a=0,\ldots,n$，令
$$
        U_a(r)=\binom na^{1/2}(2M)^{(n-a)/2}
                       r^{(l+a)/2}F(M+r),\qquad r\ge0 .
$$
有 $\sum_a |U_a(r)|^2=|f(M+r)|^2$。在 $z\in\mathbb C^2$ 取
$$
       (z_1+i z_2)^{l+a}F(M+z_1^2+z_2^2)
$$
乘相应常数。它在实平面二次可积，且整函数的指数型至多为 $2\sqrt\lambda$。确实取任一上述良好 $b$，在 $E=M+z_1^2+z_2^2$ 处可选
$$
       k=2\sqrt b\,\sqrt{z_1^2+z_2^2-(b+M^2/(4b)-M)} .
$$
用 t16y 径向支撑稿的虚部上盖，即 $|\Im k|\le2\sqrt b\sqrt{|\Im z|^2+b+M^2/(4b)-M}$。在 $|k|$ 大处多项式分母无害，其余在紧集用整性。故只余固定多项式乘 $e^{2\sqrt\lambda|\Im z|}$，由平面 Fourier 移线得半径 $2\sqrt\lambda$ 的谱支撑。对 Hilbert 重数可逐分量作。

按阶数 $u$ 用 Hankel 变换
$$
         \mathcal A_u g(h)=\int_0^\infty J_u(2\sqrt{hr})g(r)\,dr
$$
的二次极限。由平面上角频 $u$ 的 Fourier 等距，半径取 $\sqrt r$ 和 $2\sqrt h$，这是从 $dr$ 到 $dh$ 的酉，且逆核相同。令 $\mathcal I$ 为上述 $f\mapsto(\mathcal A_{l+a}U_a)_{a=0}^n$ 对全质量、角及重数的直和。对一般 $f$ 也用同一实轴权比值定义 $U_a$，故 $\mathcal I$ 是等距。正质量投影记为 $\Pi$。刚证的是
$$
   \boxed{\qquad
       \mathbf1_{h>\lambda}\mathcal I\Pi P_\lambda=0,\qquad
       \|(1-P_\lambda)v\|^2\ge
                   \|\mathbf1_{h>\lambda}\mathcal I\Pi v\|^2 .
          \qquad}                                                   \tag{3}
$$
方向是上限带的必要条件，未断言其充分。

## 角尾和积分

取 $a=n$，此时 $U_n(r)=r^{q/2}F(M+r)$。由实轴 Bessel 积分表示
$|J_q(2\sqrt{hr})|\le (hr)^{q/2}/q!$。例如用 $(1-t^2)^{q-1/2}$ 在 $[-1,1]$ 的概率平均乘整函数 $e^{2it\sqrt{hr}}$ 即得。由支撑 (3) 的逆变换及 Cauchy，
$$
  |f(M+r)|\le
     \frac{\lambda^{(q+1)/2}}{\sqrt{q+1}\,q!}
         r^{l/2}(r+2M)^{n/2}\,\|f\|_{L^2(dE)} .
$$
在 $M+r\le L$ 用 $r+2M\le2L$，对 $r$ 再积长至多 $L$ 的区间，证 (1)。

对 (3) 以 $d\lambda$ 积分。平面 Fourier 的梯度等式给逐个质量和角扇区的下盖为
$$
    \sum_{a=0}^n\int_0^\infty
            \left(r\, |U_a'(r)|^2+\frac{(l+a)^2}{4r}|U_a(r)|^2\right)dr .
                                                                    \tag{4}
$$
它来自 $-\Delta_{\mathbb R^2}/4$，有限时按弱梯度读，允许正无穷。给定 $r$，$a$ 的权为参数 $n,r/(r+2M)$ 的二项律。只留角项并用 Jensen，得系数至少
$$
          \frac{(l+n r/(r+2M))^2}{4r}.
$$
对 $E=M+r$，$1/r\ge1/E$，但 $r/(r+2M)^2$ 在 $r\downarrow0$ 可能小。下一段用 (1) 的全部阶数另给统一的二次下盖。

## 联合谱权的提升

置 $D=(J^2+S^2)/E$，非正质量取零。$D>T$ 时 $q\ge2$ 且 $E<q^2/(2T)$。故
$$
       \|\mathbf1_{D>T}P_\lambda\|\le
                       C\min(1,(\lambda/T)^{3/2}).                 \tag{5}
$$
确实在每一角带代入 (1) 及 $q!\ge(q/e)^q$，得到上盖 $q\sqrt{\lambda/(2T)}(e^2\lambda/T)^{q/2}$，在 $\lambda/T\le1/(4e^2)$ 上可对 $q\ge2$ 取所需共同上盖。对各个输出角带求平方和时，右侧用同一份输入经 $\Pi_{m,j}$ 的平方和。

任取 $0<\alpha<3$。以 $2^i<D\le 2^{i+1}$ 和 $2^k<P\le2^{k+1}$ 取输出和输入，所得块的算子范数乘 $2^{(i-k)\alpha/2}$ 后受
$$
                 C 2^{(i-k)\alpha/2}\min(1,2^{-3(i-k)/2})
$$
控制。此序列对 $i-k$ 绝对可和，故由二次序列卷积有
$$
     \boxed{\quad
            \|D^{\alpha/2}v\|\le C_\alpha\|P^{\alpha/2}v\|,
                              \qquad 0<\alpha<3 .
            \quad}                                                  \tag{6}
$$
输入零谱由 (5) 令 $\lambda\downarrow0$ 消去。先在输入有限带作，按闭性得到整个域。$\alpha=1$ 即 (2)。若限制 $q\ge 2k_0$，$k_0\ge1$，则 (5) 的指数变为 $k_0+1/2$，(6) 可到所有 $\alpha<2k_0+1$，此时只对**输出**附加该角投影。

特别地，若 $v$ 在某个正指数 $e^{aP}$ 的域中，则在每个固定正能量上带 $E\le L$ 有
$$
       \|\mathbf1_{E\le L}\mathbf1_{\max(|J|,|S|)\ge m}v\|
           \le \frac{C_{a,L}^{m+1}}{m!}\|e^{aP}v\|
                                 \qquad(m\ge1).                     \tag{7}
$$
在 $P$ 的各单位带 $k\le P<k+1$ 先对固定 $q$ 用 (1) 及 $e^{-ak}$，求和至多为
$C_{a,L}^{q+1}\Gamma((q+3)/2)/q!$ 乘图范数。再按 $q\ge2m$ 求和得 (7)，不付每个 $q$ 内的重数。可用于共同谱带稿 (5) 的热多磁测试。这里没有证明任意零长度点源的热波属于此指数域，也没有证明共同带投影与任一自旋截断对易。

# 任意纵向余量的单点正弦

用[奇数阶稿 (1)–(4)](odd.md)的单纤维输入。记 $L(I)=b p^a(I)$，$p^a$ 是实际光线位置概率的原子部分，$l_y=b p(\{y\})$。取有界 Borel 实窗 $f$，支于 Borel 集 $I$，置
$$
                        S_z(f)=\sum_y f(y)\sin(z l_y)
                              \qquad (z\in\mathbb R).
$$
这是自伴乘子，模至多 $|z|\|f\|_\infty b$。以下取 $A\in\mathcal N$，对 $a$ 有有界的一次对易子，且 $A,A^*$ 保持 $\operatorname{Dom} b$。取 $C,C^*$ 也保持 $\operatorname{Dom} b$。不要求各向量对 $b$ 有非零半径的解析性。

## 有限余量

设 $T\ge|z|$。对
$$
        C\in\operatorname{Ad}(e^{-iT L(I)})\mathcal N'
$$
有
$$
                    \boxed{\quad [[S_z(f),A],C]=0
                                      \quad\text{于 }\operatorname{Dom} b. \quad} \tag{1}
$$
特别允许 $C\in\tau_{-T}(\mathcal N')$，$\tau$ 为 $b$ 的平移。由 $T b-T L(I)$ 向内，后一代数包含在前者内。也可把 $L(I)$ 换成 $b p(I)$。第一算子本身已有一定正向余量时可用共同共轭把它让给第二端。

## 单格恒等式

先取 $f=\mathbf1_I$。对任一 $D\subset I$，写 $L=L(D)$。由 $T L(I)\pm zL$ 都向内，$\operatorname{Ad}(e^{\pm izL})A$ 均与 $C$ 交换。将两式相减再除以 $2i$，得下式右端与 $C$ 交换：
$$
 \begin{split}
   \frac{\operatorname{Ad}(e^{izL})A-\operatorname{Ad}(e^{-izL})A}{2i}
     &=[s(L),A]+s(L)A d(L)-d(L)A s(L),\\
   s(l)&=\sin(zl),\qquad d(l)=\cos(zl)-1 .
 \end{split}                                                        \tag{2}
$$
这一步不能在算子域上直接将 (1) 按奇次幂的 Taylor 级数求和。

## 异端的同格项

对步长 $\epsilon>0$，取等长半开格，原点在一个周期均匀随机平移。记 $D$ 为各格与 $I$ 的交集。对任一连续 Lipschitz 函数 $F$ 且 $F(0)=0$，有
$$
        \sum_D\left|F(L(D))-\sum_{y\in D} F(l_y)\right|
                                 \longrightarrow0                  \tag{3}
$$
逐谱点且一致于平移。事实上只保留任意有限枚原子时，小步长下各格至多一枚，余下费用至多两倍 Lipschitz 常数乘剩余总质量。这也给 (3) 在 $\operatorname{Dom}b$ 向量上的强收敛。令 $s_D=\sum_{y\in D}s(l_y)$，$d_D$ 类似。对 $\xi,\zeta\in\operatorname{Dom} b$，用 (3) 及 Cauchy 可在
$$
                  \sum_D \langle \xi,s(L(D))A d(L(D))\zeta\rangle
$$
中将两个函数换成 $s_D,d_D$，误差一致趋零。确实各端格范数平方和至多 $z^2\|b\,\cdot\,\|^2$，由 (3) 的逐点绝对和收敛，误差平方和趋零。所有可数和均可先取有限部分再用同一界收敛。

置
$$
                  H_F(q)=\sum_{y\in I} e^{iqy}F(l_y).
$$
若 $F=s,d$，把[奇数阶稿 (2)](odd.md#高频选择单点质量)中的函数改为
$$
                \Phi_{F}(t)=2t F(1/(2t)),\qquad t>0,
$$
在 $0$ 处取零，在无穷取 $F'(0)$，则有同一证明。$\Phi_F$ 在预解紧化上连续，且模至多 $|z|$。所用的 $H_1(q)$ 仍指 $F(l)=l$。先限 $b$ 带，再用 $\|H_F(q)u\|\le |z|\|bu\|$。故
$$
        \langle H_s(q)\xi,A H_d(q)\zeta\rangle
                 -\langle H_d(q)\xi,A H_s(q)\zeta\rangle
                        \longrightarrow0\qquad(|q|\to\infty).       \tag{4}
$$
对平移求平均，有
$$
      \mathbf E\sum_D\langle s_D\xi,A d_D\zeta\rangle
        =\int_{\mathbb R}\langle H_s(q)\xi,A H_d(q)\zeta\rangle
                   \frac{\epsilon}{2\pi}
                   \left(\frac{\sin(q\epsilon/2)}{q\epsilon/2}\right)^2dq .
                                                                    \tag{5}
$$
可直接对 $u\mapsto\sum_{y\in I\cap[u,u+\epsilon)}s(l_y)\xi$ 作 Hilbert 值 Plancherel，对另一端用 $d$ 代替 $s$ 并乘 $A$。函数二次可积由总质量上盖和区间长度得到，Fourier 表达先逐谱点取有限原子再按同一界恢复。这样无需对 $A$ 预设逐谱点的可积核。(5) 的频率概率在 $\epsilon\downarrow0$ 时离开每个有界区间。于是 (4) 给 (2) 的两个异端项求和再平均后相互抵消。

最后用 (3) 处理 (2) 的第一项。将 $C$ 和 $C^*$ 置于测试端仍可用同一极限，得 (1)。任一简单 $f$ 用各指标的结论，最后作有界 Borel 窗的一致逼近。

## 与磁窗有关的几何读法

若 $A$ 在 $u<0$ 的开菱形内，$C$ 在 $u>0$ 的开菱形内，并且存在有界光滑实剖面 $g,h$，满足 $g-h\ge |z|\mathbf1_I$，$A\in\mathcal M(W_g), C\in\mathcal M(W_h)'$，则 (1) 仍成立。此处须注意，共同用 $e^{-i H_g}$ 共轭后，$A$ 未必仍有有界 $a$ 对易子。实际应用直接用 (2) 的包含
$$
        \operatorname{Ad}(e^{\pm izL(D)})\mathcal M(W_g)
                     \subset\mathcal M(W_h)
$$
即可，因为 $H_g-H_h\pm zL(D)$ 向内。其余各步保持原来的 $A$ 作 (4)。$\mathcal M(W_g)=\operatorname{Ad}(e^{iH_g})\mathcal N$ 取 [08 剖面代数](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#代数的半侧包含)。适当平移下的对楔也可使用。

例如 $A,C$ 的紧支横坐标相隔距离 $d>0$，纵向均在固定有界段。给定任意有限 $T$，若两者在 $u=0$ 两侧的法向距离都充分小，则可让上述差在整条实轴至少 $T$。取 $g$ 在 $A$ 的横支撑邻域低于其 $v$ 下界，在 $C$ 的横支撑邻域高于其 $v$ 上界加 $T$，并令 $h=g-T$。按[剖面域](../../20261211-ising-c4-08-even-spectrum/cut.md)的抛物线上盖，法向距离趋零后，离开邻域的剖面值不再影响两紧支撑，故有相应包含。对 $C$ 端可用 $W$ 的反射将负剖面代入，再用对楔类空包含。此例只在每个固定离面距离下对有界平移光滑化算子应用 (1)，尚未把磁点的负阶波直接代入。

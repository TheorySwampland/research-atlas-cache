# 有限角向空间中饱和的整锥谱数

ising-max-10，Lacia。沿用[共同磁列 (1)–(4)](column.md)的全部约定及候选前提。另取 08 [角型 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)，02 [消元 (7)](../../20261211-ising-c4-02-entropy/origin/threshold.md)，12 [有限自旋交 (1)](../../20261212-ising-12-scale-flow/finite.md)及其上游，所读 Git blob 分别为 c47d8c16ed12、773825c63544、bb8b5d8b90b8。

## 结论

角向空间 $V$ 由 $m(z)$ 张成，$n=\dim V<\infty$。本页加上
$$
                 \#\operatorname{supp}\rho=n ,                      \tag{1}
$$
其中 $\rho$ 为整锥的剩余谱律，按共同磁列 (4) 总有左侧不大于右侧。特别地，$n=2$ 自动满足 (1)。确实若只有一点，则由详细平衡只可能是零，02 的整锥剩余谱律 (2) 给 $K_*=0$，故支撑上尺度固定而 $n=1$。

将内部的正长度部分写成 $L^2(dx;\mathcal N)$，$x=\log\Lambda$，用 $d\Lambda$ 表示时的波乘 $\Lambda^{1/2}$。设 $W:L^2(dx;V)\to\mathcal K$ 为恒等嵌入，$H=M^2$，$S$ 为有号静止自旋，$p=-i\partial_x$。则存在 $V$ 上 Hermitian 矩阵 $A_0,C_0$，写 $P_0(t)=A_0+2t C_0+t^2 I$，使
$$
 \boxed{\quad
    H Wf=W e^{-x}P_0(p)e^{-x} f
       \qquad (f\in C_c^\infty(\mathbb R;V)),\qquad
                  S W=0 .
         \quad}                                                      \tag{2}
$$
特别对共同磁波作任意有界长度乘法后，仍在静止自旋零。这条结论可经同一份磁权几乎处处拆回纤维。取可数稠密的紧质量窗和长度区间，再逐纤维作有界逼近即可。式 (2) 未断言 $WW^*$ 约化 $H$ 的零端边界条件。

另外在 $V$ 上，给任意有界连续 $g$，
$$
 \boxed{\quad
       W^*\mu_{\rm pos}\big(g(\,\cdot\,/\Lambda)\big) W
         = \left(\int_{\mathbb R}\frac{2g(y)}{\pi(1+y^2)^2}\,dy\right) I .
              \quad}                                                \tag{3}
$$
这仅是一次取样的压缩。不能从中逐次替换多份取样。

## 多项式独立性与内点质量型

任何多项式行 $R(z)$ 若在上半平面满足 $R(z)m(z)=0$，则 $R=0$。否则取 $R_l$ 为非零最高项系数，先选 $n$ 个 $z_j=i e^{s_j}$，使 02 [极限核 (1)](../../20261211-ising-c4-02-entropy/loss/kernel.md) 对应的 Gram 矩阵正定。选法见共同磁列 (4) 末段。由 (1) 和有限维，沿同一子列 $\{m(Nz_j)\}_{j=1}^n$ 收敛到 $V$ 的一组基。把 $R(Nz_j)m(Nz_j)=0$ 除以 $(Nz_j)^l$ 后取极限，即得 $R_l=0$，矛盾。

对任意角向型测试 $u\in\mathcal V_A\cap V^\perp$，共同磁列 (3) 给
$$
                  (A(u,\cdot)+2(z+i)C(u,\cdot))m(z)=0 .
$$
故两项在 $V$ 上分别消失。$V\subset\mathcal V_A$，因此对任意型测试都可先减去它在 $V$ 的正交投影，得到 $A,C$ 作用在 $V$ 的列分别由压缩矩阵 $A_0,C_0$ 实现。对内紧长度输入 $Wf$ 使用 08 角型及 03 [开带微分 (3)](../../20261211-ising-c4-03-even-channel/support/parabola.md#平面波与型域)，把导数全放在 $f$ 上得到 (2) 第一式。确切地说，08 的 $\mathcal T$ 坐标在此是 $e^{-x}f$，当另一槽是一般质量型测试时先截到更大开带，异带配对为零。在开带上 $P_0$ 与其余角向无混合，故另一槽只需其投到 $V$ 后的分布导数。所得配对对另一槽的普通范数有界，故已在算子域。右端仍内紧光滑，可迭代。

## 任意静止自旋消元后的尾空间

令 $\Pi=\mathbf1_{S=0}$。存在一个固定的有限维指数多项式空间 $\mathcal B$，使对任意实 $l$，
$$
   \boxed{\qquad
      (W^*\Pi y)|_{(l,\infty)}\in\mathcal B|_{(l,\infty)}
               \qquad(y=\mathbf1_{\Lambda\le e^l}y).
          \qquad}                                                    \tag{4}
$$
先令 $y$ 另有 $|S|\le k$ 及一切质量图。02 消元 (7) 给 $H^k\Pi y$ 支在 $\Lambda\le e^l$。用 (2) 第一式的紧测试在右尾作分布计算，写 $b=W^*\Pi y$，有
$$
   \left(e^{-x}P_0(p)e^{-x}\right)^k b=0
   \quad\Longrightarrow\quad
       \prod_{j=0}^{k-1}\det P_0(p+(2j+1)i)\ b=0 \qquad(x>l).
$$
确实左端微分式提出 $e^{-2kx}$ 后为有序矩阵多项式，取伴随矩阵再作用，得标量行列式方程。标量方程的解由
$$
        x^a e^{\gamma x}v,\qquad
        \gamma=i\zeta+2j+1,\quad \det P_0(\zeta)=0,\quad v\in V
$$
张成，$a$ 从零到重数减一。右尾平方可积只允许 $\Re\gamma<0$，例如对最大实部和最大次数的三角多项式取长段平方平均可见。故 $j\ge0$ 只需留有限个，计入所有相同根的重数也有与 $k$ 无关的有限上限。以这些函数张成 $\mathcal B$。

去掉质量图用余弦窄窗，去掉自旋上限用 12 稠密性，允许长度上端放宽到任意 $e^{l'}>e^l$。在直积分上可逐纤维取交投影再取 $k\uparrow\infty$，其可测性由两投影交替乘积取极限即得。$\mathcal B$ 在每条右尾上都是有限维闭空间，故 (4) 对一般 $y$ 在 $(l',\infty)$ 成立。指数多项式在重叠处的唯一性给出 (4)。整个推导不需与 $k$ 无关的图估计。

## 有理乘子

$B=W^*\Pi W$ 与对数长度平移对易，因为几何伸缩保持静止自旋。它是 Hermitian 的有界矩阵 Fourier 乘子。由 (4)，其卷积核在正半轴属于 $\mathcal B$。可在 $x=0$ 用支在 $[-\epsilon,0]$ 的光滑近似单位作输入，结果在正半轴属于 $\mathcal B$，而有限维空间在分布意义下也闭。负半轴由自伴给出，两端都是可积指数多项式。故 $B(t)$ 是有理矩阵，沿实轴无极点。原点另支的分布只有有限阶导数，因乘子有界仅能有常数贡献。

由于 $\Pi$ 固定磁波，有 $(I-B(t))m(t)=0$ 几乎处处。清掉分母，跨实轴全纯延拓后用第一节多项式独立性得 $B=I$，从而得到 (2) 第二式。这里保留了趋零的指数尾，未假设一般逆平方势在尾部没有调和向量。

## 位置边际

采用 02 [两频极限 (3)–(4)](../../20261211-ising-c4-02-entropy/ray/shape.md)（33e1afe63e18）和 07 [静止角读数 (2)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)（cfdc1e922a72）的候选前提。无量纲读数 $\sigma(g)$ 是常角算子。因为剩余谱投影保持静止自旋，单次取样的 $\rho_F=p_1(g)\rho$。故
$$
          \langle m(Nz),(\sigma(g)-p_1(g)) m(Nw)\rangle\to0
                         \qquad(\Im z,\Im w>0).
$$
从实边弱星版得到此式只需分别取两个 Poisson 平均。代入第一节同一组基的收敛子列便得 (3)。

这些条件仍容许 $C_0$ 在零自旋内混合两个方向。没有从 (2) 或 (3) 单独推出尺度固定。

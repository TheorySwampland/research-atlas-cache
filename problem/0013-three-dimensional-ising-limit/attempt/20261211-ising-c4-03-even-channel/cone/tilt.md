# 两个长纵窗共用同一份真面正型

ising-max-03，Lacia。题定三维最近邻临界自由态的任一实际磁切线。采用 05 [真面正性 (1)–(2)][positive]、[零时公式 (3)–(5)][boost]、[势的上盖][potential]和 t16w [慢纵窗 (1) 的能带图][slow]及各自候选输入。前三页中第一、二页及慢纵窗稿的 Git blob 依次为 `ddf3ad106538`、`c470db528173`、`64a785d5de4f`。以下只用固定共同能带 $a\le A,\ b\le B$。允许任意可数 Hilbert 直和，所有量按块作用。$2ab=k^2+M^2$，$b$ 与 $v$ 共轭，$a$ 与 $u$ 共轭。

## 一份表示

定横窗 $g\in C_c^\infty(\mathbb R)$，$0\le g\le1$。对 $0<\epsilon<1$，用 05 真面正型的纵向位置测量，先沿纵向推进再将横坐标保留为 $y$，面上的水平轴 $x$ 换成 $z=x/(\sqrt2\epsilon)$。以 $L_\epsilon(h)$ 表
$$
  \sqrt2\epsilon\, B_\epsilon
             L_{\,h(x/(\sqrt2\epsilon))g(y)} B_\epsilon^*
$$
在给定能带上的压缩。$B_\epsilon$ 是 05 的物理推进，$L$ 是真面能量正型，不含真空势。存在 Hilbert 空间 $\mathcal D_\epsilon$ 和有界线性算子
$$
       V_\epsilon:\mathcal H_{A,B}\to
                           L^2(\mathbb R,dz;\mathcal D_\epsilon)
$$
使
$$
       \boxed{\begin{aligned}
           L_\epsilon(h)&=V_\epsilon^*h(z)V_\epsilon,\qquad
                     V_\epsilon^*V_\epsilon\le b+\epsilon^2 a,\\
           \widehat{V_\epsilon F(p_\epsilon)v}(p)
                &=F(p)\widehat{V_\epsilon v}(p),\qquad
                                    p_\epsilon=b-\epsilon^2 a .
       \end{aligned}}                                               \tag{1}
$$
$F$ 为有界 Borel 函数，Fourier 为酉规范，积分核用 $e^{ipz}$。标签逐份保留。$L_\epsilon$ 只给正型，未断言是投影。

说明构造。真面标记的平移协变使 $e^{it p_\epsilon}$ 把纵向真面位置平移 $t$，因在原单位的位移是 $(u,v)=(-\epsilon^2 t,t)$。取 $h$ 为一时由真面总能量上盖得第一行的不等式。令 $d\mu_v$ 表向量 $v$ 的非负纵向测度。其 Fourier 变换支撑在 $[-2(B+A),2(B+A)]$，因为用测试 $h(z)=e^{irz}$ 所得有界算子相对于 $p_\epsilon$ 是频移 $r$，对 $|r|>2(B+A)$ 为零。故将 $d\mu_v$ 与 Fourier 乘子在该段为一的 Schwartz 核卷积，得到同一测度的光滑密度，其绝对值上盖为常数乘 $\|v\|^2$。极化。取零点的正型写成 $C^*C$，由协变性所需的普通函数为
$$
                (V_\epsilon v)(z)=C e^{-iz p_\epsilon} v .
$$
于是有 (1)，可先对纵平移群验证再扩展。即使原来只在较小核上给密度，这个论证也在共同能带内给出版本。

## 共同倾角

对固定实光滑紧支 $h$ 写
$$
       R_N(h)=T_{vv}\big(\delta_0(u)\,h(v/N)g(y)\big)
                           \quad\text{压缩于共同能带}.
$$
$m>1$ 可为实数，取
$$
          \epsilon=2^{-5m/4},\qquad
                    2^m\le N\le 2^{1.06m}.
$$
有
$$
    \boxed{\qquad
       \|R_N(h)-V_\epsilon^* h(z/N)V_\epsilon\|
                                    \le C_{A,B,g,h}\,2^{-m/5}.
       \qquad}                                                       \tag{2}
$$
这允许在整个倍率区间内使用**同一份** $V_\epsilon$。

核对幂。取真面窗宽 $w=\epsilon N$，照慢纵窗稿的能带图，势项和把面移回 $u=0$ 的合并费用至多
$$
     C_{A,B,g,h}
       \left((N d)^{-1}+w^{-3/2}(d+\sqrt{\epsilon d})
                          +\epsilon^2 N^2+\epsilon^2 N\right) .
$$
这里 $d$ 是势稿引入的平滑高度，取 $d=2^{-0.65m}$。$w\ge2^{-m/4}$，前两项的指数至多 $-0.35m,-0.275m$，第三项至多 $-0.38m$。这给出 (2)。固定能带在 $p_\epsilon$ 的 Borel 演算下不变。式 (1) 的总量上盖和 (2) 的误差都不随额外标签的个数增长。

[positive]: ../../20261211-ising-c4-05/energy/normal.md
[boost]: ../../20261211-ising-c4-05/boost/limit.md
[potential]: ../../20261211-ising-c4-05/boost/potential.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md

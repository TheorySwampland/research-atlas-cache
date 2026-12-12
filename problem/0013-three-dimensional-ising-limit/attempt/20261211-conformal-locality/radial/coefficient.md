# 应力的二点归一与磁四点中的实际投影

采用[初级场稿](primary.md)的尺度协变前提。先把单应力变换律推到任意分离乘积，再确定两个标准系数。

## 任意次应力的变换

给定一枚小球上的张量测试 $H$，支撑避开 Möbius 映射 $g$ 的极点。将张量按
$$
                 H^g(gx)=Q_g(x)H(x)Q_g(x)^\top
$$
换元，不需要再乘体积因子，因为张量维数恰为三。对任意与该球分离的开集内、避开极点的有界磁读数 $G$，有
$$
                      \langle T(H)G\rangle
                         =\langle T(H^g)U_g G\rangle .              \tag{1}
$$
先用[单应力公式](primary.md)积分分离磁窗乘积，再按其稠密性和[有界壳代表](../stress/separated.md)延拓。若需要，可把支撑避开极点理解为先在其两侧作紧集穷尽。对每一张量小支撑，在有固定余量的邻域内取相应壳代表 $Z$。由 (1)，$U_g Z$ 在该邻域像以外的全部读数下，代表变换后的应力。两两分开的邻域可以同时使用，故按[壳乘积公式](../stress/separated.md)得到任意分离应力、磁场乘积的协变。对一般分离支撑先作小块分割。取 $g=j$ 也说明张量的几何球面反射与所构造的径向向量内积相容。

## 两个系数

记 $I_{ij}(z)=\delta_{ij}-2z_i z_j/|z|^2$，并以 $A:B$ 表 Frobenius 内积。对任意常数对称无迹矩阵 $A,B$，
$$
 \left\langle (T(z):A)(T(0):B)\right\rangle
               = C_T |z|^{-6}\,A:\big(I(z) B I(z)\big),\qquad
                                     0<C_T<\infty .                 \tag{2}
$$
事实上把两个点移到零与无穷远，在无穷远用反演坐标定标。旋转不变的双线性型在无迹对称矩阵上只能是内积的倍数。由反演的正交部分得到 (2)。径向点态由小窗强逼近，反射后的应力用 (1) 变换。两端取点给
$$
                       \langle\mathsf T_A,\mathsf T_B\rangle
                                                 =C_T A:B .
$$
由[点态非零性](primary.md)得正性，有限性也可直接由[分离核界](../stress/kernel.md)得到。

二磁一应力的分离公式为
$$
 \begin{aligned}
  \langle T(z)X(x)X(y)\rangle
    &=-\frac{3\Delta}{8\pi}
       \frac{|x-y|^{3-2\Delta}}{|z-x|^3 |z-y|^3}
          \left(\widehat V\otimes\widehat V-\tfrac13 I_3\right),\\
   V&=\frac{x-z}{|x-z|^2}-\frac{y-z}{|y-z|^2},
                         \qquad \widehat V=V/|V| .                   \tag{3}
 \end{aligned}
$$
将 $z$ 送到无穷远，平移不变性只留下两个像点之差，轴向不变性和无迹性固定矩阵形状。再按齐次性和反演拉回即得上式差一个常数 $c$。确定它时，取以 $x$ 为心的速度 $(u-x)\chi(|u-x|/h)$，截断在一内为一、二外为零。$\Delta_0=\Delta$ 时应力对纯迹的混合分布为零，包括接触。因此[磁阶公式 (3)](../stress/contact.md)的左边只读环带。令两枚磁概率窗先缩到 $x,y$，右边为 $\Delta |x-y|^{-2\Delta}$。再送 $h\to0$，环带积分为
$$
      4\pi\,\tfrac23\, c |x-y|^{-2\Delta}\int_0^\infty\chi'(s)\,ds .
$$
得 $c=-3\Delta/(8\pi)$。这一步使用了原格单位接触，不能只从对称性确定符号和系数。

## 正交投影的读数

在单位球内取两个互异点 $x,y$。向量 $[X(x)X(y)]$ 可由两枚收缩概率窗定义，反演后的四点核分离且光滑，故逼近在[径向范数](space.md)下 Cauchy。先令 $x,y\ne0$，令 $L=|x-y|$，$n=(x-y)/L$。由 (3)，
$$
         \langle \mathsf T_A,[X(x)X(y)]\rangle
                          =-\frac{3\Delta}{8\pi} L^{3-2\Delta} A:nn^\top .
$$
令 $\Pi_{\mathsf T}$ 为到五维应力点态空间的正交投影。取五枚正交归一的对称无迹矩阵并求和得到
$$
       \boxed{\quad
         \|\Pi_{\mathsf T}[X(x)X(y)]\|^2
                              =\frac{3\Delta^2}{32\pi^2 C_T} L^{6-4\Delta}.
                \quad}                                               \tag{4}
$$
这只计算指定应力所占的份额，未断言维数三自旋二的全部重数。以固定的两个互异内点用 Wick 上盖整个四点范数，结合 $\Delta\ge\alpha$，给 $C_T$ 一个与切线无关的正下界。(2) 已有一致上界。

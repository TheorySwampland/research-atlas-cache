# 两次独立读数的远尾与同点原子

本端 ising-c4-06。沿用[能量稿](energy.md)、[等距稿](isometry.md)的候选输入和符号。在 $\mu$ 的共同交换谱上，每一点有一份标量概率 $\rho$。记 $\mu^{[2]}(dx)$ 是对应于
$$
              \rho(\{x\})\,\rho(dx)
$$
的算子值测度，等价地取两次条件独立读数，将联合测度限制在对角再推到第一坐标。这里没有从固定单点的算子原子为零推出 $\rho$ 无原子。

## 结论

取伸缩不变概率，定义正测度
$$
   \beta_R(dx,dy)=R^5\langle Z_1,\mu(R\,dx)\mu(R\,dy)Z_1\rangle
                              \qquad(x,y\in\mathbb R^\times).
$$
则它模糊收敛到非负 Radon 测度 $\beta$，满足
$$
 \boxed{\quad
    \iint\overline{g(x)}\,k(y)\,\beta(dx,dy)
                  =\int\langle B_g(x),\mu^{[2]}(dx)B_k(x)\rangle
                  \qquad(g,k\in C_c^\infty(\mathbb R^\times)).
       \quad}                                                       \tag{1}
$$
$\beta(aE)=a^{-5}\beta(E)$，$a>0$。它在两轴交换和同时反射下不变。特别地，右侧对不必相同的两个非负测试也非负。左侧是同一标量概率上的两个点，不是两个边际平均的乘积。

## 证明

用[能量 (1)](energy.md)，只取通常 Hilbert 范数。有
$$
         \beta_v(\bar g\otimes k)
          = v^4 \langle G(g)Z_v,G(k)Z_v\rangle
          = \langle K_v(g),K_v(k)\rangle+O_{g,k}(v^{-1/2})
                                                          \qquad(v\ge1).
$$
对复测试可按实部、虚部分开，使用 $\mathscr R(v)$ 的复线性和等距性。右端的 $K_v$ 是把 $e^{ivx}B_g(x)$ 按 $\mu(dx)$ 积分。它从膨胀空间到内部空间的算子范数至多一，因它是相位调制后取条件期望。[等距稿 (1)](isometry.md) 使被积函数有有限范数。

现取任意光滑紧支于正半轴的概率密度 $w$，以 $v=aR$ 对 $w(a)da$ 平均。对每个交换谱点，多出的相位是 $e^{iaR(y-x)}$，平均后趋于 $\mathbf1_{x=y}$，绝对值至多一。乘积可积性由两份膨胀空间范数的 Cauchy 不等式得到，故支配收敛给
$$
         \lim_{R\to\infty}\int w(a)\beta_{aR}(\bar g\otimes k)\,da
            =\int\langle B_g(x),\mu^{[2]}(dx)B_k(x)\rangle .
$$
在任一离轴紧集上，取同一非负测试两次可见 $\beta_R$ 质量一致有界。任取模糊子列极限，按 $\beta_{aR}(F)=a^5\beta_R(F(\cdot/a,\cdot/a))$ 和 $a$ 的连续性去掉平均，得到 (1)。乘积测试决定 Radon 测度，故全极限成立。交换性来自 $\mu$ 的各值交换，反射所需实结构同[等距稿](isometry.md)。

## 零点的限制

若 $g,k$ 的支撑在同一个离零紧环，则将其中一个截断到支在该环内任意小开集，(1) 仍由正测度控制。特别存在常数 $C_I$，使对固定紧环 $I$ 内的测试
$$
          \int\langle B_g(x),\mu^{[2]}(dx)B_g(x)\rangle
                                    \le C_I\|g\|_\infty^2 .          \tag{2}
$$
下一节给出不依赖环的上盖。

由齐次性作变量变换，在 $\mathbb R^\times\times\mathbb R^\times$ 上写
$$
     \iint F(x,y)d\beta
        =\sum_{\epsilon=\pm1}\int_0^\infty \frac{dr}{r^6}
                       \int F(\epsilon r,\epsilon r u)\,\theta(du). \tag{3}
$$
这里 $\theta$ 是正 Radon 测度。统一的 $\theta$ 来自同时反射。交换两坐标给
$\int f(u)d\theta=\int |u|^5 f(1/u)d\theta$。

## 从导数界降为零阶上盖

取固定光滑非负实函数 $\chi$，支在 $[-2,2]$，在 $[-1,1]$ 为一。令 $g_L(x)=|x|^{5/2}\chi((\log|x|)/L)$，$L\ge1$。将 (1) 左侧除以 $2L$，用 (3) 计得
$$
          \int |u|^{5/2}\int_{\mathbb R}
           \chi(s)\chi(s+L^{-1}\log|u|)\,ds\,\theta(du).
$$
由 $\mu^{[2]}\le\mu$ 与[等距式 (1)](isometry.md)，上盖为
$c\int(5\chi/2+\chi'/L)^2ds$。故 Fatou 给
$$
          H=\int |u|^{5/2}\,\theta(du)\ \le\ 25c/4 .
$$
由 [02 二动量 (1)](../../20261211-ising-c4-02-entropy/pairing.md)，在该稿的额外候选输入下 $c=3D/4$。对 (3) 的内外两测试在 $dr/r^6$ 上用 Cauchy 得
$$
       \boxed{\quad
             \int\langle B_g,\mu^{[2]}(dx) B_g\rangle
                     \le H \int |g(x)|^2\,\frac{dx}{|x|^6}.
        \quad}                                                      \tag{4}
$$
这是最佳常数，由 $g_L$ 及支配收敛给出。它也等于偶的齐次指数 $5/2$ 在对数轴上的乘子值。

## 范围

式 (4) 对 $\mu$ 本身一般不成立，因为 [02 二动量稿](../../20261211-ising-c4-02-entropy/pairing.md)和[等距式](isometry.md)给出的是严格正的一阶导数范数。此处没有证明 $\mu^{[2]}$ 与 $\mu$ 在 $B_g$ 上同阶。即使 $\beta=0$，原子以外的 $\mu$ 部分仍可贡献全部一阶项。

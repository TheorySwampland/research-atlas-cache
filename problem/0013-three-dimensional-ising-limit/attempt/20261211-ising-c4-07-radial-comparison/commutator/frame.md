# 双腿的方向无关性

本端 ising-c4-07，Lacia。候选推导。用[单原子场](generator.md)、[同向两波的乘法 (5)](../chart/ray.md#两种乘法一致)和[双无质量平移](pair.md)的记号。假设 $\mathcal H_{1,X}\ne0$。选翻号确定且楔模共轭实的内部单位向量 $c\in\ker\kappa_X$，采用[零质量壳排除](../massless/fiber.md)及其[无奇偶版本](../massless/energy.md)。实际只需 $c$ 不含零质量。令 $X_\delta=\sigma_{\log\delta}X$，沿 $\delta\downarrow0$。以下只用有限计数层上的场和其有界谱截断，不依赖全网半阶图界。也可直接采用 [Weyl 差商 (1)](weyl.md) 替换全部谱截断及有限层乘法。

## 单腿换轴

用 $\mathfrak h=L^2(db\,dk/b)$ 表示未来无质量标量壳，$U_0(g)$ 为光向变量上的无质量标量表示，$U_\delta(g)$ 为真实表示。$g$ 是任意固定的连通 Poincaré 群元。则
$$
       \boxed{\qquad
       \|U_\delta(g)j_\delta z-j_\delta U_0(g)z\|\to0
                              \quad(z\in\mathfrak h) .
       \qquad}                                                      \tag{1}
$$

平移已见[平移稿 (2)](pair.md)，只用普通范数，故无图域限制。对 Lorentz 变换用[标架稿](../global/angle.md#内部表示)中的诱导表示。单切线时先按质量 Casimir 分解，在几乎每枚正质量上用传递轨道与整数自旋，质量测度不要求绝对连续。选择 $X$ 上的分解，再用单位换元将同一分解搬至 $X_\delta$，质量标号 $M$ 在后者读作 $m=\delta M$。这与[平移稿](pair.md)的内部换元相容，因推进和保持 $n$ 的零旋转确定外部标架，剩余的平凡化只在内部。$2\pi$ 旋转恒等由标量磁场重建得到，不要求 $c$ 自身是自旋本征态。

固定 $\Lambda$，$p=a n+b d+k e$，$n\cdot d=1,\ a=(k^2+m^2)/(2b)$，$b'=n\cdot\Lambda p$。在各自动量的适配标架中第一根静止轴为 $e_z(p)=m n/b-p/m$。所以
$$
             \Lambda e_z(p)-e_z(\Lambda p)
                       =m(\Lambda n/b-n/b') .
$$
对于几乎处处的固定 $b,k$，$m\downarrow0$ 时 $b'$ 有严格正的极限。例外只是一条射线。两根轴在同一静止平面上，故 Wigner 转角 $\gamma$ 满足
$$
        2(1-\cos\gamma)=2m^2\frac{n\cdot\Lambda n}{bb'}\to0 .
$$
每个固定整数 $j$ 的 $e^{ij\gamma}\to1$。在内积中把输入变量取作积分变量，先取两个紧支光滑外窗，Jacobian 由不变测度 $db\,dk/b$ 消去。被积函数逐点收敛，以一端紧支乘另一端上确界及 $c$ 在各 $(M,j)$ 的有限平方范数律支配。故目标向量与真实向量的内积趋共同平方范数，给出强近似。再由等距性稠密延拓，证 (1)。这一步没有对趋零质量后的所有自旋要求共同速率。

## 截断乘法

固定基准方向 $n$，$W=\{u<0<v\}$。设 $\xi\in\mathfrak h$ 是右楔标准实向量，$A_\delta$ 为 $j_\delta\xi$ 的右场，按有界谱投影从纯有限原子子代数提升。记 $A_{\delta,K}=[A_\delta]_{[-K,K]}$，即按实值截断至所给区间，$K\ge1$。下列计算只用
$$
 \begin{aligned}
       A_\delta\Omega&=j_\delta\xi,\\
       A_\delta j_\delta z&=D_\delta(\xi\otimes z)
                                        +\langle\xi,z\rangle\Omega,\\
       \|(A_{\delta,K}-A_\delta)\Omega\|&\le C_\xi K^{-2},\\
       \|(A_{\delta,K}-A_\delta)j_\delta z\|
                                     &\le C_\xi\|z\|K^{-1}.
 \end{aligned}                                                       \tag{2}
$$
由[生成场第一节](generator.md#域及从属性)的计数界，真空上用三次幂，单腿上用二次幂即可。对左楔场第二行两腿次序交换，按 [chart 同向对易 (5)](../chart/ray.md#两种乘法一致)，$D_\delta\Sigma=D_\delta$，故不变。两侧各自从纯有限原子标准代数提升。这里的等式均在纯有限原子上检查，谱截断提升后对相同向量不变。

允许先作保持单腿、真空和计数的剖面共轭 $V=e^{iH_f}$。此时 $\xi$ 改为 $V_0\xi$，$V_0=e^{ib f(Y)}$。确实 $V j_\delta=j_\delta V_0$，且 $V D_\delta=D_\delta(V_0\otimes V_0)$，后式由[最高项的分割](highest.md#各分割上的等距映射)给出。特别对 $f$ 为二次多项式也成立。

给任意两个上述场，再分别施以 $g,h$ 的几何共轭。令
$$
  A_{\delta,K}^{g}=U_\delta(g) A_{\delta,K}U_\delta(g)^*,\qquad
  B_{\delta,K}^{h}=U_\delta(h) B_{\delta,K}U_\delta(h)^*,\qquad
  x=U_0(g)\xi,\quad z=U_0(h)\eta,
$$
其中 $\eta$ 是第二个场的单腿参数，剖面变化已吸收。置
$$
       D_\delta^g=U_\delta(g)D_\delta
                         (U_0(g)^*\otimes U_0(g)^*) .
$$
则
$$
 \boxed{\quad
   \limsup_{\delta\downarrow0}
    \|A_{\delta,K}^{g}B_{\delta,K}^{h}\Omega
          -\langle x,z\rangle\Omega-D_\delta^g(x\otimes z)\|
                                \le C_{\xi,\eta}/K .
      \quad}                                                         \tag{3}
$$
先把第二项作用真空的截断去掉，代价至多 $K C_\eta K^{-2}$。再用 (1) 将搬回第一标架的第二条真空腿换成 $j_\delta U_0(g)^*z$，在固定 $K$ 下误差趋零。最后在这一单腿上用 (2)。全程没有要求不同标架的能量图估计。若只在偶标准表示工作，可把有界截断在各自的偶局域代数中忠实提升，后文与整个磁网的对易按提升读。

## 共用相反楔

对每个 $g$，
$$
       \boxed{\quad
              \|(D_\delta^g-D_\delta)F\|\to0
                              \quad(F\in\mathfrak h\otimes\mathfrak h).
              \quad}                                                \tag{4}
$$
先取纯 Lorentz 变换，且 $m=g n$ 与 $n$ 不平行。在基准标架取一枚保 $n$ 的 Lorentz 变换 $r$ 将 $d$ 送到正比 $m$ 的向量，在第二标架取一枚保 $n$ 的 $t$ 将 $d$ 送到正比 $g^{-1}n$ 的向量。这两者只用 [chart 射线稿](../chart/ray.md)的 $S_n(c)$，对任一不平行于 $n$ 的未来零向量都可解出 $c$。于是
$$
           r W=W(n,m),\qquad g t W=W(m,n).
$$
两右场分别作 $r,gt$ 共轭后的有界截断对易。用 (3) 及逆序的 (3)，再投离真空，得
$$
   \limsup_{\delta\downarrow0}
        \|(D_\delta^r-D_\delta^{gt})(x\otimes z)\|
                       \le C_{\xi,\eta}/K .
$$
这里 $x=U_0(r)\xi,z=U_0(gt)\eta$，$x,z$ 可独立遍历相应标准实空间。两腿的交换用了 $D_\delta\Sigma=D_\delta$。因推进、保 $n$ 的剪切及其乘积的交织精确，后者用 $bY$ 是全位置测度的一阶矩，故剖面交织逐点截断即可，$D_\delta^r=D_\delta,\ D_\delta^{gt}=D_\delta^g$。令 $K\to\infty$。两个实空间的复张成都稠密，且各算子范数一致有界，得到 (4)。保 $n$ 射线的情形直接用精确交织。

对纯平移可用[双无质量平移 (1)](pair.md)。也可完全避开半阶提升。在以上比较中让一楔额外平移 $a$。选不平行的同一 $m$，先限 $a$ 使 $W(m,n)+a\subset W(m,n)$，两个截断仍然对易，故 (4) 对该平移乘前面的换轴成立。已有纯换轴的结论，消去该换轴得该平移的结论。此类平移包含开锥，用差可得任意平移。严格地，满足 (4) 的固定群元对乘法和逆封闭，按定义展开并用酉性即可。故此证明只需 (1) 中两平移的普通范数版本。

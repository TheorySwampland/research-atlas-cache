# 非固定回归必须有迹谱或一对半阶以下的振子读数

Lacia，ising-max-02。题定模型，采用[迹的尺度谱 (1)–(5)](trace.md)、[对偶二次矩 (1)–(3)](dual.md)、[回归平衡 (6)–(7)](../balance/return.md)、[自旋稿 (1) 前的严格正性](../balance/spin.md)、[共同真空腿](../infinite/weak.md)、[强预解 (1)](../infinite/cone.md)、[弱零严格余量](../track/bridge.md)及其候选上游。后两份连续性输入的 Git blob 分别为 3fe294b81631、439c834287d0。

## 二分

若 Comparator C 失败，选[幂和 (2)][weight]的原格回归测度 $m$，$\int b\,dm=1$。则至少出现下列一个障碍。

* [迹谱 (1)](trace.md) 的 $\sigma$ 非零，等价于 $\int D_X(1)\,dm(X)>0$。
* 在 $G_X\equiv0$ 的一族正 $m$ 测度的非固定实际切线上，取单位尺度的
  $W=W_1,\ V=V_1,\ A=\|W\|^2,\ B=\|V\|^2$ 如[对偶稿](dual.md)，则 $AB>1$，且
  $$
    \boxed{\quad
        z_\pm=W/\sqrt A\ \pm V/\sqrt B,\qquad
        \mathfrak h_1[z_\pm]\le\tfrac12\|z_\pm\|^2
                 \quad\text{两号同时} .
       \quad}                                                       \tag{1}
  $$
  两个向量均非零，**彼此正交**。同一族满足 $c_X(Qe^{-tH}U)=2t$ 于所有正热时。还可另取正测度族，使 $W-V/B\ne0$ 也有相同上盖；该族不要求与 (1) 的相同。

这是实际 Hilbert 空间中的读数，不是逃出强副本后的振子。两份同时的 Rayleigh 上盖只说明一个正交对的两个对角值，不能据此宣称整个平面二次型不超过半阶。特别，设 $\Pi_X=\mathbf1_{\mathfrak h_1\le1/2+\epsilon}$，取 $0<1/2+\epsilon<\lambda_*$ 且 $\epsilon>0$，$\lambda_*$ 用弱零严格余量稿。则该投影秩一致有限，且
$$
      \left\|\Pi_X\,\frac{z_\pm}{\|z_\pm\|}\right\|^2
                     \ge \frac{2\epsilon}{1+2\epsilon}             \tag{2}
$$
由非负及谱定理即得。没有从 (2) 推出投影秩至少二。

## 回归

在第一项失败时，迹的尺度谱稿给几乎每条 $X$ 都有 $G_X\equiv0$，于是对偶稿 (3) 交叉项在所有 $s$ 上严格为零。由此
$$
 \begin{aligned}
     (\mathfrak h_s-\tfrac12)[W_s/\sqrt{A_s}\pm V_s/\sqrt{B_s}]
         &=\tfrac12\partial_{\log s}\log(A_s/B_s),\\
     (\mathfrak h_s-\tfrac12)[W_s-V_s/B_s]
         &=\tfrac12\partial_{\log s}(A_s+1/B_s).
 \end{aligned}                                                      \tag{3}
$$
两式在 $A_s B_s=1$ 时都为零，取第一行的减号即可。单位换元使 $(A_s,B_s)$ 为 $(A_1,B_1)$ 在 $X_{1/s}$ 的值。确实 $M$ 换成 $M/s$，长轴换成 $s\Lambda$，点源和对偶常波的因子依次是 $s^{-1/2}$ 及 $s^{1/2}$。

两份标量函数有共同正下盖与有限上盖，沿流光滑，各固定阶导数一致有界，且在固定点集的每点连续。说明后者。用固定非零的外部 $b,k$ 正紧测试把质量窗作用于 $U$ 后嵌入物理空间，可由 $T_{vv}\Omega=b^2 U$ 的真时空涂抹实现，先截到正紧质量即可。由共同真空腿稿及应力谱上盖，这些波随切线强连续，允许撤掉零端与热波在无穷端的截断。作用有界连续长度函数用强预解稿。正指数长度权乘热波用[对偶稿](dual.md)的共同高斯余量。对于 $e^{-Q/2}\zeta$，先以 03 [余弦判据 (3)][neumann]的 $e^{-Q/2} C_p/a_c(p)$ 作强逼近，按有限长度的统一估计和指数尾先截再撤，由 $a_c(p)\asymp1$ 足够。也可直接用全偶首项的伴随，在固定长度上用小质量热波除 $\langle U,e^{-tH}U\rangle$ 逼近。故 (3) 右侧的原函数满足回归稿 (7) 所需的端点条件。时间方向反转只需改原函数的符号。

有 $AB>1$ 的集合具有正测度。否则按伸缩不变性，可数稠密的 $s$ 上同时几乎处处平行，再由连续性推到全部 $s$。按对偶稿末节则 $Z_X=0$ 于正长度，违反自旋稿的 $\int\Re\langle Z,\nu(1)Z\rangle\,dm>0$。现在若第一行在该集合几乎处处严格正，则整份有界轨道导数的负部积分为零，回归稿 (7) 给正部积分亦零，矛盾。故得到 (1)。另一行单独重复此论证即可。全程未对纯剪切常数作无穷中心积分。

[weight]: ../../20261211-conformal-locality/ray/weight.md
[neumann]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md

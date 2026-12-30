# 只固定一层的配分判据

在三维临界自由态取两个独立副本。用[双层估计](bilayer.md)和[单层响应](response.md)的立方盒记号。固定 $W(u)=e^{-|u|^2}$ 和一个实数 $t>0$，不必令 $t$ 趋零。写
$$
 L_R=(R^3/B_R)^{1/4},\quad V_R(u)=L_R\sigma_{\lfloor Ru\rfloor},\quad
 Z(R,S)=E\exp\left(t\int W(u)V_R(u)V'_S(u)\,du\right).
$$
取整逐坐标进行，撇号表示独立副本，包括 $R=S$ 时。这是原模型两层之间按物理体元交集加正键的相对配分函数，固定格距时所有附加键的强度可和。

**定理。** 采用 [t13d 的幂改进](../../20261211-critical-magnetic-path/ATTEMPT.md)、[全尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)，下列命题等价。

1. 方差归一磁场 $X_R$ 沿全部正实半径趋于同一个场律，全部固定混合矩也收敛。
2. 对每个充分大的**固定整数** $n$，数列 $Z(n,kn)$ 在整数 $k\to\infty$ 时有极限。各 $n$ 的极限可不同，速度无需一致。
3. 下列单侧条件成立
   $$
   \limsup_{n\to\infty}\left[ Z(n,n)-\liminf_{k\to\infty} Z(n,kn)\right]\le0,
   \qquad n,k\in\mathbb N.                                        \tag{1}
   $$

在 2 和 3 中，还可把 $n$ 同时限制于整数 $2^j$ 和 $3^j$ 的并集，只需在它们上面检验。这里必须保留对内层 $k$ 的要求。以往的[平滑配分判据][smooth]用小正强度和任意同时趋大的两层，[未平滑的双层计算][raw]指出同一磁切线可能伴随不同的对角集中。下面用先固定一层的弱极限和已知的一批非集中尺度消除这一问题。**尚未证明 2 或 3 的实际收敛条件。**

## 任意固定强度的一致指数矩

先证 $\sup_R Z(R,R)<\infty$，且 $t$ 可任取。单位物理立方内取常权一，覆盖至多边长 $R+2$ 的格盒，逐格剂量至多 $\lambda=t/\sqrt{R^3 B_R}$。指数期望对非负权逐个单调，且由平铺与 GKS 至多为 $\exp(C R^3F(\lambda))$。因 $\lambda u_R=t/\sqrt{w_R}$，$w_R$ 有界时[双层估计](bilayer.md)给一致上界。否则取首个二倍放大 $S\ge R$ 使 $\lambda u_S\ge1$，取 $w_R$ 足够大使得 $\lambda u_R<1$。相邻倍数比较和 $u_S/u_R\gtrsim S/R$ 给 $\lambda u_S\asymp1$，$S/R\lesssim_t\sqrt{w_R}$。用 $B_S-B_R\le C J_R S/R$ 得 $B_S\lesssim_t B_R$，于是
$$
                 R^3F(\lambda)\lesssim_t R^3\lambda^2 B_S\lesssim_t1.
$$
对 $W$ 将各单位立方的上确界以总和归一作 Jensen 权重，每个立方所需的强度至多为一个共同常数。此步处理原带号自旋乘积时，在各立方内保留真实形状，用 GKS 比较相应指数期望。

令 $d\rho=W(u)du$，定义实 Hilbert 空间和向量
$$
 \mathscr H=\bigoplus_{m\ge0}L^2(\rho^{\otimes m}),\qquad
 A_R^{(m)}(u_1,\ldots,u_m)=\sqrt{t^m/m!}\ E\prod_j V_R(u_j).
$$
两副本独立给 $Z(R,S)=\langle A_R,A_S\rangle$。固定网格可直接展开。向量范数一致有界，换成 $2t$ 又给 $m>N$ 的平方范数之和至多 $C_t 2^{-N}$。

## 弱极限不会遗漏任一磁切线

用立方规范 $P_R(u)=\sigma_{\lfloor Ru\rfloor}/\sqrt{v_R}$，于是 $V_R=w_R^{-1/4} P_R$。将 $P_R$ 作为密度，格胞积分与格点窗之差对每个 Schwartz 窗在均方趋零，按单元内导数上界和[二阶半范数](../../20261211-critical-magnetic-path/paper/field.tex)即得。其参考窗标准差一致有正上下界，故有共同矩紧性。

沿任意发散半径列，抽至 $P_R$ 收敛到 $P$、$w_R^{-1/4}\to b\ge0$。则 $A_R$ 有唯一弱极限 $A$，每一阶与光滑紧支乘积测试的配对给出 $bP$ 的该阶磁矩乘 $\sqrt{t^m/m!}$，测试中吸收权 $W$ 即可。这类测试在每一阶稠密。若 $b=0$，只余零阶常数。若 $b>0$，由 Wick 估计给出的矩确定性及参考窗再定标，从 $A$ 可恢复 $X_R$ 在同列的极限。

同一弱极限可由每个固定整数 $n$ 的倍数实现。将 $R$ 改为 $S=n\lfloor R/n\rfloor$ 时 $S/R\to1$。薄壳计数给 $u_S/u_R,B_S/B_R\to1$，因为两类壳质量至多为 $C(1+R-S)R^2v_R$ 和 $C(1+R-S)R^2v_R^2$，而 $B_R\gtrsim R^3v_R^2$。测试窗的连续伸缩给同一 $P$。这一步只主张相同弱极限。

由幂改进 $B_R\gtrsim R^{2\epsilon}$ 和 $B_{2R}-B_R\asymp J_R$，有无穷多个二幂尺度 $w_R\le C$，否则二幂对数增长率趋零。因此至少有一个包含非零二阶的弱极限。

## 选定弱极限

先在全部充分大整数上假设 2。任意两个弱极限 $A,A'$ 都满足 $\langle A_n,A-A'\rangle=0$，因为沿 $kn$ 可分别实现这两个极限。两者都在这些 $A_n$ 张成的闭子空间中，故相等。由上一节此共同极限可恢复全场，得到 1。

假设 3。取整数列使 $\|A_n\|\to M=\limsup_{n\to\infty}\|A_n\|$，再抽 $A_n\rightharpoonup A$。对任意弱极限 $A'$，按 $n$ 固定时的内层下极限，得 $\langle A,A'\rangle\ge M^2$。二者范数都至多 $M$，故相同。

若只检验 $n=2^j,3^j$，在 2 中先对该并集本身的两个弱极限使用同一闭子空间论证。在 3 中只比较该并集的极限，亦可用上段论证。并集内已有非零二阶极限，故两条几何序列上 $X_R$ 趋于同一律 $\mu$。按精确方差归一伸缩，$\mu$ 在倍率二和三下均不变。两个倍率生成的群稠密，伸缩连续且参考窗方差对每个固定倍率严格正，故 $\mu$ 在全部倍率下不变。任意半径除以其下方的二幂，再抽比值极限即可得 1。

## 从唯一性返回强收敛

假设 1。以 $P_R$ 归一的位移核 $G(\lfloor Rz\rfloor)/v_R$ 在立方 $[-1,1]^3$ 上积分趋一，原点附近的质量由 $u_{\delta R}/u_R\lesssim\delta^{1+\eta}$ 控制。这里与实际两个格胞之差的取整至多差一格。核在每个正交八分体内沿坐标绝对值非增，这一格点性质也可直接在关于相邻两格中面的对称自由盒上得到。将镜像自旋对写作半和与半差，给定每对同号或异号后，两种变量各自留在对应子图，非零部分是耦合加倍的自由铁磁场。跨镜面配对自身的键只依赖同异号。故原点与近侧自旋的相关减去与其镜像的相关等于两倍半差相关，非负。平移镜面并耗尽即得。由此在远离坐标面的盒上可抽取几乎处处极限，且相差一格给同一极限。具体地在有理网抽点值，再用两侧网格值夹逼，单调性使上下阶梯积分差按网宽趋零。坐标面是零测集，离原点有共同局部上界。

因而 $P_R$ 的一切极限都是 $\mu$ 的同一正倍数，倍数由位移核的 $[-1,1]^3$ 质量固定。对每个 $s>0$，极限核在 $[-s,s]^3$ 的质量就是 $\lim u_{sR}/u_R$，其连续乘法性给 $s^p$。t13d 的幂下界强制 $p>3/2$。取 $3/2<p'<p$，二幂迭代给 $u_r/u_R\lesssim(r/R)^{p'}$ 于 $1\le r\le R$。因此 $P_R$ 二点密度在任意位移上由 $C(1+|u-v|^{p'-3})$ 上盖，平方局部可积。由上述单调夹逼，$w_R$ 趋于$[-1,1]^3$ 上的极限核平方积分，且 $V_R$ 二点核 $K_R$ 在 $L^2(\rho^{\otimes 2})$ 中强收敛。此处任何进一步子列的核极限都由场协方差决定，故结论沿全列成立。

**二点的强收敛已足够处理高阶尾部。** 取 $L^2(\rho)$ 中有限秩正交投影 $\Pi_j$ 强趋于恒等，写 $Y=\langle V_R,V'_R\rangle$，$Y_j=\langle \Pi_j V_R,\Pi_j V'_R\rangle$。独立性给
$$
 E|Y-Y_j|^2=\|(I-\Pi_j)K_R(I-\Pi_j)\|_{\rm HS}^2 .
$$
故先取 $R\to\infty$ 再取 $j\to\infty$ 时此式趋零。又对每个固定 $m$，$E Y_j^{2m}\le E Y^{2m}$，因为前者为后者对应矩张量正交投影后的范数平方。指数矩界和 Cauchy–Schwarz 给
$$
 \|(I-\Pi_j^{\otimes m}) A_R^{(m)}\|^2
 =\frac{t^m}{m!} E(Y^m-Y_j^m)\le C_{m,t}\|Y-Y_j\|_2.
$$
有限维部分已有弱收敛，故每阶强收敛。结合指数尾得 $A_R$ 强收敛，同时给 2 和 3。此推导不调用旋转不变性或高阶分离点连续性。

[smooth]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/replica-comparison.md
[raw]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/mixed-replica-tilt.md

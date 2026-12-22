# 两星传输的单边原场上盖和原磁根方差恒等式

沿用软星原图 \(H\)、非负分离磁窗 \(X=\sum f_x\sigma_x,Y=\sum k_y\sigma_y\)、\(F=X+Y\)、\(G=\langle XY\rangle_{H,0}\)、\(V=\operatorname{Var}_{\infty,0}F\)，两窗各权和为一。给两星不同剂量时实际传输为
\[
 K(t,s)=\tfrac12\log[Z_H(tf+sk)/Z_H(tf-sk)].
\]
Ding–Song–Sun 的正负场差比较（定理 1.1）给任一固定非负扰动 \(sk\)，背景 \(tf\) 下的两态磁化差不超过零背景时的差。对 \(t\) 微分再积分，翻号对称给出
\[
 K(t,s)\le\min\big\{t\langle X\rangle_{sk},\,s\langle Y\rangle_{tf}\big\}.
\]
由软星四阶不等式，取 \(t=a/\sqrt V\)、\(c=G/V\)，原体四阶缺口满足
\[
 d_\infty(F)\ge{24c\over a^2}
       \left(1-{\langle X\rangle_{tk}\over tG}\right).
\]
同一四阶式也可完全用正场得到。对实际 \(\Gamma(t)\) 作两剂量积分，GHS 给 \(\operatorname{Cov}_{sf+rk}(X,Y)\le\operatorname{Cov}_{rk}(X,Y)\)，故 \(\Gamma(t)\le t\langle X\rangle_{tk}\)，再用原正窗 Lee–Yang 不等式即可。

混合 Stieltjes 谱和倒比加强已在旧库 MR2 及更早 MC3 得出。它将上式方括号加强为 \(tG/\langle X\rangle_{tk}-1\)，本处沿用该结果。[MR2 与 MC3 的原始溯源](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [MC3](https://github.com/TheorySwampland/ising-model/blob/ae0148cf26a9362701715334589999b34846cbd6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch41-mixed-cavity-response.md)

只需一边加实际正场，另一边读取磁化。括号为纯原场跨窗截断协方差相对零场磁腿的平均损失，积分区间是 \(0\le s\le t\)。若某固定剂量、保有磁腿的无界尺度上，磁化低于其零场切线一个固定比例，就给同形体窗非高斯子列。[Ding–Song–Sun](https://arxiv.org/abs/2107.09243)

## 精确保留一枚零场有源根

依 \(f_xk_yG_H(x,y)/G\) 抽端对，再抽一份 \(xy\) 源与一份真空的完整零场根 \(K\)。设 \(Y_{\bar K}=\sum_{y\notin K}k_y\sigma_y\)，删根后仍用原格键、原权重。外场的避鬼根展开逐个根顶点集给出
\[
 {\operatorname{Cov}_{H,sk}(X,Y)\over G}
 =\mathbb E_K\!\left[\left(
 {\langle e^{sY_{\bar K}}\rangle_{H-K,0}\over
  \langle e^{sY}\rangle_{H,0}}\right)^2\right].
\]
根内两色权不变，所有触边空，根外在分子、整图在归一各有两份配分，故平方在根期望内。在零剂量比较 \(s^2\) 系数，得到没有有限剂量余项的式子
\[
 -\kappa_H(X,Y,Y,Y)=2G\,E_K\!
       \left[\operatorname{Var}_{H,0}Y-
                  \operatorname{Var}_{H-K,0}Y_{\bar K}\right].
\]
一般地，对外场 \(sU+tW\) 取混合导数，把右侧的方差换成两个相应窗的二点差，即得 \(-\kappa_H(X,Y,U,W)\)。这是换源四点的另一种读法。与稀少的原壁单触根不同，这里的奇源根本身就按跨窗二点的归一磁权取，任何尺度上都有一份完整概率分布。由逐点负四阶的非负性和增键比较，
\[
 d_\infty(F)\ \ge\
 8\,{G\over V}
 E_K\!\left[{\operatorname{Var}_H Y-\operatorname{Var}_{H-K}Y_{\bar K}
                  +\operatorname{Var}_H X-\operatorname{Var}_{H-K}X_{\bar K}\over V}\right].
\]
互换 \(X,Y\) 不改变根的顶点集分布，因两种端对方向对应同一 \(xy\) 源。如果一侧的平均损失为原窗方差的固定比例，即已足够。

作为有限图校验，钉一枚站 \(z\) 为正。偶矩保持零场值，奇矩插入一个 \(\sigma_z\)。故
\[
-\kappa_H(X_1,X_2,X_3,\sigma_z)
  =2\prod_{j=1}^3\langle X_j\sigma_z\rangle_{H,0}
       -\kappa_{H,z+}(X_1,X_2,X_3)
  \ge 2\prod_{j=1}^3\langle X_j\sigma_z\rangle_{H,0}
\]
对任意非负窗成立，末步是 GHS。就一枚微观站求和所得三磁腿下盖仍可能比宏观四阶所需值小。无界尺度上的平均删根方差损失及单边非线性仍待证明。

## 保留簇饱和的向上比较

记 \(\phi_b\) 为只在 \(Y\) 上施 \(bk\) 时的物理 FK 键律；人工鬼边不用于判断实连通。\(x_C,y_C\) 是任一物理簇承载的两窗质量。给定簇，符号均值为 \(\tanh(b y_C)\)。对每个 \(b\ge t\) 有
\[
 \langle X\rangle_{tk}\le E_{\phi_b}\sum_C x_C\tanh(t y_C).
\]
这是同一有限格的上行场调节。合并两簇后右端的被积函数增加；物理键的条件开启赔率在连两个实簇时为基本赔率乘 \((1+\tanh(b y_C)\tanh(b y_D))/2\)。所以 \(\phi_b\) 随 \(b\) 随机递增，取 \(b=t\) 还原原磁化。即使将 \(b\) 上送至全正块，观测仍用原有限剂量的簇饱和。于是
\[
 tG-\langle X\rangle_{tk}
 \ge E_{\phi_b}\sum_C x_C[t y_C-\tanh(t y_C)]
       -t\left[E_{\phi_b}\sum_C x_Cy_C-G\right].
\]
第一项为端口的有界符号响应，第二项是外场对真实格键重取权引起的跨窗磁质量增量；在 \(b=t\) 时为原律恒等式。单独丢掉第二项不能给下界。目前没有三维临界尺度上这两项净差的严格正比例估计。

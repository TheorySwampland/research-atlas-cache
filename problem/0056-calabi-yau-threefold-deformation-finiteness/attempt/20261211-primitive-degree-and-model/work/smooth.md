# 光滑对象的非零有理 nef 边界

本次结论为：**若题定光滑三维簇 $X$ 满足 $\rho(X)>1$，则存在非零有理 nef 边界类。** 因此[收缩终点](core.md)若本身光滑，必有 Picard 数一。这里尚未将结论推广至所有奇异终点。证明使用[小面积曲线与纤维化](seshadri.md)及[对称微分结式](resultant.md)，可以省去 Smith 定理、有理锥猜想和数值半丰沛性。

## 锥内的比较

先给一个也适用于奇异终点的引理。设 $Z$ 是[终点秩论证](core.md)中的可达终点，每个非零有理 nef Cartier 数值类都 ample。记
$$
 F(D)=D^3,\quad c(D)=c_2(X)\pi^*D
$$
及 $C=\operatorname{Amp}(Z)$。假设 $c\ne0$。由非负性，$c$ 在 $C$ 内恒正。对每个整 ample 类，已知
$$
 1\le F(D),\qquad c(D)\le10 F(D)+36\le46 F(D).              \tag{1}
$$
记 $U\le_C V$ 表示 $V-U$ nef。如果 $U,V$ ample 且 $U\le_C V$，则
$$
 \frac{F(U)}{c(U)}\le\frac{F(V)}{c(V)}.                      \tag{2}
$$
事实上，给定 ample 类 $P$ 及非零 nef 方向 $E$，令 $\tau=\max\{t:P-tE\ {\rm nef}\}$。边界立方为零，于是
$$
 F(P)=\int_0^\tau3(P-tE)^2E\,dt\le3\tau P^2E,\qquad
 c(P)\ge\tau c(E) .
$$
故 $\log(F/c)$ 沿 $E$ 的方向导数非负，积分即得 (2)。

固定 $K>0$，对 $F(H)\le K c(H)$ 的任一 ample 类 $H$ 和 ample 整类 $P$，有
$$
 H^2P\ge\frac{H^3}{3\sqrt{46K}}.                             \tag{3}
$$
用上面的 $\tau$，取 $P$ 作方向、$H$ 作起点，则 $\tau P\le_C H$。由 (1)–(2)，$\tau^2/46\le F(H)/c(H)\le K$。再用 $H^3\le3\tau H^2P$ 即得 (3)。常数没有依赖于两者的方向。

## 有理二维切片

设 $\dim C\ge2$。取包含 ample 整类 $A$ 的有理二维平面。其与 $\overline C$ 相交给出有两个无理端点的尖锥。至少一条边界射线的代表 $B$ 满足 $c(B)>0$，因为 $c(A)>0$。用平面内的整基在射影直线上写这条射线为 $(1,\alpha)$，必要时交换坐标或改变符号。取内侧的连分数收敛分数，得到 ample 整类 $H_i$ 满足
$$
 H_i=T_i B+O(T_i^{-1}),\qquad T_i\longrightarrow\infty .
$$
当边界是重根时也可作同一选择。由于 $B^3=0$，
$$
 d_i=H_i^3=O(T_i),\qquad c(H_i)\sim T_i c(B).
$$
由 (1) 又有 $d_i\gtrsim T_i$，故 $d_i\to\infty$ 且存在固定 $K$ 使 $d_i\le K c(H_i)$。这里的 $K$ 可依赖给定终点和所选平面。没有假设所有可能的切片都属于某个二次域。

## 除子的正性

若 $Z$ 为 $\mathbf Q$-factorial，则任一非零有效 Weil 除子 $P$ 均 ample。确实，沿 $A+tP$，$t\ge0$，一直 big。若它离开 ample 锥，则在首次离开时有 big 的 nef 边界类，与[边界立方为零](core.md#几何准备)矛盾。故 $P$ nef，再由有理性得 ample。

在这种情形还有一个仅依赖 $Z$ 的整正数 $I$，使所有 Weil 除子的 $I$ 倍均 Cartier。事实上，光滑 $X$ 的 Picard 群有限生成，因为 $H^1(\mathcal O_X)=0$。Weil 除子推前给 $\operatorname{Pic}(X)\twoheadrightarrow\operatorname{Cl}(Z)$，逐素除子取严格变换可见满射。故 $\operatorname{Cl}(Z)/\operatorname{Pic}(Z)$ 有限生成且挠。于是由 (3)
$$
 \min_{P\ \text{素 Weil 除子}} H_i^2P\ge
 \frac{d_i}{3I\sqrt{46K}} .                                 \tag{4}
$$
若终点非 $\mathbf Q$-factorial，上面不能把素 Weil 除子代入 (3)。

## 光滑情形的矛盾

反设题定光滑 $X$ 的 Picard 数大于一，且无非零有理 nef 边界类，取 $Z=X$。若 $c=0$，由[零泛函分类](core.md#结论)光滑情形有有理多面 nef 锥，矛盾。故 $c\ne0$。上面的 $H_i$ 满足 (4)，可取 $I=1$。又 $X$ 不可能有椭圆纤维化，否则底的 ample 整类拉回就是非零有理 nef 边界类。由[结式估计 (8)](resultant.md#秩一及更一般的应用)
$$
 c(H_i)=O(d_i^{1/3}),
$$
与 $d_i\le K c(H_i)$、$d_i\to\infty$ 矛盾。

因此每个秩至少二的光滑对象都有非零有理 nef 边界类。若其立方正，由基点自由定理得实际双有理收缩。若立方为零，采用 [OpenAI 数值半丰沛性论文](../source.md#外部覆盖)时得到实际纤维化。该论文的依赖只用于从一般有理非 big 类到态射的这一步。对原题而言，实际双有理收缩的终点即使秩低，仍须选择统一小的 ample Cartier 类。

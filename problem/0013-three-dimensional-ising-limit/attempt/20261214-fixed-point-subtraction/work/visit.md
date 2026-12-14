# 双访问的平方余量与修正泡

这里讨论任意有限零场铁磁 Ising 图，重边可以合并，自环删去。$G$ 为二点，$J=-\kappa_4/2$。不要求平移不变，直到第 3 节才取环面或自由无限极限。用 [Huang][paper] 式 (7)–(10)、(14)。本页的修正量为
$$
                    B_*=\sum_x\left(\frac{G(0,x)}{1+G(0,x)}\right)^2 .
$$
在原文定理 1.1 的范围中得到
$$
 \boxed{\qquad D_4=-\sum_{a,b,c}\kappa_4(0,a,b,c)
       \ \ge\ \frac{3-\sqrt3}{4}\,\frac{\chi^4}{B_*} .\qquad}        \tag{1}
$$
$B_*<B$，特别是原点一项从一变成四分之一。此改进依赖 Huang 的定总流引理。若只用[本地三个有限图引理](bubble.md)，常数换成 $1/9$。对三维临界大尺度，这个分母改进不改变发散首项。

## 1　给定另一站还在

取任意实系数 $f$，令 $y=Gf$，$g=G(i,l)$。用原文的双电流记法写
$$
 L_f(i,l)=\sum_{a,b} f_a f_b G(a,b)
                    \mathbb P^{ab,0}\{i,l\in C_{ab}\}.
$$
权为零时整个项按零计。两份无源电流中删去 $l$ 所在簇，余图二点写 $G'$，删去的行列补零，$\Delta_l G=G-G'$。一访、二访和先删 $l$ 再访 $i$ 分别给出
$$
 \begin{aligned}
  \mathbb E\,\Delta_l G&=G_{\cdot l}G_{l\cdot},\\
  L_f(i,l)&=y_i^2-\mathbb E[(G'f)_i^2]
          =2g y_i y_l-\mathbb E[((\Delta_l G)f)_i^2].
 \end{aligned}                                                       \tag{2}
$$
这是 [v3 式 (7)][v3] 或 Huang 式 (42) 之前的恒等式，保留实系数。$A=\{i\notin C_l\}$ 的概率为 $1-g^2$，$(G'f)_i$ 在 $A^c$ 为零。当 $g<1$，给定 $A$ 的均值为 $(y_i-g y_l)/(1-g^2)$。对平方作条件分解得到
$$
 \begin{aligned}
 L_f(i,l)&=\frac{2g}{1+g}\,y_i y_l
       -\frac{g^2}{1-g^2}(y_i-y_l)^2\\
 &\hspace{10mm}-(1-g^2)\operatorname{Var}\big((G'f)_i\mid A\big).     \tag{3}
 \end{aligned}
$$
若 $g=1$，在有限耦合下即 $i=l$，此时 $L_f(i,i)=y_i^2$。特别是对 $f\ge0$，
$$
                     0\le L_f(i,l)\le\frac{2g}{1+g}y_i y_l .         \tag{4}
$$
(3) 的二次型上界对有号 $f$ 仍成立。此时左边可以有负值，故不能直接平方。

再在 $ab,0$ 法中删去 $C_{ab}$，记 $d_{il}=G(i,l)-G_{D\setminus C_{ab}}(i,l)$。比较 Huang 式 (9)、(10) 与 (2) 得
$$
 \begin{aligned}
 J(i,l,a,b)&=G(a,b)\mathbb E^{ab,0} d_{il},\\
 \mathbb E[(\Delta_l G)_{ia}(\Delta_l G)_{ib}]
      &=G(a,b)\mathbb E^{ab,0} d_{il}^2.
 \end{aligned}                                                       \tag{5}
$$
只对单个 $a,b$ 使用 Jensen 及 $0\le d_{il}\le g$，便有
$$
 \frac{J(i,l,a,b)^2}{G(a,b)}
 \le\mathbb E[(\Delta_l G)_{ia}(\Delta_l G)_{ib}]
 \le g J(i,l,a,b).                                                    \tag{6}
$$
$0/0$ 按零计。两侧在这里均是逐项比较。不能据此把两侧当成矩阵序。

## 2　先留下双访问，再对观测权求和

取 $f\ge0$。Huang 式 (14) 在固定带标号总电流上对任意实观测权 $b_z$ 成立。以 $\kappa_b=(1+1/\sqrt3)/3$ 记其常数。按原文第 4 节对总电流及四端点开方求和，用 Cauchy–Schwarz，而在最后保留两份双访问，就得
$$
  \left(\sum_z b_z y_z^4\right)^2
  \le 3\kappa_b J(f,f,f,f)\sum_{z,w} b_z b_w L_f(z,w)^2 .              \tag{7}
$$
说明三处细节。

* 在每个总流，右侧取开方的二次型为三种配对下共同访问加权数的平方和，允许 $b$ 变号。左侧先取绝对值求和。
* 放开总流后，一对有源及无源与另一对独立。四个端点都用 $f$，故三种配对各得同一份 $L_f(z,w)^2$。端点和总流的 Cauchy–Schwarz 权都非负。
* 对每个端点另接一片叶，把源放在叶上，观测留在旧图。带源叶边的奇数权与无源叶边的偶数权之比为该边耦合的双曲正切。旧图所见的源移到各自父站，叶边不会合并两个旧簇。故单份双访问恰乘该对端点的两个正切因子，包括父站相同的情形。消去全部因子即允许重复标记或观测与标记重合。

以下才限制 $b\ge0$。将 (4) 放入 (7)，
$$
  \left(\sum_z b_z y_z^4\right)^2\le
  12\kappa_b J(f,f,f,f)\sum_{z,w} b_z b_w y_z^2y_w^2
                  \left(\frac{G(z,w)}{1+G(z,w)}\right)^2.            \tag{8}
$$
用[本地证明 (3)](bubble.md)同样保留双访问，得到非负 $b$ 的 (7)、(8)，其中 $\kappa_b$ 换为 $3/2$。这里只需对非负端点先取开方相加，双访问按每个配对分别因子化。

## 3　体积平均与临界量级

对任意维的平移不变铁磁模型，在有限环面直接取 $f=b=1$。在自由无限格先用 (8) 通过固定有限支撑的耗尽，再取 $f=b=1_V$，$V$ 为渐大的立方盒。若 $\chi<\infty$，每点 $y_z\le\chi$，去掉固定宽边层再令宽度增大，得到 $|V|^{-1}\sum_{z\in V}y_z^4\to\chi^4$。由 $J\ge0$ 有 $2J(f,f,f,f)\le |V|D_4$。右侧最后的双和至多 $|V|\chi^4 B_*$。除以 $|V|^2$，得到 (1)，其中 $1/(6\kappa_b)=(3-\sqrt3)/4$。环面只用平移不变性，同一计算没有边层。若所有耦合均零，则 (1) 为 $2\ge3-\sqrt3$，对角项保留正确。

回到题定三维临界自由态。用[严格滑动幂 (1)][slide]，$G(x)\lesssim (1+|x|)^{-2\alpha}$，$\alpha>1/2$，故
$$
   0\le B_R-B_{*,R}\le 2\sum_{x\in Q_R}G(x)^3=O(1).
$$
但 $B_R\gtrsim R^3 q(R)^2\gtrsim R^{3-4\gamma}$，$\gamma<3/4$。所以 (4) 这一层截去的泡修正在大尺度相对趋零。不能由此忽略 (3) 的条件方差。平方项在真临界窗口能留下首阶费用。

[paper]: https://hexagonmath.org/2612.01421v1
[v3]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L382-L410
[slide]: ../../20261211-conformal-locality/field/base.md

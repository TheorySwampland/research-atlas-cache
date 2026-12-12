# 单尺度的四维下降公式

**改进。** 在[平直尖端圆帽](omega.md)上可以把题目中的全纯真空模写成一个四维光滑测试的响应。只取一个大长度 $L$。既不先把观测点固定、关源面送到无穷，也不把算符乘积的奇异分布限制到一张低维切面。该公式及其[低能比较](one-scale.md)取代[有限阶检验](scale.md)中对相隔双尺度余项和紧支撑原像的要求。

## 三个平移原像

记 $D=\mathcal Q_u=\mathfrak q+u\mathfrak s$，$M=h_2-h_3-2r$，故 $D^2=uM$。对局域算符作用时一律用超括号。沿[平直开管](omega.md)的四个方向使用平移不变标架。除 $P_z$ 外，三个平移全有**全局**原像，
$$
\begin{array}{c|ccc}
a&\bar z&+&-\\ \hline
G_a&Q_{\mathbf4,4}&Q_{\mathbf4,1}&Q_{\mathbf3,2}\\
P_a=\{D,G_a\}&P_{34}+uR^-&P_{31}&P_{42}\\
[M,G_a]&0&G_+&-G_-
\end{array} \tag{1}
$$
这里 $+$、$-$ 为 $x^3,x^4$ 平面的复基。复平移的非零归一化常数同时吸收到坐标与 $G$。$G$ 的相互反对易全零，全部与平移通勤。式 (1) 在平直管内由 [BRvR 附录 A](https://arxiv.org/html/1404.1079v2#A1) 的振子和[号数对照](omega.md)直接核对。特别是
$$
[D,P_a]=u[M,G_a].
$$
这一步不可漏掉。$G_+,G_-$ 不各自保持 $M=0$。

全局性还须核实后两个常旋量。在[刚性解 (3)](omega.md) 中取 $\varepsilon=b_s\epsilon'_s,\eta=0$，其中
$$
\Gamma_{56}\epsilon'_s=is\epsilon'_s,\quad
\Gamma_{12}\epsilon'_s=-i\epsilon'_s,\quad
\Gamma_{34}\epsilon'_s=is\epsilon'_s .
$$
$L$ 和 $U$ 杀掉 $b_s$，第一变分立即成立。第二变分中的基本曲率和 $D_0$ 仍相消。其余含 $\gamma\epsilon'_s$ 或 $\gamma\Gamma_5\epsilon'_s$，都为零。$s=-,+$ 分别给 $G_+,G_-$。$G_{\bar z}$ 在前文已验证。由刚性闭合及平直管上的值即得全局 (1)。在本背景上 $\widehat P_{\bar z}=P_{34}+u R^-$ 是平移标架里的普通平移，$\mathfrak q$ 的两个分量各自仍有其全局特殊项。原题固定的第一超荷由此直接保留。

## 等变下降

写 $t^+,t^-$ 为上述两个方向的坐标，$v=t^+\partial_+-t^-\partial_-$，即绕 $x^3,x^4$ 的复化旋转。用 $T(x)$ 表示从原点到 $x=(z,\bar z,t^+,t^-)$ 的四维平移。$a$ 可为固定总 R 权的形式插入，$Ma=0$。定义
$$
a^{(k)}(x)=\frac1{k!}
\sum_{i_1,\ldots,i_k} (T(x)G_{i_1}\cdots G_{i_k}a)
  \,dx^{i_1}\wedge\cdots\wedge dx^{i_k},\qquad 0\le k\le3 ,
$$
其中 $i$ 只取 $\bar z,+,-$。令 $b$ 闭且 $Mb=0$，$h>0$ 为二者相同的 $H$ 权。取
$$
\alpha=z^{2h-1} dz,\qquad
\Omega_{k+1}(a,b)=a^{(k)}(x)\wedge\alpha\, b(0).
$$
$2h-1$ 为非负整数。算符微分只作用于系数，外微分与它通勤。离开碰撞点直接得到
$$
D\Omega_{k+1}(a,b)=d\Omega_k(a,b)+u\,\iota_v\Omega_{k+2}(a,b)
+(-1)^k\Omega_{k+1}(Da,b).
\tag{2}
$$
越界的形式为零。证明是将 $D$ 移过 $T(x)$ 时得到 $u v^i G_i$，再移过各 $G_i$ 时得到三个方向的平移。$dz$ 已被 $\alpha$ 占用，故缺少的 $P_z$ 项无影响。对 $a$ 闭，$(2)$ 的最后一项为零。尤其 $d\Omega_3=D\Omega_4$。

## 从小圆到小三球

取四维切向球面 $S^3_r$，与 $t=0$ 平面的交为圆 $S^1_r$。$r$ 取充分小，使球落在完全平直的开集内。球面去掉这个圆，写 $\beta=d\varphi/v^\varphi$，$\varphi$ 为 $t$ 平面的方位角。$d\beta=0,\ \iota_v\beta=1$。于是对 $a$ 闭，
$$
u\Omega_3=D(\beta\wedge\Omega_2)+d(\beta\wedge\Omega_1)
\quad\text{在 }S^3_r\setminus S^1_r .
$$
这用到三维上 $\beta\wedge\iota_v\Omega_3=\Omega_3$。在离开固定圆距离 $\delta$ 的地方截开，再令 $\delta\downarrow0$。$\beta$ 的 $1/\delta$ 型奇性局部可积。边界积分给 $\int_{\rm fiber}\beta$ 乘固定圆积分，定向决定一个不为零的常数 $\kappa$。具体若 $t^+\propto x^3+i x^4$，$v=-i\partial_\varphi$，取 $dx^1dx^2dx^3dx^4$ 的边界定向，$\kappa=-(2\pi i)^2$，其中已计入 $C_r$ 的 $1/(2\pi i)$。故有
$$
u\int_{S^3_r}\Omega_3=\kappa C_r(a,b)+D Z_r .
\tag{3}
$$
$Z_r$ 支撑固定，$C_r$ 是[物理真空模](contour.md)。(3) 不曾除以 $u$。若 $u^0$ 处有非平凡配对，(3) 本身就给出相应的恰当性约束。

## 用一个光滑测试函数

取 $\chi$ 为光滑径向实函数，在单位球等于一、二倍球外等于零，$\chi_L(x)=\chi(x/L)$。在 $\{|x|>r\}$ 作 Stokes。结合 (3) 得
$$
\kappa C_r(a,b)=
-u\int d\chi_L\wedge\Omega_3(a,b)
-uD\!\int_{|x|>r}\chi_L\Omega_4(a,b)+D Z_{\rm in}.
\tag{4}
$$
$Z_{\rm in}$ 支撑固定。可对 $r$ 作小范围平滑平均。第二项的内截断也可换成对角线上的分布延拓。差为 $D$ 作用于紧支撑插入，形式和总 R 权如下节所记。第一项只有相隔点。第二项应先延拓**原像** $\Omega_4$，再作用 $D$。不能把 $D\Omega_4$ 作为新偶分布自行加上任意单位接触项。

式 (4) 可在仅包含半径 $3L$ 内源的局域 Ward 中使用。为固定规范，可以用大球上恒等于刚性解、在更远处平滑关闭的外源，在 $u=0$ 的物理真空求有限阶导数。对包围半径 $2L$ 的插入，$D$ 由支撑在 $2L<|x|_{\rm full}<3L$ 的光滑超流通量表示，其中 $|x|_{\rm full}$ 还包括法向距离。不存在内外插入碰撞。这里用流的局域 Ward，不把该截断背景当成全局保超真空。

## 荷和关键的接触项

令 $p=\lfloor h\rfloor$，取 $a=u^{p-R_a}a_0,\ b=u^{p-R_b}b_0$，$a_0,b_0$ 是物理齐次代表，横向荷相反。两者总 R 权均为 $p$，$H=h$，$F,A$ 的和为零。真空模在小球中为
$$
C_r(a,b)=u^{2p}G_h(a_0,b_0)1+D Z_0 ,
$$
见[小球步骤及非退化性](contour.md)。只需 $N=2p$ 阶。$Z_0$ 可取球内有余量的径向态。也可避开原像的 OPE 收敛问题，直接对小球外任意测试使用该等式。

三个 $G$ 全都降低 R 半级，$G_{\bar z}$ 降 $H$ 一，另两者保持 $H$。$z^{2h-1}dz$ 及其余微分补偿角权，故所有积分输出 $H=0$，$M=0$。如有必要先对旋转作投影。$\int\chi_L\Omega_4$ 是奇插入，总 R 权 $2p-3/2$；乘 $u$ 后与 $Z_{\rm in},Z_0$ 同为 $2p-1/2$。在 $x=0$ 附近 $\chi_L$ 恒为一，不会有正次的 $L$ 来自测试函数。对角线上的任意局域改变都是**奇、$H=0$** 的紧支撑插入或其导数。由[标度间隙 (2)](scale.md)及通量估计，此类插入经 $D$ 后不能给出所测的零次真空系数。这个降幂是下面能够只用一套尺度的关键。

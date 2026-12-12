# 任意共线幂的两个最高长度

这里把 [第一幂的比较](second.md) 推到任意共线幂、任意圈次和全部对数次数。结论是一个**条件定理**，只比较两个长度。其证明比较两个独立的谱量，并给出两端限制到边界后的一阶与二阶全部末槽。二阶中第一幂没有看到的部分只有一个函数，其系数在第二幂出现。这使得不必在形状因子侧预设双末槽禁对或任意相邻槽条件。

## 结论与前提

记 $n=2L,\ L\ge2$。固定 $u$，取 $[v^N]$，保留 $L_v=\log v$，$N$ 为任意正整数。沿用 [第一幂稿](second.md) 的记号和物理前提。令 $\mathcal R$ 表示反序后的振幅限制余项的最大符号，以下按单位切向提升，所取长度不会用到更低权的定值。形状因子一端一直使用独立的 $R_3$。

1. 对 $N=1,2$，在第一幂稿的条件外，加入 [一个小片对](pair.md)、[荷二胶子](fusion.md) 和 [四个大粒子](four.md) 的输入。假设所列扭度四成分用尽了此阶的两个最高长度。两端在交换 $u,w$ 下对称。则 $[v^N]R_3^{(L)}$ 与 $[v^N]\mathcal R^{(L)}$ 的长度 $n-1,n-2$ 都相同。这一步不用整个 $R_3$ 属于六线纯函数空间。
2. 再要求 $R_3^{(L)}$ 有纯六线表示，最大符号末槽只用 $d_i=(1-i)/i$，且没有权一次常数乘低一权项的污染。则上述两个长度对**一切 $N\ge1$** 都相同。更强地，任意固定一个或两个末槽后，在 $v=0$ 取剩余部分的零幂张量，结果都相同。
3. 采用题面相同的一圈 BDS-like 转换后也有第二条。理由是边界零幂和这两阶末槽对 shuffle 乘法封闭，且两个一圈转换张量已知互为反序。高圈 cusp 常数不进入最大张量。由置换对称性，各边均可使用。

第一条的直接物理比较限制在余项。第二和第三条是关于纯最高张量的新约束，不能反过来把它们的纯度和末槽前提当作已经证明。也不把固定长度等式当作整条共线展开相等。

## 从振幅读出目标

置 $b=1-u,\ A=b/u,\ X=\log A,\ D=A\partial_A,\ U=\log u,\ B=\log b,\ C=B+U$，

$$
H=2+J=1/(ub),\quad J=A+A^{-1},\quad \delta=u-b,
\qquad h_N=b^{-N}+(-1)^{N-1}u^{-N}.
$$

$h_1=H,\ h_2=\delta H^2$，这里的 $h_N$ 是有理系数，不是第一幂稿 (2) 的整个表达式。取 $q=g^2$，用该稿的 $\tau$，令 $Y=\tau+qC$，记 $\tau_C,\tau_X$ 为在 $C,X$ 基上最右删字，$\tau_L=\partial_{L_v}\tau$。下文所有 $D_{ij},E_{ij}$ 都是第一幂稿 (6)–(8) 的**反序值**，即 $\mathcal R$ 固定最后一字 $d_i$、倒数第二字 $d_j$ 或 $a_j$ 后的普通边界张量，$a_i=i/(jk)$。特别地

$$
\begin{aligned}
D_{vu}&=-2qL_v(Y-qX),&
D_{vw}&=-2qL_v(Y+qX),\\
D_{uw}&=-Y^2+q^2X^2,&
D_{ww}&=-\tau_X+D_{uw}+\tau_C+D_{vw}+\tau_L,\\
D_{vv}&=2\tau_L+2\tau_C+D_{vu}+D_{vw},&
E_v&=E_{vu}-E_{vw}=D_{vu}-D_{vw},\\
E_w&=E_{wu}+E_{wv}=-2\tau_C-D_{vw}-\tau_L .
\end{aligned}
\tag{1}
$$

$D$ 作独立算子时不带双下标。普通乘法表示 shuffle。取长度 $n-j$ 时的级数表示按 $q^L$ 取对应长度的分量。

按 $a_u,a_v,a_w,d_u,d_v,d_w$ 排列，$v\partial_v\log$ 的零幂和第 $N$ 幂为

$$
\eta=(-1,1,-1,0,-1,0),\qquad
r_N=(b^{-N},b^{-N},-b^{-N},0,-1,h_N).
$$

以 $\Phi$ 表示取零幂保留法向对数。记 $F_i,F_{ij}$ 分别为从最右依次固定一、二字。直接对纯张量求导后用 $(N+\partial_{L_v})^{-1}$，可得两个最高长度

$$
\begin{aligned}
f_{N,1}&=\frac1N\sum_i r_{N,i}\Phi F_i,\\
f_{N,2}&=\frac1N\left(
-\partial_{L_v}f_{N,1}
+\sum_{ij}\left[\frac{\eta_i r_{N,j}}N+
\sum_{k=1}^{N-1}\frac{r_{N-k,i}r_{k,j}}k\right]\Phi F_{ij}
\right).
\end{aligned}
\tag{2}
$$

这是因为任何非零幂至少要降一长，故当一个槽已读出而仍需正幂时，剩余部分只用它的第一层。普通边界取无权一常数的纯代表。对 $\mathcal R$，$\Phi F_{d_u}=\Phi F_{d_w}=\tau,\ \Phi F_{d_v}=0$。由 (1)–(2)，第二幂的目标为

$$
\begin{aligned}
c_1&=\tfrac12 h_2\tau,\\
c_2&=\tfrac14(-h_2\tau_L+D_{vv}-h_2D_{vw}-b^{-2}E_v)\\
 &\hspace{8mm}+\tfrac12(D_{vv}-2H D_{vw}+H^2D_{ww}-b^{-1}E_v+H b^{-1}E_w).
\end{aligned}
\tag{3}
$$

至此只用了振幅的物理圈、边界词和普通 Steinmann。没有用三点的第二幂拟合 (1)。

## 独立计算三点的扭度四

令 $Q=e^{-2\tau_{\rm OPE}}$。在转回固定 $u$ 的展开之前，$A$ 暂为 $e^{2\sigma}$，$L_v$ 暂为 $\log Q$。写三点的谱和为

$$
\mathcal W_3=1+Q B_1(A,\log Q)+Q^2 B_2(A,\log Q)+O(Q^3).
$$

本节先在每圈所取两个长度上模去如下形式的有限项，末节再确定它们，

$$
\mathcal P_2=\left\{\sum_{\nu=-2}^2 A^\nu p_\nu(X,L_v)
\ \middle|\ p_\nu\text{ 为普通多项式}\right\}.
\tag{4}
$$

特别要保留任何此类项与其它非多项式相乘的影响。

### 一个公共导数核

沿用 [第一幂稿的 (12)–(15)](second.md)，坐标积分变量 $x\in(0,1)$，双腿源为 $G$。记 $\Delta=(x+A)(x+A^{-1})$，依次写三种裸核、带额外 $((r-s)^2+9)^{-1}$ 的裸标量核及移位 $j=3$ 的核，

$$
\begin{aligned}
\Delta R_\phi&=-4x+2x^2,&
\Delta R_\psi&=2(x+x^{-1}),&
\Delta R_F&=-(x^2+x^{-2}),\\
\Delta R_{\phi9}&=-x/2+2x^2/5-x^3/10,&
\Delta R_{I_3}&=4(x^3+x^{-3}).
\end{aligned}
$$

例如额外标量核由 $-12/\prod_{j=1}^3(d^2+j^2)$ 作部分分式，各简单 Green 核给 $x^j/(j\Delta)$。定义

$$
P=-\tfrac52 R_{\phi9}-\tfrac5{16}R_\psi-\tfrac12 R_F-\tfrac1{32}R_{I_3},
\qquad I=q\,\operatorname{FP}\int_0^1 P G\,dx .
$$

[四大粒子界](four.md) 排除了另六类在本节长度的贡献。三个附着通道由 [小片式 (4)–(6)](pair.md) 处理。荷二给 $(-D^2/32+qX D/8)$ 作用于 $I_3$ 的直线表示，见 [移位推导](fusion.md)。标量与两个局域通道的常数项都为 $-1/2$，一次项都为 $-D$，二次项之和正由 $P$ 给出。故在两个长度模 (4) 有

$$
B_2\equiv(-\tfrac12-D+2qX) B_1+(D^2-4qX D)I .
\tag{5}
$$

从直线换为坐标有限部时，$j=1,2$ 如第一幂稿。$j=3$ 时两腿热极点在过线或碰撞后位于 $0,\pm i$，故只有 $1,A^{\pm2}$ 乘普通对数。一个具体取法是先在 $|\Re j|<1$ 做双腿变换，用端点幂对数展开亚纯续到整数后取常数项。谱面穿过的极点必须从 $r=\pm i(k+\tfrac12-j/2)$，$k\ge0$ 来，因固定阶源极点也在同一热格。重合极点只多取有限阶导数。这说明 (4) 已包括所有这样的差。$D$ 与 $X$ 左乘保持 (4)。

### 分部积分

与第一幂稿记号一致，$K(x)=1/x-1/(x+A)-1/(x+1/A)$。以下是比只取最高长度所需更细的有理分解，

$$
\begin{aligned}
P&=fK+\partial_x R,\qquad f=-H^2/8,\\
R&=\frac{x^2+x^{-2}}{16}-\frac{J+4}{8}(x+x^{-1}),\\
R(1)&=-\frac{2J+7}{8},\qquad
R(-A)=R(-1/A)=\frac{3J^2+8J-2}{16}.
\end{aligned}
\tag{6}
$$

记 $\mathcal Z=2q L_v-\partial_{L_v}$。由第一幂稿 (12)–(14)，

$$
q\operatorname{FP}\int_0^1 KG\,dx\equiv Y,\qquad
q G(1)=\partial_C Y,\qquad
\partial_x G=V_*/x+K\mathcal Z G .
$$

这里 $V_*$ 与 $\mathcal Z G$ 的长度均比 $G$ 少一。$R/x$ 无简单留数，$[R-R(-A)]K$ 也无简单留数。后者在零点用 $K=1/x-J+(J^2-2)x+\cdots$ 直接验证。因此分部积分时 $V_*$ 无增一长的项，$\mathcal Z G$ 只需留 $R(-A)K$。下端的 $G$ 的正幂系数至少降一长，$R$ 没有常数项。上端保留 $qR(1)G(1)$。以 $\langle1\rangle,\langle2\rangle$ 表示两个长度，得到

$$
\begin{array}{ll}
B_1^{\langle1\rangle}\equiv HY,&
B_1^{\langle2\rangle}\equiv W=2Y_C+J\mathcal ZY,\\[2mm]
I^{\langle1\rangle}\equiv fY,&
I^{\langle2\rangle}\equiv V=-\dfrac{2J+7}{8}Y_C-
             \dfrac{3J^2+8J-2}{16}\mathcal ZY .
\end{array}
\tag{7}
$$

$Y$ 先由双腿完成 $q\mathcal C(P_{\rm word})/2$ 得到，最后才按第一幂稿 (11) 与振幅谱认同。上面 $P_{\rm word}$ 是该稿的词原函数，和 (6) 的有理函数分开。

### 变量与取对数

固定 $u$ 时，$Q=v/(1-v)$，$e^{2\sigma}=b/u-Q$，$\log Q=L_v-\log(1-v)$。所以

$$
[v^2]\log\mathcal W_3=
B_2+(1-A^{-1}D+\partial_{L_v})B_1-\tfrac12 B_1^2 .
\tag{8}
$$

右边回到 $A=b/u$。对 $L\ge2$，尖点乘一圈的框架项只到长度 $n-3$。平方项必须用含处方项的一圈。由 [FFOPE II 的一圈公式](https://arxiv.org/abs/2105.13367v2) 或 [框架转换](soft.md) 得

$$
[q] B_1=2[1+U/A+(A+2)B],\qquad
B_1^{\langle1\rangle}=HY+q(2+DH)X .
\tag{9}
$$

后一式为实际值，用了第一幂定理。其余只要线性项模 (4)，因为 $B_1$ 的接触项仅有 $\nu=0,\pm1$，乘 $A^{-1}$ 后仍属 (4)。

### 两端比较

以下在 (7) 的 $W,V$ 中直接以 $\tau_C$ 代 $Y_C$，单纯的一圈常数在 $q^{L\ge2}$ 不参与这两个项的计算。设 $M=\tau_X+\delta\tau_C$。取有理系数的导数时用撇号，即 $H'=A-A^{-1},\,H''=J,\,\delta'=-2/H$。对纯函数作一次 $D$ 得 $M$ 加一圈项。作**两次** $D$ 时在只降一层中还必须留 $\delta'\tau_C$。第二次求导可以打在第一次产生的有理系数上。由 (5)–(9)，最高层为

$$
[H/2-(1+A^{-1})H'+f'']\tau=h_2\tau/2 .
$$

下一层为

$$
\begin{aligned}
b_2={}&\tfrac12 W-(1+A^{-1})(W'+H M)
+H(\tau_L+2q XY)\\
&+V''+2 f'M+f\delta'\tau_C-4q X f'Y
-\tfrac12\big(HY+q(2+H')X\big)^2.
\end{aligned}
\tag{10}
$$

$W',V''$ 在此仅对有理系数求导。$q X$ 乘法提高一个变量长度，故作用于前一圈的第一层，不能作用于本圈的第二层。代入 (1)、(3) 作代数整理得

$$
\begin{aligned}
b_2-c_2=\frac{q^2X}{2A^2}\Big[
  &(A+1)(3A+1)(A^2+1)L_v\\
  &-2(A^4+4A^3+4A^2+1)X
\Big]\in\mathcal P_2 .
\end{aligned}
\tag{11}
$$

这也按形式变量给出检查，不需假设 $\tau$ 具体是哪些词。尤其 (11) 中没有 $\tau_C$，这用到了 $f\delta'\tau_C=H\tau_C/4$。若漏掉，连两圈的最高对数也不一致。

## 恢复处方项

证明两层均无差。可以先排除 (4) 中超过 $n-1$ 的层。每圈多项式次数有限，取最高次，由 [软角定理](soft.md) 的 $u^{-2},u^{-1}$ 消去 $\nu=2,1$，由交换后的两个负幂消去 $\nu=-2,-1$，再由零幂消去 $\nu=0$。更短 MPL 的端点对数次数不升高。这一步可从最高次数向下重复。对 $n-1$ 长度，(3) 中 $\tau$ 的零幂同长度对数在两端都为零，已经由第一幂稿的单字母商算出，故同样无差。

说明 $n-2$ 长度的端点检查。以 $\Psi$ 表示 $u=0$ 零幂在相应最高长度上的映射，$a=\log u$，$Z=\Psi(\tau^B)$，右上标为在 $U,B$ 基删去最后一字。则

$$
\Psi\tau=\Psi\tau_L=\Psi(\tau^U)=0,\qquad
\Psi\tau_X=\Psi\tau_C=Z/2 .
$$

在 $c_2$ 中仅对词作用 $\Psi$，保留有理系数。由 (1)，$D_{vw},D_{uw},D_{ww}$ 都给零，$D_{vv}$ 给 $Z-4q^2 L_v a$，$E_v$ 给 $-4q^2 L_v a$，$E_w$ 给 $-Z$。因此得到

$$
\frac34 Z-\frac{H}{2b}Z
+q^2 L_v a\,(b^{-2}+2b^{-1}-3).
$$

其所有非正 $u$ 幂为 $-Z/(2u)-Z/4$。还要计入 $c_1$ 的正幂降长。由 $d\tau=\tau^U d\log u+\tau^B d\log b$ 的固定 $L_v$ 部分，$[u^j]\tau$ 的只降一长项为 $-Z/j$，$j>0$。因此 $c_1=(b^{-2}-u^{-2})\tau/2$ 在所需长度的非正幂恰为 $Z/(2u)+Z/4$，总和为零。更短项在端点不能补这些次数。

物理三点端的真实 $[v^2]R_3$ 在该角没有任何非正的 $u$ 幂。于是两层之差在 $u=0$ 的最高对数逐次迫使 (4) 的 $\nu=2,1,0$ 系数为零。交换 $u,w$ 要注意，固定 $w$ 与固定 $u$ 的 $v^2$ 项还相差第一幂的一次切向微分。但两端第一幂之差已至多长 $n-3$，求导不会增加长度，且零幂两端为零。所以对**差**可直接用 $A\mapsto A^{-1}$。第二端的两个负幂又迫使 $\nu=-2,-1$ 为零。这完成了余项的第二幂证明。

## 推到一切共线幂

现在才使用三点端的完整纯六线和末槽假设。取两端最大张量之差 $F$，$\Phi F=0$。沿 (5) 型边界

$$
\Phi(d_u,d_v,d_w)=(X,-L_v,-X),\quad
\Phi(a_u,a_v,a_w)=(-X-L_v,L_v-C,X-L_v).
$$

因最后一字只用 $d$，零幂为零迫使 $\Phi F_{d_v}=0,\ \Phi F_{d_u}=\Phi F_{d_w}$。再用第一幂第一层，得三个全部为零。

以下记 $D_{ij},E_{ij}$ 为**差**的相应末槽零幂。末对 $D_{ij}=D_{ji}$，因为 $i=1,j=1$ 两条补量直线在一般第三坐标为 $-1$ 的点横截，两个赋值分别只读 $d_i,d_j$。还有 $E_{ii}=0$，由 [首对稿末节](steinmann.md) 的无穷远横截应用于反序。故第一幂稿 (7) 中的边界代数可逐字使用，取 $T=0$。没有在差上用 Steinmann。第一幂第二层为零即

$$
D_{vv}-\frac{D_{vu}}b-\frac{D_{vw}}u=0 .
$$

三种有理系数 $1,1/b,1/u$ 线性无关，边界词又在有理函数上独立，所以三个 $D$ 分别为零。这里的独立性可先用 $L_v$ 分幂，再对 HPL 用 $u=0,1$ 的单圈变分依次读最左字，直到读完整词。系数有理，任意次变分不动它们。于是所有 $E$ 消失，只余

$$
D_{uu}=D_{uw}=D_{wu}=D_{ww}=P_0 .
$$

正是末两字 $(d_u+d_w)^{\otimes2}$ 在边界均退化的方向。由 (2) 的 $N=2$，第二幂的第二层只余 $H^2 P_0/2$，已证其为零，故 $P_0=0$。于是 (2) 对每个 $N$ 都为零。这证明了开头的完整条件结论。

## 核对与剩余问题

[check_layer.py](check_layer.py) 在有理函数域中核验 (6)、(10)–(11) 和纯张量 (2) 的两、三圈后两个末槽，后者直接从独立三点数据取，不使用振幅边界值。命令为

~~~sh
uv run --with sympy python research-atlas-cache/problem/0026-antipodal-amplitude-duality/attempt/20261211-physical-symbol-recursion/check_layer.py Topic/planar-n4-amplitude/research/antipodal-amplitude-duality/work
~~~

两个最高长度涉及边界零幂、一阶、二阶固定末槽，第三阶开始需要新的数据。高阶接触项与真实多粒子积分会在更低长度进入。原题还需要完整的纯度、物理谱输入的有效性及所有剩余边界词的比较。

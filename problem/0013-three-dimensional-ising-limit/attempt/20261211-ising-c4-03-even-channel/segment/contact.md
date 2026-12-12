# 双磁线段与一侧高自旋配对

本端 ising-03，Lacia。任取一枚实际磁切线。采用 t13t 本机 `f71d2cad` 的[双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md)、[剖面 (1)–(4)](../../20261211-conformal-locality/shellflux/profile.md)、[线段与波 (1)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)、[换轴](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)以及 02 本机 `2a1c32ac` 的[逐切线角尾 (1)–(3)](../../20261211-ising-c4-02-entropy/tail.md)、[角窗的全纯界 (4)–(5)](../../20261211-ising-c4-02-entropy/review/chirp.md)和上游条件。这些稿件均未在此独立全文核验。以下换算不需要伸缩律或伸缩平均。

## 公式

取两互隔的有界开区间 $I<J$，$y\in I, z\in J$，$r=z-y$。取 $\eta\in C_c^\infty(I\times J)$、$f\in C_c^\infty(( -\inf_{I\times J}r,0))$，实值。令 $\Lambda_a(r,l)$ 为 06 [线段缺陷 (1)](../../20261211-c4-06-exterior-response/filter/segment.md) 中的分布，$a$ 任取，定义
$$
 \mathscr D_f(\eta)=\left\langle\Lambda_a(r,l),\,
         (1-l/r) f(-l)\int \eta(y,y+r)\,dy\right\rangle .
$$
只测段内。变动这些区间和测试可检出整个内段，因为其中 $1-l/r>0$，平移变量可取光滑概率窗。

写 $M>0,S$ 为内部质量、静止自旋，采用 02 的符号，$\mathscr R(v)$ 是先反射再在自旋 $j$ 行乘 $((v-iM)/(v+iM))^j$ 的酉对合。内部测度 $\mu$ 的一阶矩为零，二阶矩记 $\kappa$，$G(g)=\mu(g)$。令
$$
 L_v=-2MS/(v^2+M^2),\quad D_v=(1+M^2/v^2)^{1/2},\quad
 T_v=f(L_v)\,\tfrac{v^2}2\kappa Z_v,\quad
 B_\eta(v)=\zeta_{e^{ivy}\eta}(v).
$$
$Z_v$ 是 02 [零动量稿 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md) 的正长度调和波，$\zeta$ 是 t13t 的双磁波，最后一个 $v$ 取其横向 Fourier 变量 $k=v$，相位为 $e^{-ikY}$，$Y$ 是横向质心。$s$ 固定满足 $2\beta-1<s<1/2$，$\beta$ 为上游严格磁上幂。内积右线性。则 $v\to+\infty$ 时有
$$
 \boxed{\quad
      \mathscr D_f(\eta)=-2\langle T_v,B_\eta(v)\rangle
                +O_f(v^{s-1/2})\|\eta\|_2 .\quad}                    \tag{1}
$$
在 $T_v$ 处可任意再乘
$$
             \mathbf1_{\{c_f v\le M\le v^b\}},\qquad
                  \frac1{1-s}< b < 2,                              \tag{2}
$$
其中 $c_f>0$ 充分小。新增误差至多为 $O_f(v^{1-b(1-s)})\|\eta\|_2$。所有常数允许依赖固定区间及 $s$。特别地，只在**一个自旋符号**上、$j\gtrsim_f v$、$M$ 至少为 $v$ 的固定正倍而严格小于二次尺度的频带，已可用双磁读数检出整个缺陷。式 (1) 的新内容是有号配对，02 的单端式给该角窗的图范数。

## 固定频率上的读取

先核实 $B_\eta(v)$ 的含义。按 t13t 的质心公式，
$$
      Y\zeta_\eta=P\zeta_{y\eta}+(1-P)\zeta_{z\eta},
        \qquad P=\int\chi(Y+x)\mu(dx),
$$
$0\le\chi\le1$ 在 $I$ 附近为一、在 $J$ 附近为零。该公式中可取两闭区间间留正距。用 $P$ 在负阶图范数上的有界性反复作用，得到
$\|Y^n\zeta_\eta\|_{-s}\le C^{n+1}\|\eta\|_2$，这里图权为 $(1+M^2+k^2)^{-s/2}$。因此它在 $Y$ 方向支于某个共同紧区间。确实可对支在 $|Y|>2C$ 的紧测试先除以 $Y^n$，一阶范数只付多项式乘 $(2C)^{-n}$，再由图对偶和稠密性得到。于是按 Fourier 反演在 $k$ 取连续值，有
$$
               \|D_v^{-1} B_\eta(v)\|\le C v^s\|\eta\|_2,\qquad v\ge2 .    \tag{3}
$$
对偶时在 $Y$ 上取覆盖共同支撑的固定光滑截断乘 $e^{ivY}$，在内部变量用 $D_v^{-1}$ 作用于单位向量。其 $s$ 阶图范数至多 $C v^s$，由 $s<1$ 与截断的 Fourier 迅降即得。换轴式 $\mathscr R(v)B_\eta(v)=B_\eta(v)$ 先在一般 $k$ 的几乎处处成立，$M$ 的有界带内用连续性取每个正 $k$，再由 (3) 去截断。$\eta$ 的相位在此步可先固定。

置 $K_v=G(e^{ivx}f(x))Z$。有精确等式
$$
                         2\langle K_v,B_\eta(v)\rangle=\mathscr D_f(\eta).
                                                                    \tag{4}
$$
以下说明分布和相位。以 $J_t H(eM)$ 代替 $Z$，$H$ 是上游的光滑紧支余弦原像、$H(0)=1$ 的质量截断。对每个固定 $v$，乘 $G(e^{ivx}f)$ 后在 $M$ 的 $s$ 阶图趋于 $K_v$。理由同 t13t [正长度正则化 (3)–(4)](../../20261211-conformal-locality/shellflux/bridge.md#正长度正则化)，或直接用 $G(e^{ivx}f)=O_f(\kappa)$ 及局部波源 $M^2 J_t H(eM)$ 的小长度支撑、二重对易子估计作插值。后者的支撑由 $M^2H(eM)$ 的余弦原像总量为零而取三半阶变换得到。

先保持 $e>0$。把乘子移到双磁波一端，在剖面稿 (1) 中用 $g(u)=e^{-iv(u-Y)} f(u-Y)$。$Y$ 可作参数，先限在共同紧区间，再以有限光滑张量和逼近，按该稿 (3) 取图极限。于是两个位置对应的系数分别为 $(z-Y)/r$ 及 $(Y-y)/r$，代换见该稿 (2)。特别这里 $g(y)$ 所带相位同 $e^{-ivY}e^{ivy}$ 完全相消。

为去掉 $g(z)$ 项，需使用质心的支撑在 $y\le Y\le z$。该较精确的支撑如下。以 $\varphi(Y)$ 取任意支在 $J$ 右边正距的光滑截断。对双磁波配对，$P$ 在负图上的光滑演算有谱在 $[0,1]$，由 [剖面 (3) 前的酉图界](../../20261211-conformal-locality/shellflux/profile.md#剖面对正负阶图空间的作用) 及 Fourier 反演得到。则
$$
  \varphi(Y)\zeta_\eta=
       \int\eta(y,z)\varphi(Py+(1-P)z)\zeta_{y,z}\,dy\,dz=0 .
$$
第一等式先对指数用上述矩的二项式展开，再对 Fourier 积分，由酉图上盖和 $y,z$ 的有限阶导数只付多项式保证。第二等式因右侧标量窗在 $P\in[0,1]$ 恒零。左外区同理，分成更小的 $I,J$ 即得核支撑结论。故 $f(z-Y)$ 恒不参与。

余下位于 $y<Y<z$ 且两侧留正距。按 t13t 线段与波稿 (1)–(4)，将端点外权 $F(Y)$ 与 $J_tH(eM)$ 配对，极限等于 $\Lambda_a$ 与相应线段测试配对的一半。具体因局部 $G_F$ 消去双磁波，可在第一槽将 $F(Y)$ 换成 $F(Y)-G_F$ 再去截断，$J_\ell1=-2Z$ 于正长度带上使符号为正。含 $y,z$ 的联合权用紧盒 Fourier 级数及固定有限阶图上盖即可。代入 $(z-Y)f(y-Y)/r$ 得 (4)。

## 角窗变换

采用 02 [逐枚推导 (3) 后](../../20261211-ising-c4-02-entropy/tail.md#单枚证明)，对充分大 $v$ 有
$$
                 \|D_v(K_v+\mathscr R(v)T_v)\|\le C_f v^{-1/2}.
$$
该稿的 $Y_v^\natural$ 除 $v^2\kappa Z_v/2$ 以外的两项仅含 $|S|=2$，由 $|L_v|\le 2/v$ 在这两个自旋上被 $f$ 消去。用 $\mathscr R(v)B_\eta(v)=B_\eta(v)$ 及 (3) 即证 (1)。同一角尾稿给 $\|D_v T_v\|\le C_f$。

## 质量范围

先去掉 $M>v^b$，因为对固定 $e^{ivy}\eta$ 读 $k=v$ 时，(3) 中横窗的高质量部分有
$$
         \|\mathbf1_{M>v^b}D_v^{-1} B_\eta(v)\|
                  \le C v^{1-b(1-s)}\|\eta\|_2 .
$$
只须在对偶测试中用 $(1+M+v)^s/D_v\lesssim v M^{s-1}$ 在该带上的上盖。这里 $s<1/2$ 留下了 $b<2$ 的选取余量。

低质量可加强为指数误差。对 $0<M\le v$，$k\mapsto\zeta_{e^{ivy}\eta}(k)$ 投到该带后全纯，且在 $|k|\le 4v$ 范数至多 $C v^s e^{C v}\|\eta\|_2$，直接用 (3) 的紧支测试及一阶图估计插值。记 $u_j(k)$ 为自旋 $j\ge1$ 部分，$u_{-j}^*(k)$ 为经横反射搬来的负行。则
$$
                   (k+iM)^j u_j(k)=(k-iM)^j u_{-j}^*(k) .
$$
先限正紧带，左右均为向量值整函数，因实轴等式而全纯相等。因此 $u_j(k)/(k-iM)^j$ 在 $|k|<4v$ 全纯，靠近正虚轴零点用另一行除以 $(k+iM)^j$。在圆周上分母模至少 $(3v)^j$，于 $k=v$ 乘回至多 $(\sqrt 2 v)^j$。由最大模原理及低端解除，
$$
               \|u_j(v)\|\le C v^s e^{C v}(\sqrt2/3)^j\|\eta\|_2 .
$$
负行亦然。$|L_v|\ge c>0$ 且 $M<c_f v$ 时 $|j|\ge c v/(2c_f)$。取 $c_f$ 充分小并将行平方求和，得到指数衰减，完成 (2)。

**适用界限**　该计算使正长度的内部资料变成移动角窗和两磁点的有号配对。只对两磁点，未将角窗图范数的上盖改成与关联系数相乘后的消失，也未控制端点质量或全律。

# 每枚实际磁切线的零长度空间为零

采用[两侧相等 (1)–(2)](identity.md)及其候选输入，另用 t13v [锐时磁生成元 (5)](../../20261211-ising-kac-fold/modular/energy.md)、[楔对偶和菱形 (4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)以及 07 [统一近零质量估计 (5)](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#贴近零质量的统一小量)的[两种翻号扇区版本](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。这些前提均按同题候选工作稿使用。

## 结论

固定三维最近邻、单位耦合、临界零场无限体积自由态的一枚实际磁切线。以 $p_{\rm pos}$ 表 $b>0$ 上加回横质心的位置概率，$\Lambda$ 表其标准差，$M$ 表物理质量。则
$$
   \boxed{\qquad
        \mathbf1_{\{b>0,\ \Lambda=0\}}=0 .
   \qquad}                                                         \tag{1}
$$
等价地，$p_{\rm pos}$ 集中在单一位置的事件为零谱投影。本页不用一整磁质量带包含在零长度的附加条件，也不要求 $\Lambda$ 的核对 $M$ 不变。这里没有排除二点分布、其正宽度邻域或负阶波在零长度的分布支撑。

## 矩形的局域性

写 $\mathcal W(W)$ 为任意方向上的磁楔代数，$\mathcal C(Q)=\bigcap_{\bar Q\subset W}\mathcal W(W)$ 为增广网的菱形内核代数。设 $\mathcal L=\ker\Lambda$ 是内部零长度空间，$f\in L^2(dY;\mathcal L)$ 为实向量值、支在有界闭窗 $F$。取实 $h\in C_c^\infty((v_-,v_+))$。用[两侧相等 (1)](identity.md)的同一 Weyl 酉，记
$$
       x(p,Y)=ip\,\widehat h_+(p) f(Y),\qquad
       S=\{(0,v,Y):v_-\le v\le v_+,\ Y\in F\}.
$$
这里 $p$ 是单粒子纵动量，$S$ 是紧的零平面矩形。任意开菱形 $Q$ 若含 $S$，则
$$
            W(t x)\in\mathcal C(Q)\qquad(t\in\mathbb R).            \tag{2}
$$

为证 (2)，先取紧含于 $S$ 的类空补且完全在 $u<0$ 的小菱形。对其闭包中的点，所有 $r\in F$ 都有
$$
                      v+\frac{(y-r)^2}{-2u}>v_+ .
$$
由紧性，在 $F$ 的一份共同邻域内仍成立。故可取有界连续剖面 $g_+$ 在 $F$ 上等于 $v_+$，在邻域外等于充分负的常数，邻域内取不超过 $v_+$ 的连续过渡。这份小菱形在 $W_{g_+}$ 中。按[两侧相等 (2)](identity.md)，其磁代数与 $W(tx)$ 对易。对 $u>0$，同样使用
$$
                      v-\frac{(y-r)^2}{2u}<v_-
$$
和 $F$ 外取得充分大的剖面 $g_-$，使小菱形在 $W_{g_-}$ 的补域中，由 08 [剖面对偶 (2)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)及同一定位式得对易。

任取严格包含 $\bar Q$ 的楔 $W_0$。它的对楔内由[锐时生成元 (5)](../../20261211-ising-kac-fold/modular/energy.md)生成磁代数。针对每个固定普通时刻 $t_0$ 的实磁窗，若支撑避开 $u=0$，按有限小片分割，上一段已经给出对易。一般情形中，$u=0$ 在 $t_0$ 的平面上只是一条直线。把磁窗乘以实光滑截断，在离该线距离 $\epsilon$ 内取零，在 $2\epsilon$ 外取一。所得面磁变量在二次范数趋回原变量，因两点核近对角有 $C|x-x'|^{-2\beta}$ 的可积上盖，$\beta<3/4$。在面上它们都是实乘法，故对应指数酉强收敛，搬回 $t_0$ 后不变。这样 $W(tx)$ 与整个对楔磁代数对易。楔对偶即给它属于 $\mathcal W(W_0)$。取交证 (2)。此论证在固定时刻完成，不曾要求 $W(tx)$ 保普通能量图域。

对 $Q_R=\{(t,\mathbf x):|t|+|\mathbf x|<R\}$，若 $S\Subset Q_R$，可先取略小同心菱形。由 t13v [菱形 (4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)，(2) 给整群在半径 $R$ 的真实面圆盘代数内。于是有
$$
                    x\in V_X(Q_R),\qquad x\perp\Omega .             \tag{3}
$$
这里 $V_X(Q_R)$ 是该面圆盘代数自伴元真空波的实闭包。事实上用 $(W(tx)-W(-tx))/(2it)$ 的真空波取 $t\to0$ 即得生成元的真空波 $x$。

## 缩小矩形

若 $\mathcal L\ne0$，取其中非零实向量 $c$，存在性由楔模共轭保持零长度空间。上面的 $f$ 取 $f_0 c$，$f_0$ 为非零实光滑紧支。取非零的 $h$，归一化使 $\|x\|=1$。把两条窗都缩小 $\delta$ 倍，取
$$
           x_\delta(p,Y)=i\delta p\,\widehat h_+(\delta p)\,
                               \delta^{-1/2} f_0(Y/\delta)c .
$$
由 $dp\,dY/p$ 的测度公式，$\|x_\delta\|=1$。按 (3) 有 $x_\delta\in V_X(Q_{\delta R})$、$x_\delta\perp\Omega$。令 $D$ 为通常正能量。对任意固定 $t>0$，
$$
 \boxed{\qquad
       \lim_{\delta\downarrow0}
            \|\mathbf1_{\{M\le \delta^{-1/2}\}}
                      e^{-\delta tD}x_\delta\|>0 .
       \qquad}                                                      \tag{4}
$$
具体地取 $P=\delta p$，$K=\delta k$，$\widehat f_0$ 为酉 Fourier 变换。$D=(a+b)/\sqrt2$，因此 (4) 左端范数平方等于
$$
 \int |P\widehat h_+(P)|^2|\widehat f_0(K)|^2
       \mathbf1_{\{m\le\delta^{-1/2}\}}
       \exp\left[-\sqrt2\,t
          \left(P+\frac{K^2+\delta^2 m^2}{2P}\right)\right]
                        \frac{dP\,dK}{P}\, d\langle c,E_M(m)c\rangle .
$$
由支配收敛，极限是删去指示、去掉 $\delta^2 m^2$ 的严格正积分。没有对 $c$ 用质量矩界。

另一方面，07 的[统一近零质量估计 (5)](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#贴近零质量的统一小量)把物理长度单位取成 $\delta$，使菱形半径、虚时、质量阈值分别为 $\delta R,\delta t,\sqrt\delta/\delta$。它断言 (4) 的左端趋零。这里调换单位把 $X$ 搬到另一枚实际切线，所用的估计对全部实际切线一致，故没有假设 $X$ 自身伸缩不变。矛盾，证 (1)。

**同期对照。** 完稿时查见 07 [双腿排除 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/exclude.md)也给出逐切线的同一结论。该端用两条零质量腿的共同弱极限和双槽局域化，并在[有界版本](../../20261211-ising-c4-07-radial-comparison/commutator/weyl.md)使用同一份横向 Weyl 输入。本支先在原切线上证明两侧表示在完整空间相等，直接得到单腿的菱形定位，故无需双槽齐次波延拓和严格偶低能指数。

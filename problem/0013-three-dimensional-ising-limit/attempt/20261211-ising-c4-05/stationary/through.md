# 只在等高柱的水平支撑上作多档扰动

**候选条件证明，ising-05。** 用[无限深孔的外部标定 (1)–(3)](perforation.md)、[平片 (1)–(4)](flat.md)、[阶梯壁 (1)–(4)](terrace.md)、[闭柱压力 (1)](homeomorphism.md)及其输入。用[等高柱稿](ridge.md)的 $\nu_Z^K$。令 $\mathcal F$ 为单位环面上一切非空闭集，取 Hausdorff 距离。它是紧度量空间，$K\mapsto u_K$ 在逐档柱图拓扑连续，故 $(Z,K)\mapsto\nu_Z^K$ 联合弱连续。

## 一档

取[穿孔标定](perforation.md)中的 $D,x$，写 $q_Z=\mathfrak a_Z(D,x)$，$S_s$ 为长度单位乘 $s$。给定 $\epsilon>0$，可定常数 $B>1$，只依赖 $D,x,\epsilon$。任意给定非空开集 $\mathcal O\subseteq\mathcal F$ 和有限枚严格正连续窗 $g_i$，对所有充分小 $s>0$ 都有 $K'\in\mathcal O$ 及连续 $0<f<1$，使对全部实际切线
$$
     \boxed{\qquad
       \left|\int g_i (B f-q_{S_s Z})\,d\nu_Z^{K'}\right|
                     <\epsilon\int g_i\,d\nu_Z^{K'} .
     \qquad}                                                        \tag{1}
$$
微扰时旧柱高度一直是零，最后只删去小开孔的列。中途使用固定深宽比作估计。

取有限个等边闭网格胞之并 $K\in\mathcal O$，这种集合稠密。$\nu_Z^K$ 不在边上放质量，开格内有密度 $A_Z(u_K,y)$。这里[棱边 (1)–(3)](terrace.md)可先把缺列在深度 $T$ 补底，边带上盖与 $T$ 无关，对开边带取弱极限再缩小。平片标定用[任意截深的相对传递](flat.md)及同一极限，局部上盖、正下盖都不依赖 $T$。故可取有限个略缩的闭方片之并 $V\subset K^\circ$，对全部 $Z$ 和各窗有
$$
        \int_{K\setminus V} g_i\,d\nu_Z^K
                                  \le\eta \int g_i\,d\nu_Z^K
$$
其中 $\eta>0$ 待定。固定 $V$ 后，标定在 $V$ 上对 $Z,y$ 联合连续。

固定 $0<\rho\ll1$，取 $E=x+\rho Q$，远离 $D$，取 $0\le\varphi\le1$ 为支在 $E$ 内的非零 Lipschitz 窗，$c_\rho=\int\varphi>0$。给定 $H$ 充分大及 $L\gg H$，按间距 $Ls$ 在 $V$ 内作网点 $a$，在环面接缝处可留一排余地。令
$$
 \begin{aligned}
      O_a&=a+sD,\qquad O=\bigcup_a O_a,\qquad K'=K\setminus O,\\
      w&=u_K-Hs\mathbf1_O,\qquad
      f_0(y)=\sum_a\varphi((y-a)/s),\qquad B=L^2/c_\rho.
 \end{aligned}
$$
开孔和各窗都在 $K^\circ$，不同网点的整组互距至少 $Ls/2$。$K'\to K$ 于 $\mathcal F$，$w\to u_K$ 于柱图拓扑。

## 有限深度时的单份比较

记 $A_a=A_Z(u_K,a)$，$a'=a+sx$。对每个 $a$ 有
$$
               \frac{A_Z(w,a')}{A_a}
                     = q_{S_s Z}+O(\eta) .                          \tag{2}
$$
所用顺序为先使 $\rho$ 小，再使 $H$ 大，最后使 $L$ 大，均不依赖 $V$ 和旧窗。说明这种插入不需要在很小的 $E$ 上套用只容许浅层的周期估计。

在原格的周期提升上，只看**一个**网点 $a$ 的这一份。去掉该份 $O_a$，其余孔连同其它周期副本都保留在深度 $Hs$。在这个共同背景上分别作两次有限支撑的开洞计算，开 $a+s(D\cup E)$ 或 $a+sD$，深度都取 $Hs$，两费用之差记为 $\Delta$，按物理单位三次除回。该背景在 $a$ 处半宽 $Ls/4$ 平坦，其它孔只改了 $Hs$。由[平片 (1)、(2)](flat.md)，在送格后有
$$
 \frac{\Delta}{s^3 A_a}
       = b_{S_s Z}(D\cup E,H)-b_{S_s Z}(D,H)
                                      +O((C_{D,x}H/L)^\beta).
$$
右端含误差，可只在格上夹住上下极限。闭柱如有缺列，先用共同深底，对旧网格边与开孔边作相同胞离散，固定每个参数送格再送深底。此时 $A_a$ 等有限标定由[平片密度 (3)](terrace.md)确定。两费用的差又恰是在实际 $w$ 背景中只开 $a+sE$ 的一份费用。由[平片 (1)](flat.md)中负洞深度不限的单份式，
$$
         \Delta=s^3 A_Z(w,a')\,b_{S_s Z}(E,H)
                                      [1+O_{D,x}(\rho^\beta)] .
$$
$H\ge1$ 时分母 $b_{S_s Z}(E,H)\ge c\rho^3$。由[穿孔标定 (1)](perforation.md)的有限深版本，先取 $\rho$ 使孔口比例误差足够小，再令 $H$ 足够大使有限深标定贴近无限深，最后用 $L$ 压低 $O((C_{D,x}H/L)^\beta\rho^{-3})$，得 (2)。

于是由[平片的正窗式](terrace.md)，
$$
       \int \varphi((y-a)/s)\,d\nu_Z^w(y)
                 = c_\rho s^2 A_a[q_{S_s Z}+O(\eta)] .
$$
该窗离孔有固定倍 $s$ 的距离，$O_{D,x}(\rho^\beta)$ 已吸收。对 $g=g_i$ 先在每个窗上用 $g(a)$，再按网点求和，以 $L^2 s^2$ 的 Riemann 和读 $V$ 上积分。得
$$
      B\int gf_0\,d\nu_Z^w=
           [q_{S_s Z}+O(\eta)]\int g\,d\nu_Z^K+o(1) .               \tag{3}
$$
$o(1)$ 在 $s\downarrow0$ 时关于 $Z$ 一致，只要求固定所选旧窗、$V$ 及上述参数。

## 去底

对单个 $O_a$，用[闭柱支撑 (5)](weak.md)把该份及其周期副本补到零层，得到
$$
                    Hs\,\nu_Z^w(O_a)\le C s^3 A_a .
$$
右端来自[平片 (2)、(3)](flat.md)在半宽 $Ls/4$ 的平片上开 $Hs$ 深的孔，取支撑上盖半宽 $C_D Hs$，以[负洞 (1)](../cavity.md)消去费用中的 $H$。别的孔及整个周期副本不放大标定误差。这一步有 $L\gg H$，容许应用周期式。因此
$$
              \int_O g\,d\nu_Z^w
                    \le \frac{C}{H L^2}\int g\,d\nu_Z^K+o(1).
$$
从 $w$ 到 $u_{K'}$ 只降低 $O$，故在 $\overline O^c$ 上压力不减。矩形边线在两份压力下都为零质量，按[最高层稿 (5) 后](survival.md)的单侧外平片。因 $f_0$ 支在 $\overline O^c$，有
$$
 0\le\int gf_0\,d(\nu_Z^{K'}-\nu_Z^w)
          \le \int_O g\,d\nu_Z^w+
                      \int g\,d(\nu_Z^{K'}-\nu_Z^w).
$$
最后一项一致趋零。这里保留 $g$ 的局部质量，避免在 $g$ 平均极小时用到依赖旧窗的 $H$。选 $H$ 时另令 $C/(Hc_\rho)\le\eta$，即能把 (3) 左右的压力同时换成 $\nu_Z^{K'}$，误差仍为 $O(\eta)\int g\,d\nu_Z^{K'}+o(1)$。因每个窗严格正，取充分小的 $s$ 可吸收最后的绝对误差。选定 $\eta$ 足够小后再以 $f=(1-2\tau)f_0+\tau$ 替代，$B\tau<\epsilon/4$，得 (1)。

## 后果

以下结论使用 $K$ 在 $\mathcal F$ 内的 Baire 性质，所有支撑上的非缺失列都只有一个高度。

* 若 $\limsup_{s\downarrow0}|q_{S_s X}-q_{S_sY}|>0$，则稠密 $G_\delta$ 的 $K$ 满足 $\nu_X^K\perp\nu_Y^K$。对共同尺度列上被同一正差额分开的两族紧集也有同时分离，形式如[多档 (3)–(5)](singular.md)。确实把该稿的 $L^2f$ 换成 $Bf$，之前各零一记录的乘积严格正。每步不等式由联合弱连续性在邻域内保持，之后的条件母函数估计、连续窗判别和可数交都不变。
* 若每条 $Z_*$ 各自在非贫的 $K$ 集上有 $Z\mapsto\nu_Z^K$ 的全变差连续性，则所有切线的 $q$ 相等。证明逐步照[全变差判据](criterion.md)。不等度连续时用 (1) 取 $g=1$，等度连续时以共同回返的档复制多次。$\mathcal K$ 连通，故若某读数非恒定，有同一 $Z_*$ 及趋向它的两列切线，其全变差差额在剩余集上反复离零。
* 若只知在非贫的 $K$ 集上，$\nu_Z^K$ 对每个 Borel 集的质量都随 $Z$ 连续，则任意两条切线都有 $q_{S_s X}-q_{S_sY}\to0$。因此存在共同的 $q_*$，使 $q_{S_s X}\to q_*$ 于 $s\downarrow0$，且所有不变概率的支撑上 $q=q_*$。直接用[集合连续性 (2)](return.md)前的可数分类和连通性论证。这一前提可用[陡坡 (1)](ridge.md)的单个最高层事件连续性提供。

特别，若 $X\ne Y$ 各自有尺度律，按[穿孔单射](perforation.md)必有一枚这样的 $q$ 区分它们。于是稠密 $G_\delta$ 的闭集 $K$ 都使两份等高柱压力相互奇异。由[陡坡 (1)](ridge.md)，对任意 $\zeta>0$，还可找到同一张形式为 $-\delta d_F^{40}-\Lambda d_K^{1/2}$ 的连续壁，使一份最高层概率大于 $1-\zeta$，另一份小于 $\zeta$。确实在第一份的满质量且第二份零质量的分离集内，先取第一份质量任意接近一的紧集 $F$。这里单个 $K$ 需要依赖所比较的两条切线或两族。并未从单个固定的等高柱图直接反演所有非定常律。

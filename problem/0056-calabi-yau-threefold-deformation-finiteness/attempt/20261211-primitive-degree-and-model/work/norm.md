# 归一化混合交数下的三次型和整数曲线

本次推导，atlas-56。已作同端独立纸面复核，未外部审定。用[极点限制](pole.md)的假设。取小双有理收缩或同构 $\pi:X\to Z$，$Z$ 没有到低维正维底的纤维化。令 $h$ 为 ample 有理 Cartier 类从 $Z$ 拉回后归一化至 $h^3=1$ 的实类，设
$$
         \Lambda=\min_{P\subset X\ {\rm 素除子}} h^2P
$$
超过充分大的绝对常数。在 $V=N^1(X)_{\mathbf R}$ 中写
$$
    x=a h+v,\qquad a=h^2x,\quad h^2v=0,\quad
    |v|^2=-hv^2,\quad \|x\|_h^2=a^2+|v|^2 .
$$
这里确实是正定范数。小收缩为半小映射，由 [de Cataldo–Migliorini 的 Hard Lefschetz 和 Hodge–Riemann 定理，Theorem 2.3.1](https://arxiv.org/pdf/math/0006187#page=7)可用 $h$ 作混合二次型。另一个理由是在光滑三维簇上从 ample 方向逼近取 Hodge 指标，并用半小映射的 Hard Lefschetz 排除根基，题定 $H^2(\mathcal O_X)=0$ 保证二次上同调由除子生成。

**定理。** 有绝对常数 $C$ 使
$$
 \begin{split}
     |v^3|&\le(2+C\Lambda^{-3/2}) |v|^3,\\
     |c_2(X)x|&\le C\|x\|_h .                                  \tag{1}
 \end{split}
$$
这里第一项只对 $h^2v=0$ 者使用。特别也有 $|x^3|\le C\|x\|_h^3$。若 $\rho(Z)=1$，则整除子格中任一非零向量满足
$$
                            \|x\|_h\ge c_0>0                   \tag{2}
$$
其中 $c_0$ 绝对。第二式是固定体积混合交数度量下的格间距，不能理解为给出短向量。秩一光滑时生成元的长度正是原始立方根。

## 有效方向与一次消没

对每一素除子 $P$ 写 $P=e h+w$。由[导子估计](pole.md#素除子的导子费用)在特征零的同样外微分论证，
$$
       hP^2\ge-C_1 e,\qquad |w|\le \kappa e,\qquad
                 \kappa=(1+C_1/\Lambda)^{1/2}.                \tag{3}
$$
在大特征也有同一式，见[曲线斜率的保持](pole.md#曲线斜率在大特征中的保持)。正特征只需 $h^\perp$ 上负半定的极限 Hodge 指标，以半范数计算即可。三角不等式说明任一有效除子都满足后一个界。

若 $x$ 是整除子，且 $a>\kappa|v|$，则
$$
                   H^1(X,\mathcal O_X(-x))=0 .                \tag{4}
$$
事实上，任取扩张
$$
      0\longrightarrow\mathcal O_X(-x)\longrightarrow
               \mathcal V\longrightarrow\mathcal O_X\longrightarrow0 .
$$
因 $hx^2>0$，对足够靠近 $h$ 的 ample 极化由判别式得秩一饱和失稳子层，必非零映到最右项，记作 $\mathcal O(-E)$。取 $h$ 邻近的有理 ample 类 $A$ 来做这一步。则 $A^2E<A^2x/2$，并且
$$
               h E(x-E)\le0 ,
$$
因为 $c_2(\mathcal V)=0$，余商的零概形给有效余项。可使 $h^2E\le a/2+o(1)$，具体令 $A=h+\epsilon H_0$，$H_0$ 固定 ample，并容许乘正数清分母。$h$ 与 $H_0$ 都可选在有理射线上，故有这样的有理方向。

若 $E=e h+w\ne0$，令 $z=|w|/e\le\kappa$，则
$$
              hE(x-E)/e\ge a-z|v|-e(1-z^2) .
$$
在 $z\ge1$ 时右边至少为 $a-\kappa|v|>0$。在 $z\le1$ 时至少为 $(a^2-|v|^2)/(2a)-o(1)>0$，这里用 $a(1+z^2)/2-z|v|$ 的最小值。均矛盾。故 $E=0$，扩张分裂，得 (4)。注意不等式的余量只须对给定的 $x$ 固定，$E$ 可随逼近改变。

## 体积夹逼

对所有 $a>\kappa|v|$ 有
$$
                   x^3\ \le\ \operatorname{vol}(x)
                           \ \le\ (hx^2)^{3/2}.               \tag{5}
$$
先对有理类计算。由 (4) 及对偶，充分可除 $m$ 有 $H^2(X,mx)=0$，故 Riemann–Roch 给第一个不等式。对第二个，只需考虑 big 类。把 $|mx|$ 固定部分除以 $m$ 记为 $B$，余部的类为 $M=x-B$。由 (3)，$hxB\ge0$，又 $hMB\ge0$ 因余部无固定分量。故
$$
                  hM^2=hx^2-hB(x+M)\le hx^2 .
$$
将移动部分的基理想解消后，写 $f^*M=N+G$，$N$ 为自由部分除以 $m$，$G$ 有效且为 $f$ 例外。故
$$
                 f^*h\,N^2=hM^2+f^*h\,G^2\le hM^2 .
$$
末项非正可用 Hodge 指标及 $(f^*h)^2G=0$。由 Khovanskii–Teissier 和 $(f^*h)^3=1$ 得 $N^3\le(hx^2)^{3/2}$。以 [Demailly–Ein–Lazarsfeld 的移动自交数公式](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/subaddmult.pdf#page=17)取极限即得 (5)，再按连续性推广至实类。

取 $|v|=1$，分别在 $\kappa h\pm v$ 处取极限。由 (5)
$$
                 |v^3|\le 3\kappa-\kappa^3+(\kappa^2-1)^{3/2}
                     \le 2+(C_1/\Lambda)^{3/2} .
$$
这就给出 (1) 第一式。尤其在 $\Lambda\to\infty$ 时，任一按该度量取正交坐标的定维系数极限都对 $h$ 双曲，因为 $t^3-3|v|^2t+v^3$ 的判别式非负。

## 第二 Chern 泛函的全部方向

固定 $x=a h+v$，$|v|\le2$，$a$ 在某个足够大的绝对常数 $a_0$ 与 $2a_0$ 之间。先取有理 $x$。在大特征中取 $L_p$ 为整除子，使 $L_p=p x+O(1)$，余项只用有限个固定类即可，令
$$
                   G=F_X^*T_X\otimes\mathcal O(-L_p).
$$
以下对每个固定 $x$ 先选充分接近 $h$ 的 ample 逼近 $A$，再展布。要证 $H^1(X,G)=0$。

对 $0\to G\to\mathcal V\to\mathcal O_X\to0$ 任一扩张，按[极点首项的 HN 步骤](pole.md#饱和子层沿极点的首项)，将 HN 斜率除以 $-A^2 L_p$ 得 $u_i$，则
$$
 \sum_i u_i(1-u_i)\le
      \frac{2p^2 A^3 c_2(X)A}{(A^2L_p)^2}
       +3\left(1-\frac{A^3 A L_p^2}{(A^2L_p)^2}\right).
$$
先令 $p\to\infty$ 再 $A\to h$，右侧趋于 $(2c_2(X)h+3|v|^2)/a^2$。由[面积估计](area.md)可使它严格小于 $1/8$。因此有饱和子层 $\mathcal O(-E)$，$e=h^2E<pa/3$。沿 $E$ 的任一素分量 $P$，由[极点首项映射](pole.md#饱和子层沿极点的首项)和曲线上的 Frobenius 斜率上界，
$$
                     hP L_p\le hPE+p C_0 h^2P .
$$
这里没有局部支撑理想。若 $E\ne0$，相加后得
$$
          (p(a-\kappa |v|)-O_x(1))e
             \le h E L_p\le hE^2+p C_0 e\le (pa/3+p C_0)e .
$$
左侧由 (3) 与有界取整误差得到。取 $a_0$ 足够大即矛盾。故扩张分裂，得所需消没。

对 $G^\vee$ 仍用[顶次截面计数](chern.md#顶次截面计数)，限制到 $A$ 的高倍完全交曲线，平均斜率中的扭转次数改为 $A^2L_p/A^3$。因此
$$
 \limsup_{p\to\infty}p^{-3}h^0(G^\vee)
                   \le\frac{3(A^2x)^3}{6(A^3)^2} .
$$
对给定 $A$ 的大特征成立，因所用曲线在特征零先固定，再展布。$H^0(G)=0$，所以 $0\le\chi(G)+h^0(G^\vee)$。除以 $p^3$，先在每个固定 $A$ 下取大特征，再令 $A\to h$，Riemann–Roch 给
$$
            0\le \tfrac12 e_{\rm top}(X)+ c_2(X)x
                         -\tfrac12 x^3+\tfrac12 a^3 .
$$
[极点估计](pole.md#结论)已界住 Euler 数，且三次项已控，故 $c_2(X)x$ 有绝对下界。按连续性取 $x=a_0h\pm v,\ |v|=1$，两种符号合并及 $c_2(X)h=O(1)$ 得 (1) 第二式。

## 墙曲线和整数格

设 $\pi$ 非平凡。对 $\overline{\operatorname{NE}}(X/Z)$ 的任意极端射线，取其初等小收缩并作 flop。这里相对曲线锥由有限条实际曲线生成，支撑所需面的有理类由相对无基点定理给出。两侧仍是光滑模型，到 $Z$ 都小。特别地，在共同标记下 $h^2(-)$ 和 $h(-)(-)$ 两者不变，因为一般高倍 $h$ 截面避开全部收缩点，所有素除子在两边也一一对应。故 $\Lambda$ 和 $\|\cdot\|_h$ 不变。

令 $\gamma$ 为该射线的正向原始整泛函，按[三次型的跳变公式](virtual.md#墙的跳变)有
$$
                    F_{\rm new}(x)=F_X(x)-b\gamma(x)^3,
      \qquad b=\sum_\nu m_\nu^3\ge1,\quad m_\nu\in\mathbf Z_{>0}.
$$
这里只用单步普通曲线分裂及其跳变。原始性指在整除子格的对偶中原始，全部实际分裂曲线的数值类都为它的正整数倍。由于同一个 $x$ 在两侧的 $\|\cdot\|_h$ 相等，(1) 给出
$$
           \|\gamma\|_h^*\le C,\qquad
           \|m_\nu\gamma\|_h^*\le C .                           \tag{6}
$$
事实上在 $h^\perp$ 上由两侧三次项界的和即可。故任何充分短的整除子都在这些泛函的共同核中，即来自 $Z$ 的有理 Cartier 类。若 $\rho(Z)=1$，这条线为 $\mathbf R h$。若 $x=a h$ 是非零整向量，则 $|a|^3=|x^3|\ge1$。这证明 (2)，同样包括 $\pi$ 为同构的情形。

这里如只需 (2)，不必使用 (1) 中第二 Chern 泛函的估计。事实上在 $\rho(Z)=1$ 时，这条直线上的原始格向量就是 $Z$ 上原始 ample Cartier 类的拉回。对一个沿全部纤维度零的整线丛 $L$，相对无基点定理的大整数形式使 $mL$ 和 $(m+1)L$ 同时下降，取差即可。即使只用整立方至少一，也已足以完成 (2)。这里尚不能把对偶格中有界的整向量换成原整格中的有界 ample 向量。

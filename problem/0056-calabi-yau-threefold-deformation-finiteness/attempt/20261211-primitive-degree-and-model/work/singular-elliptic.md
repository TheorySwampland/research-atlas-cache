# 极小算术属一曲线的面积下界

本次推导，atlas-56。设 $X$ 是[题定](../../../problem.md)的光滑三维簇，$\rho(X)=1$，$H$ 是模挠的 ample 正生成元，$d=H^3$，$N=d^{1/3}$。对一维概形 $T$ 写 $q_T=H[T]$，按各分支泛长度取一维循环，$\chi_T=\chi(\mathcal O_T)$。

## 结论

存在绝对常数 $\epsilon>0$，使每个非空一维闭子概形满足
$$
                       q_T<\epsilon N\quad\Longrightarrow\quad
                       \chi_T>0.                              \tag{1}
$$
特别地，光滑、奇异、可约以及非约化的算术属一曲线都适用同一个面积下界。由[短概形的分离判据](tree.md#分离判据)，当 $d$ 充分大时 $|H|$ 很 ample，因为长度二的唯一可能障碍为 $q_T\le2$ 的零 Euler 特征曲线。归一化面积充分小的整曲线只剩光滑有理曲线。连通约化者各分支为光滑有理曲线，$H^1(\mathcal O)=0$，因而为有理树，允许多支普通交点。

下文用到[支撑属界](support.md#定理-1)、[极小曲线的结构](tree.md#两类障碍)、[一对固定的行列式](normalized.md#一个固定的行列式系统)。[光滑椭圆情形](formal-elliptic.md)已有另一种形式坐标证明。本节的证明可以同时包括它。本节未得到 $d$ 的上界。

## 极小曲线的法丛

反设有一列反例 $q_T/N\to0$，则 $N\to\infty$。支撑属界给出 $q_D/N$ 充分小时 $\chi_D\ge0$，故反例最终 $\chi_T=0$ 且纯一维。取其中按包含极小的非空纯子曲线 $E$ 满足 $\chi_E=0$。写 $I=I_E$，$q=q_E$，$B=N_{E/X}$。按[极小曲线的结构](tree.md#两类障碍)，$E$ 连通、局部完全交，$\omega_E\simeq\mathcal O_E$，$h^0(\mathcal O_E)=1$，$\det B\simeq\mathcal O_E$。

对每个真闭子概形 $D\subsetneq E$ 有 $H^1(\mathcal O_D)=0$。事实上对偶空间是 $\operatorname{Hom}_E(\mathcal O_D,\mathcal O_E)$，其中对应的常数须被 $D$ 的非零理想消去。特别地 $\chi_D>0$ 对非空的 $D$ 成立。

若 $L$ 为 $E$ 上各整分支次数全零的线丛，则
$$
 \begin{split}
  &L\not\simeq\mathcal O_E\quad\Longrightarrow\quad
                          H^0(L)=H^1(L)=0,\\
  &h^0(E,L(H))=q,\qquad H^1(E,L(H))=0.
 \end{split}                                                  \tag{2}
$$
确实，任意线丛 $M$ 到 $\mathcal O_E$ 的非零映射的像是某个非空纯子曲线 $D$ 上的 $M|_D$，用像的零化子定义 $D$ 即可。像作为理想，其 Euler 特征不大于零。另一方面，若 $M=L$ 或 $L(H)$，像的 Euler 特征为 $\chi_D$ 或 $\chi_D+q_D$，只可能在前一情形取 $D=E$ 且像等于 $\mathcal O_E$。再用对偶及 Riemann–Roch 得 (2)。这里及下文，在纯曲线上对向量丛使用的次数公式可按泛点长度过滤后在各约化分支正规化上计算，零维余项对扭转前后的 Euler 特征差没有影响。

先证 $B$ 有各分支次数都为零的线子丛。对每条有理分支 $C$ 及其正规化 $\nu:\mathbf P^1\to C$，有
$$
                             \nu^* B\simeq\mathcal O^2 .
                                                               \tag{3}
$$
否则其分裂型为 $(a,-a)$，$a\ge1$。取
$$
 I^2/I^3=\operatorname{Sym}^2 B^\vee
                       \longrightarrow\nu_*\mathcal O_{\mathbf P^1}(-2a)
$$
的像 $Q$，此映射在泛点满射。于是 $\chi(Q)\le1-2a<0$。取 $I^2\to Q$ 的核作曲线理想，所得曲线的 Euler 特征为 $\chi_E+\chi(B^\vee)+\chi(Q)<0$，次数至多 $6q$，违反支撑属界。

分三种情形构造子丛。

* 光滑椭圆曲线情形已在[法丛与常数上同调类](formal-elliptic.md#法丛与常数上同调类)证明。其余情形全部约化分支的正规化都是 $\mathbf P^1$，因为真子曲线一阶上同调为零，而奇异整曲线正规化会降属。
* 若 $E$ 约化而非光滑，取正规化的各分支，在每个奇点仅要求各原像处的函数值相同。这样得到中间曲线 $E'\to E$。在每点处从正规化降到 $E'$ 的条件有分支数减一条，故
$$
  1=h^1(\mathcal O_E)=b_1(\mathcal G)
                +\operatorname{length}(\mathcal O_{E'}/\mathcal O_E),
$$
  其中 $\mathcal G$ 的顶点为各分支与奇点，每个正规化原像给一条边。由 (3)，$B$ 在 $E'$ 上由平凡丛的纤维识别得到，在图的一棵生成树上可把识别全变成恒等。若 $b_1=1$，唯一剩下的矩阵有特征线。若 $b_1=0$，$B$ 在 $E'$ 上平凡，唯一例外点的局部环 $A\subset A'$ 余长一、剩余域相同。导子等于 $\mathfrak m_A$，因为 $\mathfrak m_A$ 消去 $A'/A$。于是 $A'/\mathfrak m_A$ 是长二局部环，写为 $\mathbf C[\xi]/(\xi^2)$。$B$ 的局部标架与 $E'$ 上的全局标架相差的矩阵模导子可经常数换基写成 $1+\xi P$。取 $P$ 的特征线即下降得到线子丛。具体地，在两边同时将 $P$ 上三角化，第一列的下项落在导子中，可在 $A$ 上作标架修正使该项为零，因为第一列上项是 $A'$ 的单位，除以该单位仍保持导子。所得子丛拉回正规化平凡。
* 若 $E$ 非约化，则 $E_{\rm red}$ 是有理树，沿用上面的计数可知图无环且各局部环只要求分支函数值相同。对每个真纯子曲线 $D\subsetneq E$，$B|_D$ 平凡。对其泛长度之和作归纳。约化者由 (3) 和树上的标架识别成立。非约化者令 $J$ 为 $\mathcal O_D$ 的幂零根，$G=V(\operatorname{Ann}J)$。因 $\mathcal O_G$ 局部嵌入若干份 $J$ 且泛点处的非零幂零理想有非零零化子，$G$ 纯且更小。由归纳 $B\otimes J\simeq J^{\oplus2}$。于是
$$
 h^0(B|_D)\ge2\chi_D=2h^0(\mathcal O_D)
        =2h^0(J)+2h^0(\mathcal O_{D_{\rm red}}).
$$
  最后一式因每个连通分支上的常数都可提升。故 $B|_D$ 的截面满射到约化上的全局标架，由 Nakayama 得平凡性。现在取一条泛长度大于一的约化整分支 $C$。有
$$
   K=\mathcal H om_E(\mathcal O_C,\mathcal O_E)
                    \simeq\omega_C\subset\mathcal O_E,\qquad K^2=0.
$$
  平方零性可在泛点查，因为该处是非域的 Artin Gorenstein 局部环，$K$ 为 socle，且 $\mathcal O_E$ 纯。$\mathcal O_E/K$ 纯，因为 $K$ 是 $I_{C/E}$ 的零化子。故 $B$ 模 $K$ 平凡。提升其标架，过渡为恒等加一个 $K$ 系数矩阵。因 $H^1(K)$ 一维，调节局部提升后各过渡均为恒等加同一个常数矩阵乘一个代表生成元的一阶上闭链。该矩阵的特征线给所求线子丛。

综上，沿反例列最终有
$$
               0\longrightarrow L\longrightarrow B
                  \longrightarrow L^{-1}\longrightarrow0       \tag{4}
$$
且 $L$ 各分支次数为零。

## 非挠线丛

若 $L$ 非挠，(4) 由 (2) 分裂。在形式邻域中可取一条横向方程，线性项为 $I/I^2$ 的直和项 $L$，使其生成的主理想在各图之间一致。这里横向方程只指在 $I/I^2$ 中给局部基向量的元素，允许它在 $X$ 中定义奇异曲面。

给出逐阶论证。模 $I^2$ 取该直和项。若局部方程模 $I^n$ 已给出同一理想，任选模 $I^{n+1}$ 的提升。它们在交集上乘适当单位后相差 $I^n$ 的项。在 $I^n/I^{n+1}$ 中除掉已有线性方程的所有倍数，只剩 $(L^{-1})^n$。两个局部主理想之差因而给出
$$
                 \mathcal H om(L,L^{-n})=L^{-n-1}
$$
的一阶上闭链。具体地，两次选择比较单位之差若乘方程落入 $I^n$，则单位之差落入 $I^{n-1}$，由 $\operatorname{gr}_I\mathcal O_X=\operatorname{Sym}(I/I^2)$ 中基变量是非零因子可见。故除掉倍数后的差与选择无关，且在三重交上按线性过渡相加。该上同调由 (2) 为零，先调节方程的 $n$ 次项，再调节比较单位便可延拓。设所得局部方程为 $F$。此情形直接取 $b=1$，在后文使用 $(F,I^k)$。

## 挠线丛与有限阶邻域

以下设 $L$ 的阶为 $r\ge1$。取对应的循环 étale 覆 $p:\widetilde E\to E$，群为 $G$，使 $p^*L$ 平凡。由 $p_*\mathcal O_{\widetilde E}=\bigoplus_{i=0}^{r-1} L^i$ 和 (2) 得
$$
          H^0(\mathcal O_{\widetilde E})=\mathbf C,\qquad
          H^1(\mathcal O_{\widetilde E})=\mathbf C
$$
且群作用平凡。设 $D_n=V(I^n)$，由[幂零增厚下的 étale 等价](https://stacks.math.columbia.edu/tag/04DZ)，该覆唯一相容地提升到各 $D_n$ 的有限 étale 覆 $\widetilde D_n$。有限性也可在仿射开的幂零增厚上由 Nakayama 验证。它们给出所用的形式邻域。以下在覆上也用 $I$ 表示拉回理想，$\Omega$ 表示 $X$ 的无零三形式的拉回。$D_n$ 和 $\widetilde D_n$ 都是射影 Cohen–Macaulay 曲线，纯性可由 $I$ 的分次层看出。

用 $X$ 上很 ample 系中的一般铅笔，在 $E$ 邻域给到 $\mathbf P^1$ 的映射 $z$，限制到每个 $\widetilde D_n$ 是有限的。选一般值为 $0$，在 $\widetilde E_{\rm red}$ 的每个分支上横截，只遇该约化曲线的光滑点。记
$$
         \Sigma=z^{-1}(0)_{\rm red},\qquad U=\widetilde E\setminus\Sigma .
$$
$U$ 仿射。对 $\widetilde E$ 上的向量丛 $\mathcal V$，有
$$
 H^1(\widetilde E,\mathcal V)=
 \frac{\prod_{P\in\Sigma}\widehat{\mathcal V}_P[1/z]}
      {\Gamma(U,\mathcal V)+\prod_{P\in\Sigma}\widehat{\mathcal V}_P}.
                                                               \tag{5}
$$
对 $\mathcal V(n\,\operatorname{div}_0 z)/\mathcal V$ 的主部列取直极限，再用 Serre 消没即得。选分子中 $G$ 不变的元组 $c$ 代表 $H^1(\mathcal O_{\widetilde E})$ 的非零类。下文会以有限态射的迹说明其选择。将它在每个 $P$ 提升到穿孔的形式邻域，仍记 $c$。可取带有限 $z$ 分母的提升，再对群平均。

在 $U$ 和各 $P$ 的完备局部环，分别取 $I$ 的两个生成元，组成列向量 $u$ 和 $x$。分支可以非约化，这些生成元只需构成正则序列。它们可以选成在群下均按同一对角表示 $\rho:G\to\operatorname{SL}_2$ 变换，且在穿孔处满足
$$
                        x=\Phi_c(u),\qquad \Phi_t=\exp(tW).
                                                               \tag{6}
$$
其中 $W=\sum_i W_i(w)\partial_{w_i}$ 为两个独立形式变量 $w=(w_1,w_2)$ 上的向量场，系数无常数项，一次项为幂零矩阵 $Yw$，且 $W$ 与 $\rho$ 交换。式 (6) 的含义是先在独立变量 $t,w$ 中取流，再代入 $t=c,w=u$，不对 $c$ 求导。$W$ 在每个总次数截断上幂零，故每个截断内关于 $t$ 是多项式。

先取线性项。$p^*B^\vee$ 由两条平凡线丛扩张而成，群在两条线上按互逆特征作用。在 $U$ 及完备处分别作等变分裂，可对提升取群平均。比较矩阵的上三角非对角项由 (5) 模去两侧的修正后，只剩 $c$ 乘常数。因此可取过渡为 $1+cY$，其中 $Y$ 仅可能有一个上三角非对角元，且经群平均可令 $Y$ 与 $\rho$ 交换。这一步也可固定标架的行列式为从 $E$ 拉回的同一平凡化。逐阶提升生成元时，$U$ 上由仿射性、完备处由自由性均可任取等变提升。

设 (6) 已模 $I^n$ 成立，$n\ge2$。将差的 $n$ 次项写成 $x$ 的齐次多项式向量，系数在 (5) 的分子中。改 $x$ 的 $n$ 次项直接加上完备处的修正，改 $u$ 的 $n$ 次项则减去 $U$ 上修正经 $\exp(cD)$ 的变换，其中
$$
                         D(P)(w)=Y P(w)-(dP)_w(Yw)
$$
作用在 $n$ 次齐次多项式向量空间上。这是由 $\exp(cY)$ 推前得出的幂零生成元。$c$ 是预先固定的环元素，在更换生成元的过程中保持不变。故待消去的差模上述修正后，恰为按过渡 $\exp(cD)$ 计算的两项复形的一阶上同调。该复形从 $U$ 和各完备处的系数向量直和，映到各穿孔处的系数向量直和，映射为完备处的向量减去 $U$ 上的向量经 $\exp(cD)$ 的变换。

这个上同调由下列类张成，$P$ 取常系数的 $n$ 次齐次多项式向量，
$$
                            \int_0^c\exp(tD)P\,dt .
$$
确实，对 $D$ 的每个 Jordan 块，按坐标旗过滤这个两项复形。各层由 (5) 的主部列给出 $\mathcal O_{\widetilde E}$ 的零阶和一阶上同调，故每块的 Euler 特征为零。核中的一对相容向量最后的非零坐标为常数，若其前还有坐标，则由该坐标的过渡将迫使 $c$ 的类为零。故每个块 $h^0=1$，所以 $h^1=1$。取该块最后的基向量代入积分，投到平凡线商即得非零类 $[c]$。取群平均，可对不变的差选与 $\rho$ 交换的 $P$。将 $W$ 加上此 $P$，流的变化用 $x$ 表示正是上式，因为要把 $P$ 沿旧流推前再积分，两次修正项的次数至少 $2n-1\ge n+1$。剩下的差用两侧的局部修正消去，证得 (6)。

## 有限态射的迹与局部留数

对每个 $\widetilde D_n$，由[有限态射的对偶](https://stacks.math.columbia.edu/tag/0AWZ)有
$$
 z_*\omega_{\widetilde D_n}
     =\mathcal H om_{\mathbf P^1}(z_*\mathcal O_{\widetilde D_n},\omega_{\mathbf P^1}).
                                                               \tag{7}
$$
取值于 $1$ 为迹。由自然性，这些迹与 $\omega_{\widetilde D_n}\hookrightarrow\omega_{\widetilde D_{n+1}}$ 相容。在 $0$ 处完备并反演 $z$，对每个 $P\in\Sigma$ 的分量作迹，再对得到的 $\mathbf C((z))\,dz$ 取普通留数并相加，记为 $\mathcal R$。它消去以下两类元素。

* 在 $\Sigma$ 各完备处正则的对偶化层截面，因为迹正则。
* 在 $\widetilde D_n$ 去掉 $\Sigma$ 后正则的对偶化层截面，因为迹是 $\mathbf P^1$ 上至多在 $0$ 有极点的有理微分。

固定 $\det p^*B^\vee$ 的上述平凡化，由伴随和 $\Omega$ 得到 $\omega_{\widetilde E}$ 的生成元 $\eta$。可选 (5) 中的 $c$ 使
$$
                              \mathcal R(c\eta)\ne0.             \tag{8}
$$
事实上 $z$ 有限平坦，因为源为纯曲线，推前到光滑曲线上无挠。$1$ 在每个非空完备纤维分量的自由 $\mathbf C[[z]]$ 模中都是本原向量。由 (7) 可取局部截面使迹为 $dz$，将它写成 $h\eta$，则 $h/z$ 在该分量的贡献为 $1$。取其余分量为零再作群平均，因 $\eta$ 与迹不变，贡献总和仍为 $1$。以上两条消没说明这确实代表 (5) 中的非零类。

以下说明用以代入 $\mathcal R$ 的广义分式。沿 $\Sigma$ 的每个点，环境完备局部环是 $\mathbf C[[z,a_1,a_2]]$，可取 $a=(a_1,a_2)$ 在约化分支上为零。反演 $z$ 后再沿 $I$ 完备得到
$$
                        S=\mathbf C((z))[[a_1,a_2]],
$$
因为 $I$ 的根为 $(a_1,a_2)$。在 $S$ 中，$\omega_{\widetilde D_n}$ 的相应局部模即 $\operatorname{Ext}^2_S(S/I^n,S\Omega)$。这些模的并是 $H^2_{(a_1,a_2)}(S\Omega)$，可由[局部上同调的 Čech 计算](https://stacks.math.columbia.edu/tag/0952)或对正则参数幂作 Koszul 对偶得到。有限 étale 覆不改变局部公式，因为原来 $D_n\subset X$ 的对偶化层为环境 $\mathcal E xt^2$，拉到覆上仍为对偶化层。上述识别也可逐点在有限阶邻域上作，闭点处的 étale 覆在完备环上分裂。

若 $y=(y_1,y_2)$ 生成 $I$，对 $\alpha=(\alpha_1,\alpha_2)\in\mathbf Z_{\ge0}^2$ 用记号
$$
             \left[\frac{\phi\Omega}{y^{\alpha+1}}\right]
            =\left[\frac{\phi\Omega}
                 {y_1^{\alpha_1+1}y_2^{\alpha_2+1}}\right].
$$
它是以 $y_1,y_2$ 为分母的 Čech 类。由正则序列的 Koszul 对偶，亦即 $V(y_1^{\alpha_1+1},y_2^{\alpha_2+1})$ 上的对偶化层截面映入局部上同调的像。因 $I^{|\alpha|+1}\subset (y_1^{\alpha_1+1},y_2^{\alpha_2+1})$，可在 $n=|\alpha|+1$ 时用 (7)。这在 $y=u$、$\phi=1$ 时给出 $\widetilde D_n$ 去掉 $\Sigma$ 后的正则对偶化层截面，因为 $u$ 在该开集的形式邻域上有全局定义。取 $y=x$、$\phi=1$ 则在各完备处正则。对于 $\alpha=0$，$[\Omega/(x_1 x_2)]$ 就是上述 $\eta$，统一取相同的 Koszul 符号。

具体地，令 $J=(y_1^{\alpha_1+1},y_2^{\alpha_2+1})$。有 $I^{2n}\subset J^2$，所以这个商及其两条有序方程在 $J/J^2$ 的基都只需 $\widetilde D_{2n}$ 上的数据。可在环境的 étale 局部延拓该有限阶覆及方程。前者只需把标准 étale 表示中的方程和待反演元局部提升到 $X$，导数可逆的开条件仍满足，幂零增厚上的相容性来自 étale 唯一提升。任意两组方程提升之差在 $J^2$ 中，故得到同一个理想和同一个余法丛标架。以 $\Omega$ 和此标架作伴随，恰给上述 Koszul 类，它在重叠处相容。最后用 $V(J)\hookrightarrow\widetilde D_n$ 的有限对偶映射，便得到所需的有限阶截面。这样不必将整套形式生成元同时延拓成代数函数。

## 由留数得到首积分

在每个穿孔处置 $u_t=\Phi_{-tc}(x)$。则 $u_0=x$，$u_1=u$。对 $\phi$ 为各处 $S$ 中的元素，定义两个形式变量 $w$ 上的级数
$$
               T_t(\phi)=\sum_{\alpha\ge0}w^\alpha\,
                    \mathcal R\left[\frac{\phi\Omega}{u_t^{\alpha+1}}\right].
                                                               \tag{9}
$$
这里 $\alpha\ge0$ 逐坐标理解。系数是 $t$ 的多项式。为验证，先在 $\mathbf C((z))[t][[a_1,a_2]]$ 中计算。$u_t$ 模 $I^2$ 等于 $\exp(-tcY)x$，故两分量仍生成 $I$，其中 $I$ 在 Jacobson 根中。于是以 $u_t$ 为分母的类也可用固定分母 $a_1,a_2$ 计算。后者的二阶局部上同调由 $a_1^{-i}a_2^{-j}$、$i,j\ge1$ 在 $\mathbf C((z))[t]$ 上自由生成，每个元素只有有限项。因而 (9) 可逐系数对 $t$ 作专门化及微分。两个 Čech 计算的比较与此相容，可用两套主开覆盖的共同加细，所有限制映射均与 $\partial_t$ 交换。这一步未假定 $x_1,x_2$ 是 $S$ 的正则参数，它们可能仅生成一个参数理想。

记
$$
            \mathcal L(p)=\sum_i\partial_{w_i}(W_i p).
$$
由 $\partial_t u_t=-cW(u_t)$ 得
$$
                         \partial_t T_t(\phi)=\mathcal L T_t(c\phi).
                                                               \tag{10}
$$
确实，分母求导给第 $i$ 项系数 $\alpha_i+1$，分子多出 $cW_i(u_t)$，分母的指数增加 $e_i$。展开 $W_i$，若某变量的分母被完全抵消则相应 Čech 类为零，故正好给 $\partial_{w_i}(W_i T_t(c\phi))$ 的 $w^\alpha$ 系数。此公式允许 $c$ 依赖全部局部变量。

$\mathcal L$ 保持总次数过滤，在各齐次商上为 $(Yw)\cdot\partial_w$，故在每阶截断上幂零。用 (10) 在 $0$ 作 Taylor 展开，再取 $t=1$ 得
$$
          T_1(1)-T_0(1)=\mathcal L f,\qquad
          f=\sum_{j\ge1}\frac{\mathcal L^{j-1}T_0(c^j)}{j!}.
$$
由 (7) 后的两条消没，左边两项各为零。$f$ 的常数项为 $\mathcal R(c\eta)\ne0$，因为 $\operatorname{tr}Y=0$。可对 $f$ 作 $\rho(G)$ 平均而仍有 $\mathcal L f=0$ 且为单位。由此得到 $\rho(G)$ 不变的形式级数 $F$，
$$
            F(0)=0,\qquad dF=f(W_1\,dw_2-W_2\,dw_1).            \tag{11}
$$
确实，右侧闭且不变，逐齐次次数积分即可。于是 $W(F)=0$，式 (6) 给 $F(x)=F(u)$，即使 $c$ 依赖横向变量仍然成立。若 $W\ne0$，则 $\operatorname{ord} F=1+\operatorname{ord}W$。

## 同时使用不同厚度

取反例子列，若为非挠情形，沿用该节的 $b=1$ 及 $F$。挠情形将 (11) 的阶取为固定整数 $b$，或取趋于无穷的子列，$W=0$ 时把阶算作无穷。在后一种子列上重设 $b=1$。现在 $b$ 已固定，任取正整数 $M$，同时考虑 $k=2,4,\ldots,2^M$。在阶趋于无穷的子列上，取对象充分靠后使 $\operatorname{ord}W\ge2^M$，改取 $F=w_1$，即 $\rho$ 的特征坐标。此时 (6) 在这些截断阶上为恒等。

在挠情形令 $\mathfrak m=(w_1,w_2)$，取
$$
                 J_k=(F,\mathfrak m^{bk})\subset R=\mathbf C[[w_1,w_2]].
$$
它们经 $u$ 和 $x$ 代入给出同一理想，由 (6) 和 (11) 看出，并且群不变。非挠情形用前述 $(F,I^k)$，在每张图以 $F$ 和另一生成元为 $w_1,w_2$，对应 $b=1$ 的同一模型。下文记在 $X$ 上所得的理想为 $\mathcal J_k$。

说明有限阶粘合与下降。理想含 $I^{bk}$，$l$ 次幂含 $I^{bkl}$，故只需有限阶邻域。对任一 $l\ge1$，局部商按 $I$ 过滤的第 $j$ 层为
$$
                 \mathcal O_{\widetilde E}\otimes_{\mathbf C}
                        \operatorname{gr}^j_{\mathfrak m}(R/J_k^l)
                                                               \tag{12}
$$
的局部形式。非挠时去掉覆盖符号。该式只需要 $I$ 的两个生成元构成正则序列。在闭点完备环中取约化支撑上的一个参数 $s$，使 $(s,w_1,w_2)$ 的像为参数理想，允许该点是多支奇点。环境完备环对 $\mathbf C[[s,w_1,w_2]]$ 有限自由，因参数理想余长有限且环境为 Cohen–Macaulay。故对幂级数环中滤过商平坦换底即得 (12)。在有限阶上亦可由完备化忠实平坦得到。

挠情形可先在 $\widetilde D_{bk}$ 上取 $U$ 中理想所定义的闭子概形的概形闭包。它在各完备处正是指定的理想。事实上，闭包的商层无 $z$ 挠，指定的商层由 (12) 也无 $z$ 挠，且二者在反演 $z$ 后相同。闭包后完备仍无 $z$ 挠，故二者相同。由有限 étale 群覆盖的平坦下降得 $D_{bk}$ 上的理想，再取到 $X$ 的逆像即可。非挠情形的主方程按理想在各图上一致，可直接使用有限阶商。没有要求整个形式级数收敛。

分次过渡只用横向一次项。在挠情形是 $\exp(cY)$，另有与之交换的群作用 $\rho$。这些作用在 (12) 的横向向量空间保持同一完整旗，旗的各线因子在覆上过渡为恒等，群按特征作用。这里可先在齐次多项式上取表示，$J_k^l$ 的初始理想由流的线性部分保持，因为 $F$ 是首积分。在改用 $w_1$ 的情形 $Y=0$。上述旗在 $U$ 上定义后，各项可取商层无 $z$ 挠的延拓，同前一段的闭包论证，它们在完备处仍是给定的直和项。因此得到代数子丛旗，线商上的基由主部列粘合。下降以后各线因子在每个分支上次数为零。非挠情形下两条一次项线因子为 $L$ 及 $L^{-1}$，分次空间由相应单项式给出，结论相同。

在各模型中作横向线性换元 $(t,v)$ 使 $F(0,v)$ 恰为 $b$ 阶。正如[截断理想](formal-elliptic.md#截断理想)，
$$
      (F,t^{bk})\subset J_k\subset(F,t^k),\qquad
      \operatorname{length}(R/J_k^l)\le b^2 k\binom{l+1}2 .
$$
由 (2)、(12) 及上述零次线因子过滤，
$$
              h^0((\mathcal O_X/\mathcal J_k^l)(H))
                        \le q b^2 k\binom{l+1}2 .               \tag{13}
$$
这里 $q$ 是原曲线的次数，下降后不带覆盖次数。

取[固定的一对 jet 行列式](normalized.md#一个固定的行列式系统)，阶数 $J\asymp N$，行数 $R_*=\binom{J+3}3\ge\rho_0d$，$\rho_0>0$ 绝对。其两个无公共分量的除子 $P_1,P_2$ 交数为 $HP_1P_2=dR_*^2$。由 (13) 及[同时计算交重数](formal-elliptic.md#同时计算交重数)的换基求导法，两方程同时属于
$$
           \mathcal J_k^{\lceil A/\sqrt k\rceil},\qquad
                   A=\frac{R_*}{16}\sqrt{\frac{R_*}{b^2q}} .
$$
具体地，取 $l=\lfloor\sqrt{R_* /(b^2 k q)}/2\rfloor$，当 $M$ 固定且对象充分靠后时有 $l\ge2J$，(13) 右边不超过 $R_*/4$，故至少一半列在求导后仍属于 $\mathcal J_k^{l-J}$。对行列式的线性组合同时成立。

对每条约化分支 $C$ 取一般闭点，在环境完备环取横截 $s=0$，其中 $s$ 在 $C$ 上为局部参数。记 $E$ 沿 $C$ 的泛长度为 $\mu_C$。横截上的二维正则环对 $R$ 有限自由秩 $\mu_C$，因为模两横向生成元后的长度为 $\mu_C$。此长度以及 $P_1,P_2$ 交在横截上所得长度均等于各自的泛长度，可在一般点按约化支撑理想过滤后逐层模去 $s$ 验证。若使用 étale 覆，任选一个闭点提升，完备局部环不变。

因此两方程的横截理想包含于下列单项式理想经 $y\mapsto F,\ t\mapsto t$ 延拓的结果，
$$
            \bigcap_{k=2,4,\ldots,2^M}
                        (y,t^k)^{\lceil A/\sqrt k\rceil}
                                  \subset \mathbf C[[y,t]] .
$$
总的有限自由秩为 $b\mu_C$，有限交与该换底相容。每个 $k$ 排除的单项式 $y^i t^j$ 可取
$$
          0\le i<A/(4\sqrt k),\qquad
                   A\sqrt k/4\le j<A\sqrt k/3 .
$$
矩形两两不交，且最终各有至少 $A^2/96$ 个整点。故沿 $C$ 的交重数至少 $b\mu_C M A^2/96$。按 $HC$ 求和得
$$
            dR_*^2\ge\frac{b q M A^2}{96}
                      =\frac{M R_*^3}{96\cdot16^2 b}.
$$
在固定 $b$ 后原可取 $M>96\cdot16^2 b/\rho_0$，得矛盾。于是 (1) 成立。

# 从对称微分的结式控制第二 Chern 数

本次证明由 [OpenAI, Uniform indices for semi-log-canonical log Calabi–Yau pairs, §4, (4.2)](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/uniform-slc-index.pdf#page=10) 的对角线构造启发。下文给出两点 jet 行列式的直接构造，故连论文的上述中间结论也可以省去。结式、绝对导数和 Chern 数推导为本次工作，已作同端纸面交叉核查。

## 结论

设 $X$ 是[题定](../../../problem.md)的光滑三维簇。$h$ 是 ample 有理除子，在某个点 $\varepsilon(h;x)>s>0$。可取 $C=8/s$，存在 $X$ 的一个真闭子集 $W$，满足

1. 若整曲线 $\gamma$ 不包含在 $W$ 中，记 $f:\bar\gamma\to X$ 为其正规化映射，则
$$
 \mu_{\max}(f^*T_X)\le 2C h\gamma .                            \tag{1}
$$
2. $W$ 的全部二维不可约分支 $P$ 之和满足
$$
 \boxed{\quad\sum_P P\ \preceq\ 648 C h .\quad}                \tag{2}
$$
这里 $D\preceq D'$ 表示 $D'-D$ 在实线性等价下有有效代表。若 $W$ 无二维分支，则对任一 nef 类 $A$，
$$
 \boxed{\quad c_2(X)A\le24C^2 h^2 A .\quad}                   \tag{3}
$$

特别地，若 $\rho(X)=1$、$H$ 生成模挠 Picard 群且 ample，记 $d=H^3$、$c=c_2(X)H$，则有绝对常数 $C_0$ 使
$$
 \boxed{\quad c\le C_0 d^{1/3} .\quad}                       \tag{4}
$$
不假定 Ricci-flat 直径有界。故由[第三 Chern 数界](chern.md#结论)得到秩一对象的 $|e(X)|$ 和 $b_3(X)$ 的一致上界。在 $e(X)\ne0$ 时还知 $c$ 与 $d^{1/3}$ 在两个方向上都可比。这没有给出 $d$ 的上界。

## 两点 jet 行列式

约定
$$
 p:Y=\mathbf P_{\rm lines}(T_X)\to X,\qquad
 \mathcal O_Y(-1)\subset p^*T_X,\quad \zeta=c_1(\mathcal O_Y(1)).
$$
下证存在 $m$ 可被六整除，正有理数 $C'<8/s$，及截面子系
$$
 V_m\subset H^0(Y,\mathcal L),\qquad
 \mathcal L=\mathcal O_Y(m)\otimes p^*\mathcal O_X(mC'h),
 \qquad p_*\mathcal L=\operatorname{Sym}^m\Omega_X^1\otimes\mathcal O_X(mC'h),
                                                                    \tag{5}
$$
它在某个稠密开集上每个完整射影平面纤维上无基点。这不要求在该开集上生成整个推前向量丛。

取充分可除的大整数 $a$，令 $L=ah$，并取 $q=\lfloor as/2\rfloor$。则 $L$ 分离 $x$ 的 $2q+1$ 阶 jet。事实上 $2q+4<a\varepsilon(h;x)$，在 $x$ 的吹起上 $\pi^*L-(2q+4)E_x$ ample，用 $K_{\widetilde X}=2E_x$ 与 Kodaira 消没即得。记
$$
 N=\operatorname{rk}J^q L=\binom{q+3}3,\qquad
 M=\sum_{k=0}^q(k+1)(q-k+1)^2
   =\frac{(q+1)(q+2)^2(q+3)}{12}=\frac{N(q+2)}2 .
$$
因为 $K_X\simeq\mathcal O_X$，过滤层给出 $\det J^qL\simeq L^{\otimes N}$。对任取的 $2N$ 个 $L$ 截面，在 $(x_1,x_2)$ 作两组 $q$ 阶 jet 的评价并取行列式。这给出 $X\times X$ 上 $L^{\otimes N}\boxtimes L^{\otimes N}$ 的截面。

每个这样的行列式沿对角线消失到至少 $M$ 阶，且对任意 $0\ne v\in T_xX$，可选 $2N$ 个截面使其 $M$ 阶首项在 $v$ 上非零。为核对，固定任意第一点和它的非零切向量，选局部坐标使其方向为 $e_1$，并令第二点取第一点加 $z e_1$。平凡化 $L$，用偏导作为评价行。按横向偏导的二元多重指标 $\beta$ 分块。若 $|\beta|=k$，令 $r=q-k+1$。此块在每点的纵向偏导阶为 $0,\ldots,r-1$。把第二点的各行在第一点作 Taylor 展开。与第一点的 $r$ 行作外积后，任一非零项的另 $r$ 个纵向阶必须互异且至少为 $r$。故最低可能的 $z$ 阶为
$$
 \sum_{i=r}^{2r-1}i-\sum_{i=0}^{r-1}i=r^2 .
$$
等号项给出第一点处纵向偏导从 $0$ 到 $2r-1$ 的外积乘非零常数。该常数非零也可在次数小于 $2r$ 的一元多项式上取两点 $0,1$ 验证，两个 $r$ 重零点迫使多项式为零。各块相加计阶即 $M$。这一检验遍历每点的所有切方向，故局部坐标差的全部低于 $M$ 次的齐次系数为零，确实属于 $I_\Delta^M$。在上述好点 $x$，等号项所需的全部偏导都不同，且总阶至多 $k+2r-1\le2q+1$，由 jet 分离可同时使外积非零。

将行列式模 $I_\Delta^{M+1}$，得到 $\operatorname{Sym}^M\Omega_X^1\otimes L^{\otimes 2N}$ 的截面。它们在 $p^{-1}(x)$ 上无基点，因真性在一个稠密开集上的全部纤维均如此。取六次幂即可用 $m=6M$ 和
$$
 C'=\frac{2Na}{M}=\frac{4a}{q+2}<\frac8s
$$
得到 (5)。这一步与下面的结式构造只需在一个对象上取一次 $a,q,m$，不需要这些整数一致有界。

## 斜率过大强迫总消失阶

记 $b=m/6$。定义 $W$ 为 $Y$ 上 $V_m$ 的所有截面同时消失到至少 $b$ 阶的闭集在 $X$ 上的像。这里取光滑五维簇上的总阶，包括底方向。此集由全部 $b-1$ 阶 jet 的零点定义，投影真，且由 (5) 知 $W\ne X$。

若 (1) 失败，令 $T=f^*T_X$，$\lambda=\mu_{\max}(T)>2C h\gamma$。取 $F\subset T$ 为 Harder–Narasimhan 首项，是斜率 $\lambda$ 的半稳定子丛。因为 $\deg T=0$ 且秩三，$\mu_{\max}(T^\vee)\le2\lambda$。考虑
$$
 g:\mathbf P_{\rm lines}(F)\to Y,\qquad
 p_F:\mathbf P_{\rm lines}(F)\to\bar\gamma .
$$
对 $0\le j<b$ 证明
$$
 H^0\big(\mathbf P(F),g^*(\operatorname{Sym}^j\Omega_Y^1\otimes\mathcal L)\big)=0.
                                                                    \tag{6}
$$
由相对余切列作过滤，含 $k$ 个相对因子的层使用
$$
 \Omega^1_{Y/X}\hookrightarrow\mathcal O_Y(-1)\otimes p^*\Omega_X^1 .
$$
故拉回后该层嵌入
$$
 \mathcal O_{\mathbf P(F)}(m-k)\otimes
 p_F^*((T^\vee)^{\otimes j}\otimes f^*\mathcal O_X(mC'h)),\qquad 0\le k\le j.
$$
正特征的问题在此不存在。特征零光滑曲线上张量积及对称幂保持半稳定性，故该丛的推前具有最大斜率至多
$$
 -(m-k)\lambda+2j\lambda+mC' h\gamma
 \le(-m+3j)\lambda+mC h\gamma<0.
$$
这证明 (6)。对主部层的短正合列归纳，$H^0(\mathbf P(F),g^*J_Y^{b-1}(\mathcal L))=0$。所以拉回的全部绝对 jet 为零，$g(\mathbf P(F))$ 落在上述总消失阶集合中，$\gamma\subset W$。这个论证不需要曲线的正规化映射处处浸入。

## 结式的局部重数

以下给出所需的局部事实。设 $R=\mathbf C[[z]]$，$G_1,G_2,G_3$ 为 $R$ 上次数 $m$ 的三元齐次式，泛纤维没有共同零点。在特殊纤维的某一点，用仿射坐标 $u,v$ 把该点移到原点，假定三个式子都在 $(z,u,v)^b$ 中，$1\le b\le m$。则
$$
 \operatorname{ord}_z\operatorname{Res}(G_1,G_2,G_3)\ge b^3 .        \tag{7}
$$

先向每个式子独立加上一般的常系数次数 $m$ 齐次式，要求加项在特殊点消失到 $b$ 阶。这个参数空间包括不作改动的零参数。扰动后的式子仍满足总阶条件。特殊纤维的可用系统在指定点外自由，故三个一般式子的共同零点只有该点，前两个的交有限。泛纤维无共同零点的条件仍在参数空间的稠密开集成立，可用原来不为零的某个结式系数见之。若 (7) 对一般扰动成立，则结式中 $z^j$ 在 $j<b^3$ 的各个系数作为参数多项式恒零，取零参数即证明所求。这一步容许原特殊纤维的公共零点不孤立。

现在指定点是唯一共同零点且前两式交有限。选无穷远直线避开前两式在特殊纤维的交。前两式在 $\mathbf P^2_R$ 的交是次数 $m^2$ 的有限平坦完全交，可由真拟有限及完全交的 Cohen–Macaulay 性得到。其上第三式在仿射平凡化下的乘法行列式，等于三元结式乘一个单位。这也可直接看作 Poisson 公式。前两式有 $m^2$ 个不同交点时，作为第三式系数的多项式，结式的零集是这 $m^2$ 个评价超平面之并，次数也是 $m^2$，故是评价之积乘常数。以无穷远线方程的 $m$ 次幂作第三式，乘法行列式为一，结式在当前开集处处非零。以此定出常数后，恒等式按前两式系数延拓至所有不在无穷远相交的情形。

因此结式阶数就是三式共同零概形的长度。令 $A=\mathbf C[[z,u,v]]$，$\mathfrak m$ 为其极大理想。三式在 $A$ 中生成参数理想 $I\subset\mathfrak m^b$。它们构成正则序列，因而
$$
 \binom{j+2}{3}\operatorname{length}(A/I)
 =\operatorname{length}(A/I^j)
 \ge\operatorname{length}(A/\mathfrak m^{bj})=\binom{bj+2}{3}.
$$
令 $j\to\infty$ 即得 (7)。

## 除子代价

取 $V_m$ 中三个一般截面。由 (5)，在一个固定好纤维上三者可取到没有共同零点。因此逐纤维三元结式给一个非零截面 $R_m$。它对每个式子的系数齐次次数为 $m^2$，换元的行列式权为 $m^3$。后一权重也由相对不变性及纯量矩阵代入得到。因 $K_X\simeq\mathcal O_X$，使用保体积标架即知
$$
 R_m\in H^0(X,\mathcal O_X(3m^3 C'h)).
$$
在任一二维分支 $P\subset W$ 的一般光滑点取光滑横截曲线，避开结式零除子的其它分支。横截曲线上的消失阶即 $\operatorname{ord}_P R_m$。由 $W$ 的定义，在此点上方存在一个所有截面总阶至少为 $b$ 的射影方向。限制到横截曲线上的射影丛后，仍有这个总阶，故由 (7)
$$
 \operatorname{div} R_m\ge b^3\sum_P P .
$$
除以 $b^3$，再用 $C'<C$ 即得 (2)。

## 从曲线到 Chern 数

若 $W$ 无二维分支，取一张一般很 ample 曲面 $S\subset X$，使其不含 $W$ 内任何一维分支。则
$$
 (\zeta+2Cp^*h)|_{p^{-1}(S)}\quad\text{nef}.
$$
确实，垂直曲线上此类为正。对非垂直整曲线，正规化后得到 $S$ 上某条整曲线 $\gamma$ 的正规化的有限覆，及一条嵌入 $T_X$ 拉回的重言线子丛。特征零曲线上有限覆按次数缩放最大斜率，故 (1) 给出非负交数。用射影丛公式
$$
 p_*\zeta^2=1,\qquad p_*\zeta^3=0,\qquad p_*\zeta^4=-c_2(X),
$$
可知
$$
 0\le(\zeta+2Cp^*h)^4 p^*S=24C^2 h^2 S-c_2(X)S .
$$
对任意 ample 整类取高次一般成员，再由连续性得 (3)。

## 秩一及更一般的应用

在秩一原始情形，取有理数 $u$ 满足 $1\le u^3d\le2$，置 $h=uH$。由[小面积纤维化判据](seshadri.md)，很一般点有 $\varepsilon(h;x)>1/16$。若有二维分支，(2) 会给
$$
 d\le H^2P\le648 C u d\le648\cdot 2^{1/3} C d^{2/3}.
$$
故 $d>2(648C)^3$ 时可以用 (3)，得 $c\le24\cdot 2^{2/3}C^2 d^{1/3}$。剩余有限个整数 $d$ 上由[线性界](core.md#几何准备) $c\le10d+36$，故 (4) 成立。

同理，固定任意 $\eta>0$，对没有椭圆纤维化的任意秩光滑 $X$ 和 ample 整 $H$，若 $l=\min H^2P\ge\eta d$，则取 $s<\eta^{1/3}/(3K^{2/3})$，相同证明给出
$$
 c_2(X)H=O_\eta(d^{1/3}) .                                  \tag{8}
$$
这个估计的常数不依赖该光滑模型。结论在[曲线总数](mass.md#秩一的限径应用)中的作用，是把秩一限径时的小面积曲线计数推广到不设直径界的秩一对象。

(5) 的另一来源是把前述 OpenAI 论文 (4.2) 的大倍数系统限制在对角线吹起的例外除子上。那条路线给更大的常数，且需要核对论文中的对数典范阈值和 ample 模型步骤。文中采用的行列式证法不依赖这些步骤。

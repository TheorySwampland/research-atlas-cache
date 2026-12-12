# 有理纤维化的底曲面与 Hodge 丛

设 $X$ 是[题定](../../../problem.md)的光滑三维簇，存在到曲面的支配有理映射，其光滑射影一般纤维模型是几何连通的属 $g\ge2$ 曲线。本节给出一个底曲面上的有理铅笔，其一般成员上的 Hodge 丛次数只依赖于 $g$。这是本次纸面推导，待独立复核。这里没有假设原有理映射在 $X$ 上正则，也没有从一族多重覆盖 $X$ 的有界属曲线直接推断存在这样的有理映射。

## 模型与结论

取光滑射影模型
$$
 X\xleftarrow{\ p\ }Y\xrightarrow{\ f\ }B,
$$
其中 $p$ 双有理，$B$ 是光滑曲面，$f$ 是连通纤维满射。可令 $f$ 在 $B$ 上某个简单正规交叉除子的补集上光滑。先取光滑纤维化的稠密开集，再解消底的边界、取主分支且在该开集上不作修改地解消总空间即可。记
$$
 E=f_*\omega_{Y/B},\qquad \lambda=c_1(\det E),\qquad
 M_0=g(g+1)/2,\qquad M=M_0+4g .
$$

则 $B$ 有理，并有到 $\mathbf P^1$ 的有理铅笔，一般成员 $\Gamma$ 是光滑有理曲线，$\Gamma^2\in\{0,1\}$。它是无基点线性系的一般成员，满足
$$
 0\le \lambda\Gamma\le 11M .                                  \tag{1}
$$
$S=f^{-1}(\Gamma)$ 是光滑连通曲面，并且对 $f_\Gamma:S\to\Gamma$ 有
$$
 (f_\Gamma)_*\omega_{S/\Gamma}=E|_\Gamma,\qquad
 p_g(S)\le\lambda\Gamma .
$$
若取直线铅笔，它本身有一个基点。选一般铅笔使基点处 $f$ 光滑，解消到 $\mathbf P^1$ 的复合映射后，一般纤维仍与此 $S$ 双有理。此处的属界可供[一般型曲面铅笔](pencil.md)使用。

## 两个交数

固定 $X$ 上的 ample 类 $H$，令 $N=f_*((p^*H)^2)$，看成 $B$ 上的曲线数值类。对非零有效除子 $D$ 有 $ND\ge0$，因为 $f^*D$ 有效且 $p^*H$ nef。因此在光滑曲面上 $N$ 也是 nef 类。下面证
$$
 NK_B<0,\qquad N(M_0K_B+\lambda)\le0 .                       \tag{2}
$$

在 $X$ 上 $p$ 同构的余维一开集，用 $f$ 的二阶外微分得非零映射
$$
 \mathcal O_X(p_*f^*K_B)\longrightarrow\Omega_X^2\simeq T_X.
$$
它延拓过余维至少二的补集。取 $H$ 类的 Ricci-flat 度量。切丛的 Hermite–Einstein 斜率为零，故左端斜率 $NK_B\le0$。若等号成立，先饱和，再用多重稳定性的等号情形得到一个平行的秩一子丛 $L\subset T_X$。具体地，饱和不能增加次数到正值，且秩一饱和子层是自反线丛。零斜率的包含给直和因子，连接保持该因子。其诱导曲率是零，因为 Kähler 曲率的对称性与平行正交分裂使混合曲率消失，而该秩一因子的 Ricci 曲率也为零。

在一般纤维的稠密开处，$L$ 是纤维的切方向。该纤维在 $X$ 中的像的正规化就是原光滑一般纤维。正规化映射的微分处处取值于 $L$，所以在正则一维叶状结构的每个局部坐标盒中，分支属于同一局部叶片。各个约化的曲线像芽光滑，正规化无分歧。于是该纤维的切丛为 $L$ 的拉回，次数零，与 $g\ge2$ 矛盾。此证法无需 $\rho(X)=1$。

由 [Fujino, Theorem 3.6](https://arxiv.org/pdf/1503.06503#page=13) 取空边界可知 $R^i f_*\omega_{Y/B}$ 局部自由。对 $E$ 的局部标架取相对 Wronskian 行列式，给非零态射
$$
 f^*\det E\longrightarrow\omega_{Y/B}^{\otimes M_0}.
$$
为检验跨奇异纤维的正则性，取局部相对典范标架 $\eta$。若 $u,v$ 为底局部坐标，定义正则导子 $\partial$ 使
$$
 (\partial h)\,\eta=(d f^*u\wedge d f^*v\wedge dh)
                             \otimes (du\wedge dv)^{-1}.
$$
此表达式与底坐标无关，且 $\partial$ 消去底函数。把局部标架的像写成 $h_j\eta$，所需 Wronskian 为
$$
 \det(\partial^{\,i}h_j)_{0\le i<g,\,1\le j\le g}\,\eta^{M_0}.
$$
更换 $\eta$ 只产生三角行变换及抵消的对角因子。一般光滑纤维上的典范微分线性无关，特征零保证行列式不恒零，也可在一点选消失阶互异的标架取首项。于是在 $Y$ 上 $M_0K_Y-f^*(M_0K_B+\lambda)$ 线性等价于有效除子。因 $K_X\sim0$，有 $(p^*H)^2K_Y=0$，所以得到 (2) 后式。特别地
$$
 N(K_B+\lambda/M)<0.                                         \tag{3}
$$
同时 $K_B$ 非伪有效，且 $q(B)\le q(Y)=0$。由光滑射影曲面的分类，$B$ 有理。

## 可控系数的半正部分

这里需要一个比弱正性更具体的分解
$$
 \lambda=P+A,\qquad P\ {\rm nef},\qquad
 A\ge0,\quad \operatorname{coeff}(A)\subset[0,g].              \tag{4}
$$
等式可取为有理线性等价。由 [Fujino, Theorem 3.7](https://arxiv.org/pdf/1503.06503#page=14) 有光滑射影曲面的支配泛有限态射 $\tau:B'\to B$，使 $Y\times_B B'$ 的主分支的光滑射影解消 $Y'$ 上，对于 $f':Y'\to B'$，层 $E'=f'_*\omega_{Y'/B'}$ 局部自由且 nef。记 $r:Y'\to Y$。只须在 $B$ 的余维一上计算，故可去掉有限点使 $\tau$ 有限平坦，并令 $R$ 为此处的分歧除子。按一般纤维的自然识别，有
$$
 \tau^*E(-R)\ \subset\ E'\ \subset\ \tau^*E .                  \tag{5}
$$
第一项来自通常顶形式沿 $r$ 的拉回，然后除以 $\omega_{B'}$。第二项来自沿 $r$ 的顶形式迹
$$
 \tau_*(E'\otimes\omega_{B'})\longrightarrow E\otimes\omega_B .
$$
对有限态射作对偶伴随，右侧的 $\tau^!$ 是 $\tau^*E\otimes\omega_{B'}$，给出所写包含。这里顶形式迹可在 Stein 分解后先用光滑源到正规像的典范层迹，再用有限迹。在一般点，这一伴随映射对应于域扩张的迹配对，因此与第一项所用的自然识别一致。

令 $n=\deg\tau$，$P=\tau_*c_1(\det E')/n$，此处在完整曲面上推前。对有效曲线 $C$，$\tau^*C$ 有效，故 $PC\ge0$。由 (5)，差 $A$ 在每条素曲线 $D$ 上的系数介于 $0$ 与
$$
 \frac gn\sum_{D'\mapsto D} [k(D'):k(D)](e_{D'}-1)
 \ \le\ g
$$
之间，其中 $e_{D'}$ 为分歧指数。映到点的曲线不贡献。这证明 (4)，并未要求原 $E$ 在整个底上 nef。

## 保留 Du Val 奇点的曲面收缩

置 $\Delta=A/M$，所有系数至多 $1/4$。由 (3)，
$$
 D=K_B+\Delta+P/M
$$
非伪有效。以下仅用普通曲面收缩，逐步选择 $D$ 的推前为负的射线。记当前模型为 $T$，$h:B\to T$，各类以 $T$ 为下标表示推前。归纳中 $T$ 只有 Du Val 奇点。$P_T$ 仍 nef，因为在 $\mathbf Q$-factorial 曲面上有效曲线作为 $\mathbf Q$-Cartier 除子拉回仍有效。每次双有理收缩后，以相容典范除子代表书写，有
$$
 D=h^*D_T+F_h,\qquad F_h\ge0\ \text{为例外有理除子}.           \tag{6}
$$
这由每步负交数及例外交矩阵负定得到。因此 $D_T$ 仍非伪有效，且存在 $D_T$ 为负的 $(K_T+\Delta_T)$-负极端射线。锥与收缩使用 [Fujino, Minimal model theory for log surfaces, Theorems 3.2、3.3](https://www.math.kyoto-u.ac.jp/~fujino/logsurface26.pdf#page=9) 的 $\mathbf Q$-factorial 情形，毋须对推前的边界另加 log canonical 假设。

设本步收缩双有理。令 $a:U\to T$ 是极小解消，$b:B\to U$ 为诱导态射，$P_U=b_*P$ 仍 nef。写
$$
 a^*D_T=K_U+\Theta+P_U/M,\qquad
 \Theta=a^*\Delta_T+(a^*P_T-P_U)/M .
$$
$U$ 到 $T$ 为 crepant，且 $a^*P_T-P_U$ 是与每条例外曲线非正交的例外除子，故有效。再将 (6) 推至 $U$，得到
$$
 0\le\Theta\le b_*\Delta,\qquad \operatorname{coeff}(\Theta)\subset[0,1/4].
$$
令 $C$ 是所缩曲线在 $U$ 上的严格变换。它的自交为 $-k<0$，因为它在复合双有理态射中例外。伴随给
$$
 0>(a^*D_T)C\ge 2p_a(C)-2+3k/4 .
$$
所以 $C$ 是光滑有理曲线，$k\le2$。从 $U$ 到下一模型的全部例外曲线都是光滑有理的 $(-1)$ 或 $(-2)$ 曲线。若有 $(-1)$ 曲线，先在解消上吹下它。余下例外曲线仍构成负定矩阵，故与它相交的 $(-2)$ 曲线至多只在一个点横截一次，且不会有相交的两条 $(-1)$ 曲线。于是余下曲线仍光滑有理，自交属于 $\{-1,-2\}$。重复至极小解消，其例外部分仅余负定的 $(-2)$ 配置，给出 Du Val 奇点。归纳成立。

## 取铅笔

每次双有理收缩降低 Picard 数。末端收缩的像要么是曲线，要么是点。

* 若像是曲线，则是 $\mathbf P^1$。一般纤维 $\Gamma_T$ 避开奇点及先前例外曲线的像，且 $K_T\Gamma_T<0$，所以是光滑有理曲线。其在 $B$ 上的拉回 $\Gamma$ 满足 $\lambda\Gamma<2M$。
* 若像是点，则 $\rho(T)=1$，$-K_T$ ample。在极小解消 $U$ 上，$-K_U$ nef-big，$K_U^2$ 为正整数。因 $U$ 有理，$\rho(U)=10-K_U^2\le9$，故 $a$ 至多有八条例外曲线。将 $U$ 吹下到极小有理曲面，取直线系或有理直纹的纤维系的一般成员拉回，得光滑有理曲线 $G$，其中 $G^2\in\{0,1\}$ 且 $-K_UG\le3$。若 $U$ 的极小模型为 $\mathbf P^2$，选一般直线铅笔。对每条 $a$-例外曲线 $E_0$，Hodge 指标给
  $$
  0\le E_0G\le
  \sqrt{2\bigl((K_UG)^2/K_U^2-G^2\bigr)}\le\sqrt{18}<5 .
  $$
  取 $G$ 避开 $b$ 的例外曲线的像，$\Gamma=b^*G$。上节的 $b_*\Delta-\Theta$ 只支撑于 $a$ 的例外曲线上，每项系数至多 $1/4$。因为 $D_T$ 反 ample，
  $$
  \begin{aligned}
  \lambda\Gamma/M
    &=(a^*D_T)G-K_UG+(b_*\Delta-\Theta)G\\
    &\le 3+8\cdot 4/4=11 .
  \end{aligned}
  $$
  这个修正容许 $G$ 穿过 Du Val 解消曲线。

两种情形都由 (4) 及 $\Gamma$ 移动知 $\lambda\Gamma\ge0$，证明 (1)。这里所取都是无基点系的一般曲线，故 $S=f^{-1}(\Gamma)$ 由 Bertini 光滑，由纤维连通而连通。把 $\omega_{Y/B}$ 沿 $S$ 限制，再推到 $B$。由 $R^1f_*\omega_{Y/B}$ 局部自由，乘 $\Gamma$ 的方程单射，故 $E|_\Gamma=(f_\Gamma)_*\omega_{S/\Gamma}$。此丛在光滑射影曲线 $\Gamma$ 上 nef，使用 [Fujino, Theorem 3.1](https://arxiv.org/pdf/1503.06503#page=12) 的曲线半正性，或在曲线上重复 (5) 的泛有限覆盖论证。因 $\Gamma\simeq\mathbf P^1$，分裂为非负次数线丛的直和。张量 $\omega_\Gamma$ 后取截面即得 $p_g(S)\le\lambda\Gamma$。

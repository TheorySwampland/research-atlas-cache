# 乘积上高重数子簇的归一化次数总和

本次推导，atlas-56。沿用[多点 jet](incidence.md)的记号，$X$ 是[题定](../../../problem.md)的光滑三维簇，$\rho(X)=1$，$H$ 是模挠的 ample 正生成元。置
$$
 d=H^3,\qquad k=d^{1/3},\qquad F=X^r,\qquad n=3r,\qquad
 H_i=\operatorname{pr}_i^*H,\qquad L=L_r=\sum_i H_i .
$$
由[低次曲线外的局部正性](normalized.md#一个固定的行列式系统)取绝对常数 $\eta,\sigma>0$，记
$$
        U=X\setminus\bigcup_{HC\le\eta k}C,\qquad
        \varepsilon(H;x)\ge\sigma k\quad(x\in U).
$$
所去掉的是有限条整曲线。实际上下面可用满足该 Seshadri 下界的任一开集 $U$，常数允许依赖 $\sigma$。

## 定理

固定正整数 $r$ 及实数 $B,\delta>0$。设 $D$ 是 $F$ 上的有效 Cartier 除子，$Bk^3L-D$ 为 nef。当 $k$ 足够大时，存在有限个真整子簇 $W\subset F$ 满足

* 每个 $W$ 都遇 $U^r$，且 $\operatorname{ord}_W D\ge\delta k^4/(2(n+2))$。
* 对任何遇 $U^r$ 且 $\operatorname{ord}_T D\ge\delta k^4$ 的整子簇 $T\subset F$，存在一个所选 $W$ 含 $T$。
* 有一致的总和界
$$
             \boxed{\qquad
        \sum_W \frac{L^{\dim W}W}{k^{\dim W}}\le C_{r,B,\delta}.
                    \qquad}                                   \tag{1}
$$

这里 $\operatorname{ord}$ 为环境光滑簇上在相应泛点的极大理想阶。允许 $T$ 是闭点。每一项有只依赖 $r,\sigma$ 的严格正下界，所以所需 $W$ 的条数一致有界。对 $W$ 的坐标投影未作占优假设。结论控制一批覆盖高重数集合的子簇，未断言对其中所有更小的子簇也有同一个次数界。

## 横向符号的转化

对充分大的 $q$，在 $U$ 的每点有由全局截面给出的满射
$$
        \mathcal O_X^{\oplus N_q}\longrightarrow
                 \operatorname{Sym}^q T_X(t_q H),
        \qquad 0\le t_q\le C q/k                                  \tag{2}
$$
其中 $C$ 绝对，$q$ 的下限可依赖 $X,H$。具体地，在[两点 jet 行列式](resultant.md#两点-jet-行列式)中取 $h=H$、$s=\sigma k/2$，所取的同一对整数 $a,j$ 可用于每个 $x\in U$。全部首项构成的线性系在这些点上方的完整射影平面均无基点。由[对称幂的生成](high-degree.md#从很一般点到余维一)，对充分大的 $q$，$\operatorname{Sym}^q\Omega_X^1$ 以 $O(q/k)$ 的 $H$ 扭转在整个 $U$ 生成。该证明逐点取三个无公共射影零点的形式，低阶余项只需有限个固定的整体生成扭转，故这里保留整个 $U$。最后取商
$$
  \operatorname{Sym}^q\Omega_X^1\otimes\operatorname{Sym}^q\Omega_X^1
       \longrightarrow \operatorname{Sym}^q(\bigwedge^2\Omega_X^1)
       \simeq\operatorname{Sym}^q T_X .
$$
映射由 $\alpha^q\otimes\beta^q\mapsto(\alpha\wedge\beta)^q$ 极化得到。在三维每个二形式可分解，纯幂张成，故满射。这证明 (2)。

取两个正整数 $a<b\le\lceil\delta k^4\rceil$，写 $g=b-a$ 及
$$
                       Z_s=\{x\in F:\operatorname{ord}_xD\ge s\}.
$$
这些集合是闭的。现取任一整子簇 $V\subset F$，遇 $U^r$ 且 $e=\operatorname{ord}_V D<a$。记 $\deg_L V=L^{\dim V}V$。下证存在正整数 $j$ 以及 $V$ 上的一个有效 Cartier 除子，按循环写为 $\sum_i n_i V_i$，使
$$
 \begin{aligned}
       \sum_i n_i\deg_L V_i&\le C_1 j k^3\deg_L V,\\
       \sum_{i:V_i\supset W} n_i\operatorname{mult}_W V_i
           &\ge j g\operatorname{mult}_W V
                  &&(W\subset V,\ W\subset Z_b).
 \end{aligned}                                                  \tag{3}
$$
其中 $W$ 为整子簇，$\operatorname{mult}_W V$ 指 $\mathcal O_{V,\eta_W}$ 对其极大理想的 Hilbert–Samuel 重数，$C_1$ 仅依赖 $B,\delta,\sigma$。同一次切割用于所有这些 $W$。

以 $D$ 的典范截面取 $e$ 阶绝对 jet 并限制到约化的 $V$。低于 $e$ 阶者均在 $V$ 上为零，故由主部列得非零截面
$$
                  s\in H^0\big(V,
        (\operatorname{Sym}^e\Omega_F^1\otimes\mathcal O_F(D))|_V\big).
$$
这里取环境丛的限制，允许 $V$ 奇异。$W\subset Z_b$ 时，局部方程在 $\eta_W$ 处属于 $\mathfrak m_{F,\eta_W}^b$，求至多 $e$ 次导数后再限制到 $V$，系数落在 $\mathfrak m_{V,\eta_W}^{\,b-e}$。所以 $s$ 对所有这些 $W$ 同时消失到至少 $g$ 阶。

在余切丛直和的对称幂分解中，取 $s$ 的一个非零多次数分量，设各次数为 $e_h$，$\sum_h e_h=e$。将它在各因子的对称代数内同时取 $j$ 次幂，得
$$
           \left(\bigotimes_h\operatorname{pr}_h^*
                     \operatorname{Sym}^{j e_h}\Omega_X^1\right)|_V
                               \otimes\mathcal O_V(jD)
$$
的非零截面，因为在 $V$ 的函数域上这是多项式的乘幂。取 $j$ 足够大，使 (2) 可用于各个正的 $j e_h$，零次按平凡丛、零扭转处理。用 (2) 的截面收缩，可选到在 $V$ 泛点非零的标量截面，线丛为
$$
           \mathcal O_V\left(jD+\sum_h t_{j e_h}H_h\right).
$$
它沿每个上述 $W$ 消失至少 $jg$ 阶。其零除子给出 (3) 的第一式，因为
$$
           t_{j e_h}\le Cje/k\le C(\delta+1)jk^3
$$
且 $Bk^3 L-D$ 为 nef。此处也包括 $e=0$，这时直接使用 $D$ 的限制即可。

为得 (3) 第二式，置 $A=\mathcal O_{V,\eta_W}$、$\mathfrak m=\mathfrak m_A$，记局部方程为 $f\in\mathfrak m^{jg}$。对 $u>jg$ 有
$$
  \operatorname{length}A/(\mathfrak m^u,f)\ \ge\
         \operatorname{length}A/\mathfrak m^u
             -\operatorname{length}A/\mathfrak m^{u-jg}.
$$
这是因为乘 $f$ 模 $\mathfrak m^u$ 的像由右边第二个商满射给出。比较 Hilbert–Samuel 多项式首项得 $e_{\mathfrak m}(A/fA)\ge jg\,e_{\mathfrak m}(A)$。此处 $V$ 整，$f$ 非零且非单位，故维数恰降一。由[重数的结合公式](https://stacks.math.columbia.edu/tag/0AZU)，左边正是 (3) 第二式的左边，闭点和零维商也适用。

## 所有分支的同时计重

在 $a,b$ 固定时，先只取同时为 $Z_a$ 与 $Z_b$ 不可约分支的 $W$，要求遇 $U^r$ 且有同一余维 $c$。记这一有限集为 $\mathcal W$。凡 $V$ 真包含其中至少一个 $W$，则必有 $\operatorname{ord}_V D<a$，否则 $W$ 不会是 $Z_a$ 的极大不可约子集。因此均可用 (3)。

由带权 $1$ 的 $F$ 开始。每一步对当前每个带权 $w_V$ 的 $V$，按 (3) 切成 $\sum_i n_i V_i$，给 $V_i$ 权重
$$
                         w_V\, n_i/(jg).
$$
$j$ 可随 $V$ 变化。只保留包含 $\mathcal W$ 中某个成员的分量，同一分量重复出现时将权重相加。共做 $c$ 步。由 (3) 第一式，每一步的带权总次数 $\sum_V w_V\deg_L V$ 至多变为前一步的 $C_1 k^3/g$ 倍。另一方面，对每个固定 $W\in\mathcal W$，由 (3) 第二式，
$$
                  \sum_{V\supset W}w_V\,\operatorname{mult}_W V
$$
每步均不减。初值为 $1$，终步只可能由 $W$ 自身贡献，且 $\operatorname{mult}_W W=1$。故终步每个 $W$ 的权重至少为 $1$，从而
$$
        \sum_{W\in\mathcal W}\deg_L W
          \le \left(\frac{C_1 k^3}{g}\right)^c
                \frac{(3r)!}{(3!)^r} k^{3r}.                 \tag{4}
$$
即使两个所需分支经过许多步才被分开，这个总和估计也只在终步分别计入它们。

## 选择覆盖

置 $Q=\lceil\delta k^4\rceil$，取
$$
                 a_i=\left\lfloor\frac{(i+1)Q}{n+2}\right\rfloor,
                    \qquad 0\le i\le n+1 .
$$
当 $k$ 充分大，$a_0$ 以及每个相邻差均至少 $\delta k^4/(2(n+2))$。对定理中的任一 $T$，由末项到首项依次取含 $T$ 的分支，使
$$
           W_0\supset W_1\supset\cdots\supset W_{n+1}\supset T,
              \qquad W_i\text{ 是 }Z_{a_i}\text{ 的不可约分支}.
$$
各项均在真闭集中，故必有一次相邻相等。于是把全部相邻阈值之间的共同分支中遇到 $U^r$ 者取并，就得到所需覆盖。对每个相邻阈值及每个余维用 (4)，再除以 $k^{n-c}$ 相加，即得 (1)。

最后，遇到 $U^r$ 的整子簇 $W$ 在其某个光滑点处有 $\varepsilon(L|_W;x)\ge\sigma k$。可对任一过该点的整曲线选一个非恒定坐标投影，原曲线的点重数不超过该投影推前循环在像点的重数，见[乘积局部正性](incidence.md#余维二及更高余维的整性下界)。由 Seshadri 常数的体积上界，$\deg_L W\ge(\sigma k)^{\dim W}$，零维时次数为 $1$。这完成条数的估计。

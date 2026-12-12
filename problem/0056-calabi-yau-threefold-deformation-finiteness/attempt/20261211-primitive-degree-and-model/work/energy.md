# 固定归一化面积下全部整曲线的统一条数界

本次证明，atlas-56。取[题定光滑三维簇](../../../problem.md)，$\rho(X)=1$，$H$ 是模挠的 ample 正生成元。置
$$
       d=H^3,\qquad k=d^{1/3},\qquad q=HC,\qquad h=H/k .
$$

**定理。** 任给实数 $A>0$，有只依赖 $A$ 的 $K_A,B_A$，使得一旦 $k\ge K_A$，则
$$
              \#\{C\subset X\text{ 整曲线}:hC\le A\}\le B_A .       \tag{1}
$$
因此在大次数假设下，任意给定的固定面积范围内，连扫出一个除子的族也不可能存在。这适用于所有亏格和所有奇点。下限 $K_A$ 是必要的量词，不能由 (1) 断言每个固定极化的所有曲线均孤立。

下文只需[高阶对称幂和局部正性](high-degree.md#从很一般点到余维一)中不使用倾斜稳定性的部分，以及[多点插值](incidence.md)、[高重数覆盖](multiplicity.md)。后两者通过只在极小归一化面积范围内的旧有限性起步，推理中没有预设 (1)。

## 一个排除高重数的判据

沿用上两文的 $F=X^r$、$H_i$、$L=\sum_i H_i$ 及开集
$$
         U=X\setminus\bigcup_{HC\le\eta k}C ,
      \qquad \varepsilon(H;x)\ge\sigma k\quad(x\in U).
$$
可取 $\eta,\sigma$ 为固定的绝对正数。[极小面积计数](normalized.md#定理)保证被删去的曲线条数有绝对上界。以下只考虑 $\eta k<q\le Ak$，从而 $C$ 的泛点在 $U$。

固定 $r\ge2$，置 $b=\lfloor k/(2r^{1/3})\rfloor$，$n_b=\binom{b+3}3$。取 $H$ 在 $r$ 个点的 $b$ 阶 jet 同时评价的最大子式的一般线性组合，记其除子为 $D\in |n_b L|$。它非零，因为由[多点定理](incidence.md#结论)在独立一般点满射。由 Bertini，其在基点集外光滑。故对任一没有坐标恒等的整子簇 $W\subset F$，若 $\operatorname{ord}_W D\ge2$，则至少有一个坐标投影不占优。否则同一多点定理保证在 $W$ 一般点评价满射，与 $W$ 在基点集中矛盾。这里没有坐标恒等指对任何 $i\ne j$，两个坐标函数在 $W$ 上不恒相等。这样选取的一份 $D$ 对所有 $W$ 一起适用。

给定固定的 $\delta>0$。由[高重数覆盖](multiplicity.md#定理)可取条数有界的真整子簇 $W$，覆盖全部遇 $U^r$ 且满足 $\operatorname{ord}_T D\ge\delta k^4$ 的整子簇 $T$，并有
$$
            \operatorname{ord}_W D\ge2,\qquad
            L^wW=O_{r,\delta}(k^w),\qquad w=\dim W .          \tag{2}
$$
其中的 $W$ 没有坐标投影的像是二维的。否则对该投影的像 $P$ 及其一般纤维 $G$，由 $H^2P\ge d$ 和 $L^{w-2}G\ge(\sigma k)^{w-2}$，
$$
              L^wW\ge H^2P\cdot L^{w-2}G\gtrsim_r k^{w+1}.
$$
第二个下界在 $W$ 的一般点用乘积的 Seshadri 常数，可参看[交数下界](incidence.md#余维二及更高余维的整性下界)。这与 (2) 矛盾。

综上，若 $T$ 无坐标恒等，各坐标投影的像都包含 $C$，则含它的每个上述 $W$ 必有一个坐标投影像恰为 $C$。每个这样的 $W$ 至多指定 $r$ 条曲线。特别地，若对每个待计数的 $C$ 都有
$$
                       \operatorname{ord}_{C^r}D\ge\delta k^4 ,       \tag{3}
$$
则 (1) 成立。

## 在一条曲线附近的截面代价

令 $f:\bar C\to X$ 为正规化，$\mathcal N^\vee=\ker(f^*\Omega_X^1\to\Omega_{\bar C}^1)$ 为饱和余法丛。它局部自由秩二。由[高次对称幂的生成](multiplicity.md#横向符号的转化)及其对偶方向的同样生成，限制到 $\bar C$ 后在泛点仍成立。因而
$$
              \mu_{\max}(f^*T_X),\ \mu_{\max}(f^*\Omega_X^1)
                      \le C_* q/k\le C_* A .                        \tag{4}
$$
确实，对任一商丛取高次对称幂。加上生成所需的扭转后其行列式次数非负，故原商斜率有相应下界。对偶即得。由特征零曲线上的张量半稳定性有 $\mu_{\max}(\operatorname{Sym}^j\mathcal N^\vee)\le C_*Aj$。

写 $V=H^0(X,H)$。它在 $C$ 泛点消失到至少 $j$ 阶的子空间记作 $V_j$。首个非零主部给出
$$
             V_j/V_{j+1}\hookrightarrow
               H^0(\bar C,\operatorname{Sym}^j\mathcal N^\vee
                                           \otimes f^*H).
$$
事实上对单个截面，所有低阶导数在 $C$ 光滑稠密开集为零，因此拉回整个 $\bar C$ 都为零。第 $j$ 阶绝对符号为正则截面，在一般点落在所写子丛内。饱和子丛在曲线上局部是直和项，故全曲线上都如此。逐点减去直至最大斜率为负，得到
$$
             \dim(V/V_a)\le\sum_{j<a}(j+1)(q+C_*Aj+1)
                        \le C_A a^2 k\qquad(1\le a\le k).            \tag{5}
$$

## 在乘积上同时估阶

取固定且充分大的 $r$，使 $2b+2\le k$ 并使 (5) 在 $a=2b+2$ 时的右端小于 $rn_b/2$。这是可行的，因为对每个固定 $r$，当 $k\to\infty$ 时 $rn_b/k^3\to1/48$，而 $a^2/k^2\to r^{-2/3}$。于是对任一 $rn_b$ 个用于最大子式的截面，若它们独立，经常数换基可使其中至少一半属于 $V_{2b+2}$。不独立时子式为零。

在 $C^r$ 的泛点，后一批列的每个系数在 $C^r$ 的理想中有至少 $b+2$ 阶，因为求导阶数至多 $b$。故行列式以及它们的任意线性组合在那里消失至少 $rn_b(b+2)/2$ 阶，即得 (3)，其中 $\delta>0$ 只依赖于 $A$ 和所选的 $r$。这完成证明。

这个论证用多点来减少单点的横向消失费用。若只取一个点，(5) 没有理由对任意给定的 $A$ 仍小于所取 jet 行数。这里不从截面或行列式的特殊选择推断 $C$ 的光滑性。

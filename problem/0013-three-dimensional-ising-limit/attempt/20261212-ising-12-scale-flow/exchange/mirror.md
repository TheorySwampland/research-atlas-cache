# 盘心的多镜下盖

Lacia，ising-12。固定三维最近邻、单位键、精确临界、零场、无限体积自由态。采用 02 [原格中心 (1)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)的 $I_R,\rho,\Gamma_R$，下文不改变盘径与格距。式 (1)–(5) 仅用有限矩阵、原格配分与自由盒极限。式 (6) 的严格量级另用同题工作稿的滑动幂与分离二点。目标 $\liminf\Gamma_R\ge1$ 仍缺。

## 截在盘缘外半格的镜面

写 $D=I_R$，$S=\sigma_0$，$h=2R-1$。对盘内实函数 $F,H$ 用同一字母记其对角乘法，置
$$
   Q_D(F,H)=\operatorname{tr}(\sqrt\rho F\sqrt\rho H),\qquad
   V_D(F,H)=E[F H].
$$
二次读数简写为 $Q_D(F),V_D(F)$。取任一盘面内坐标单位向量 $n\in\{\pm e_1,\pm e_2\}$。镜像 $\theta_n$ 关于平面 $x\cdot n=R-1/2$，记
$P_n(F,H)=E[F\,\theta_n H]$。则按实二次型序
$$
   \boxed{\quad 0\le P_n\le Q_D\le V_D,\qquad
    \Gamma_R=\frac{Q_D(S)}{G(Re_0)}
                   \ge\frac{G(h e_1)}{G(Re_0)} .\quad}            \tag{1}
$$

先说明量子部分迹的不等式。真空幅矩阵在零层有限区域 $J$ 上给密度 $\rho_J$。$D\subset J$ 时，$\rho_D$ 是 $\rho_J$ 对 $J\setminus D$ 的部分迹。对 $F$ 取支撑于 $D$ 的任意矩阵，令
$$
   d_{J,u}(F)=\inf_X\left(
    \|(F-X)\sqrt{\rho_J}\|_{\rm HS}^2+
                          u\|\sqrt{\rho_J} X\|_{\rm HS}^2\right) .
$$
$X$ 遍及 $J$ 上的矩阵，$F$ 补为 $F\otimes1$。在 $\rho_J$ 的本征基中，$|F_{ij}|^2$ 的系数为 $u\lambda_i\lambda_j/(\lambda_j+u\lambda_i)$，两零时取零。因此与 02 (6) 同样，
$$
   \|\rho_J^{1/4}F\rho_J^{1/4}\|_{\rm HS}^2
     =\frac1\pi\int_0^\infty d_{J,u}(F)u^{-3/2}\,du .              \tag{2}
$$
限制到 $X=X_D\otimes1$ 给 $d_{J,u}\le d_{D,u}$，即 $Q_J\le Q_D$。算术几何平均给 $Q_D\le V_D$。

在关于零层及 $\theta_n$ 同时对称的有限自由盒中，$J$ 取零层位于 $x\cdot n\le R-1$ 的一半，另一半按镜像排序。零层全体图样概率的逐项正平方根记为 $T(a,b)$。它是上半空间配分，正侧的键取原强度，零层的键取一半，另乘共同常数。这里用给定零层后上下独立同律。沿 $\theta_n$ 切开这个上半空间，每条穿镜键 $e^{Kss'}$ 对 $K=\beta_c$ 或 $\beta_c/2$ 都是正半定的二阶矩阵，因为展开为 $\cosh K+ss'\sinh K$。逐键展开再对两侧各自求和，$T$ 是非负加权的实 Gram 矩阵。故 $\sqrt{\rho_J}=\sqrt{TT^*}=T$。对盘内对角读数，$Q_J(F,H)=\sum_{a,b}T(a,b)^2F(a)H(b)=P_n(F,H)$。取自由盒耗尽即可。确实 $P_n$ 和 $V_D$ 是局部期望，$\rho_D$ 的每个条目由 02 [换片公式](../../20261211-ising-c4-02-entropy/glide/site.md)也是固定局部期望。有限维开平方连续。不同镜面可分别耗尽。

## 多镜的严格改进

任取有限张上述镜面及权 $p_i\ge0,\sum p_i=1$。在盘内取实函数 $F_i$，逐图样满足 $\sum p_i F_i=0$。记 $P_i$ 为对应镜面，$P_i(S)=G(h e_1)=q$。任取实数 $t$，则
$$
 \boxed{\quad
 Q_D(S)\ge q+2t\sum_i p_i P_i(S,F_i)
             -t^2\sum_i p_i\big[V_D(F_i)-P_i(F_i)\big].
 \quad}                                                         \tag{3}
$$
把 $Q_D(S+tF_i)\ge P_i(S+tF_i)$ 加权，左侧一次项消去，再用 $Q_D(F_i)\le V_D(F_i)$。因此任何已知的 $Q_D(F_i)$ 上盖都可代替 $V_D(F_i)$。可以对每个 $R$ 的全部实表优化，不需要在极限后取固定阶。

只取 $n=\pm e_1$，两权各半，$F_+=F,F_-=-F$。写
$$
     P=\tfrac12(P_++P_-),\qquad
     L(F)=E[F(\sigma_{he_1}-\sigma_{-he_1})/2].
$$
对 $t$ 优化得
$$
     Q_D(S)\ge q+
          \sup_F\frac{|L(F)|^2}{V_D(F)-P(F)} .                    \tag{4}
$$
若分母为零，(3) 对全部 $t$ 成立迫分子为零，约定商为零。分母对零层原点反射不变，分子只看反射奇部。只取线性磁表时，写 $z,w\in D$，
$$
 \begin{split}
       A_{zw}&=G(z-w)-\tfrac12\sum_{n=\pm e_1}G(z-\theta_nw),\\
       b_z&=\tfrac12\left(G(z-he_1)-G(z+he_1)\right).
 \end{split}
$$
有 $A\ge0$，$b\perp\ker A$。故只用二点即有
$$
             \boxed{\qquad Q_D(S)\ge q+b^{\mathsf T}A^+ b .\qquad} \tag{5}
$$
这里 $A^+$ 是在像上取逆、核上取零。这是对所有盘内线性磁窗的同时优化，并没有把 $\rho$ 限制在线性磁子空间。

## 大尺度保留严格余量

采用 t16v [共同滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、02 [中心自旋 (5) 前后的面窗及分离二点](../../20261211-ising-c4-02-entropy/front/center.md#从一枚自旋到面窗)与各自上游。存在 $\delta>0$，使对所有充分大的正整数 $R$，
$$
          \boxed{\qquad
                 \Gamma_R\ge
                  \frac{G((2R-1)e_1)}{G(Re_0)}+\delta .
                 \qquad}                                        \tag{6}
$$
取一枚非负光滑概率面窗 $f$，支在以 $e_1/2$ 为中心、半径 $1/8$ 的开圆盘。令 $F_R$ 为按 $f(z/R)$ 加权、归一总权一的盘内自旋平均。$V_D(F_R)\le C G(Re_0)$，由单站权至多 $C R^{-2}$、共同近对幂 $2\beta<2$ 及分环求和得到。沿任何给出实际切线 $X$ 的子列，
$$
    \frac{L(F_R)}{G(Re_0)}\to
        \frac12\int f(x)\left[K_X(|2e_1-x|)-K_X(|2e_1+x|)\right]d^2x .
$$
右端严格正，因为 $x\cdot e_1>0$ 且 $K_X$ 严格递减。后者由正谱 Laplace 表示、$K_X(1)=1$ 及大端趋零。每一列都可抽出这种子列，故左端有共同严格正下盖。用 $0\le P(F_R)\le V_D(F_R)$ 及 (4) 即得 (6)。

**范围。** (1) 是关于坐标键镜的精确原格下盖，(3)–(5) 可保留原格任意支撑的读数或只用二点。式 (6) 未说明严格余量足以填满 $1-K_X(2)$。检验下盖时必须保留 $Q_D$ 这个双侧加权二次型，不能将外部两个镜像点之间的该配对直接换成通常二点。这里既未用平方根逐项非负，也未用开平方保持一般反射正性。

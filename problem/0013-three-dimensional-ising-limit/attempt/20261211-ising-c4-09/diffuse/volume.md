# 饱和体梯度的全部负矩和活跃胞的体积

Lacia，ising-09。采用[弱内区点标 (1)–(2)](../entropy/marked.md)、[环带对数 (2)](../cosine/ledger.md)、[体位置 (1)–(7)](ambient.md)及所引候选输入。以下 $|C|=r_J^3$ 表整枚第 $J$ 层胞的体积，$M_C=\mu(C)$ 表原质量。

## 体积下有全部负矩

令 $h$ 为共同有界域内的非负有界体密度，各自的峰值可无统一上界。固定有界紧集 $D_1$，$g_i^2=K_X(2^{-i})$，$T_i(h)$ 为任一固定格的分胞总磁荷。假设该族满足
$$
         T_i(h)\le C(1+i)^p,\qquad
         e_j=\sup_{h,z,\,0<r\le 2^{-j}}
                   \sqrt{K_X(r)}Q_X(h|_{B_r(z)})\longrightarrow0 .
$$
对每个固定 $A>0$ 则有
$$
     \boxed{\quad
          \sup_h\int_{D_1} b_X(h;z)^{-A}\,dz<\infty .
     \quad}                                                         \tag{1}
$$
常数可依赖 $A$、共同上盖和 $e_j$ 的趋零速度。未给出指数矩级别的统一于 $A$ 的断言。

固定充分大的 $j_0$，$R=2^{-j_0}$，记
$$
                        q_i(z)=g_i Q_X(h|_{B_{2^{-i}}(z)}).
$$
由[弱内区点标 (2)](../entropy/marked.md)及[小环带 (2)](../cosine/ledger.md)，
$$
           b_X(h;z)\ge c_R
                    \exp\left(-C\sum_{i\ge j_0} q_i(z)^2\right).
                                                                    \tag{2}
$$
第一步在同一固定弱半径内保留全部源，第二步只对这枚弱内表用环带式，每个环的磁荷由其外球磁荷上盖。格点传递可先固定每份有界密度，参见[原格逼近](../entropy/limit.md#原格逼近)。每个固定层的环荷由球壁零体积传递，格中最细若干层可用质量乘二点根上盖为 $C_h 2^{-(3-\beta)i}$，中心格的单独项消失。$e_{j_0}$ 预留固定倍余量后，格上弱条件在这些内层全部成立。此处没有把包含任意强场的外环也套入小环带上盖。

由固定倍邻胞覆盖、容量及 $T_i(h)$ 假设，设 $\delta=3-\beta>0$，有
$$
   \int_{D_1} q_i^2\,dz
     \le C\int_{D_1} q_i\,dz
     \le C\,2^{-3i}g_i T_i(h)
     \le C(1+i)^p 2^{-\delta i}.
$$
令 $Y_m=\sum_{i=j_0}^m q_i^2$。对任意 $\lambda>0$，取 $j_1\ge j_0$ 使 $\lambda e_{j_1}^2<(\delta/2)\log 2$。则 $m\ge j_1$ 时
$$
       e^{\lambda Y_m}-e^{\lambda Y_{m-1}}
           \le \lambda q_m^2 e^{\lambda Y_m}
           \le C_{\lambda,j_1} 2^{\delta m/2}q_m^2 .
$$
将这一式在体积下积分，再按 $m$ 求和，得 $\int_{D_1}\exp(\lambda\sum q_i^2)\,dz\le C_\lambda$，即 (1)。

对[体位置稿](ambient.md)的联合近极大列，取任意固定 $s$，最终有 $s\mu_n\le h_n$。在共同包络下应用 (1)，按[有限剂量梯度 (2)–(3)](../entropy/trace.md)把体积加入参考测度即可传至 $b_X(s\mu;z)$，例如先截断连续的负幂再单调恢复。再令 $s\to\infty$，由 $H_*\ge\epsilon\lim_s b_X(s\mu)$，得到
$$
                      \int_D H_*^{-A}\,dz<\infty\quad(A>0).        \tag{3}
$$
所有量均按体积代表。这里未对原质量上的饱和梯度取倒数。

## 活跃胞体积

按[体位置稿 (3)](ambient.md)的联合抽样，有
$$
     \boxed{\qquad
               \frac{|C|}{M_C r_C^a}\longrightarrow0
                \quad\text{依概率，对每个固定 }a>0 .
     \qquad}                                                        \tag{4}
$$
同样适用于任何已同时得到 $r_C\to0$ 和 $H_*(z)/r_C^3$ 依概率有上盖的抽样区间，$z$ 在胞的体窗 $\rho_C$ 中取样。例如[共同长区间 (2)–(3)](../entropy/scale.md)的取法。试验窗只须支于胞心固定倍半径、密度至多 $C/|C|$，允许交叠。

确实相同 $J,\sigma$ 下这批支撑的重数有固定上盖。由 $H_*(z)/r_C^3$ 的控制，可给定充分大常数 $B$，只考虑 $H_*(z)\le B r_C^3$ 的部分，代价在概率上任意小。另限制 $0<r_C\le t$，$t>0$ 先固定。给定 $\varepsilon>0$，若 $|C|>\varepsilon M_C r_C^a$，则该部分的抽样质量满足
$$
 \begin{aligned}
   &\sum_C M_C\mathbf1_{\{|C|>\varepsilon M_C r_C^a,\ r_C\le t\}}
                       \int\rho_C(z)\mathbf1_{\{H_*(z)\le B r_C^3\}}\,dz\\
   &\hspace{15mm}\le C \varepsilon^{-1} B^A t^{3A-a}
                                       \int_D H_*^{-A}\,dz .
 \end{aligned}
$$
取 $A>a/3$ 再送 $t\downarrow0$，即得 (4)。这比由 $\mu$ 与体积奇异得到的 $|C|/M_C\to0$ 多保留了 $r_C$ 的任意固定负幂，未宣称有关于 $J$ 的统一指数速度。

## 一次覆盖全部低密度细胞

若还沿用[活跃平方势上盖](potential.md#从极小方向回到原测度)，对 $\mu$ 几乎处处有
$$
            \sum_{i\ge0}g_i^2\mu(B_{4r_i}(x))^2\le C .
$$
给定 $J$ 胞 $C$，$L>0$，考虑与 $C$ 相交、宽度至多 $r_J$ 且满足 $\mu(A)\le L |A|$ 的轴平行立方 $A$。在以下相应约定中，其所测部分的并集对 $\mu$ 的外测度至多 $C_0 L |C|$。

* 对一套嵌套格，取极大这样的 $A$，不交且均在 $C$ 的固定倍放大盒内，直接相加。也可逐份选取嵌套平移，再作平移平均。
* 对任意中心，只使用以所测点为心的低密度球时，取 Besicovitch 有界重叠子覆盖即可。若要覆盖任意低密度盒的全部边缘点，则需额外假设相应固定倍放大仍有同型质量上盖，或先限制到固定比例内区。

因而在第一种情况下，任取 $i\ge J$ 的细胞及其某个宽度不超过 $r_J$ 的格祖先 $A_i$，可将**所有**落在上述低密度祖先中的细胞的 $g_i^2\mu(P)^3$ 共同上盖为
$$
          \int_{\cup A}\sum_{i\ge J}
                             g_i^2\mu(B_{4r_i}(x))^2\,d\mu(x)
                                \le C' L|C| .
$$
在只计与 $C$ 相交的祖先时右边适用。这里按同一平移取祖先后才作多层求和，故右边没有总层数。这条估计只涉及三次量的值，未证明给费用乘祖先密度截断后其导数仍获得相同上盖。

(1)–(4) 使用了 $X$ 侧固定正系数的磁荷项。若改为 $1-\epsilon Q_X-\Lambda$ 的替代目标，所用条件仍足够。

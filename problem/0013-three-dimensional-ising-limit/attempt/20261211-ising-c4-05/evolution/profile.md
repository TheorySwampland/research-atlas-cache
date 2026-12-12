# 一阶响应重权下的精确位移量级

**条件证明，ising-c4-05。** 用[实幂重权 (3)–(4)](balance.md)、[贴壁 (1)–(2)](../wall.md)、[平方与振幅相乘](../second.md)、[全记录影响](../oscillation.md)和[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。记 $b_i^n(\eta)=D_i T^n v_0(\eta)$，$r_i=n+|i|$，$\alpha_i(r)=a_{u_i}^\eta(r)$。本页 $b_i^n$ 上标表示高度，不是乘幂。

**结论。** 对所有 $k,i$ 和整数 $n\ge1$，
$$
 \begin{split}
  \boxed{\quad E_{\rho_{1,i}} b_i^n\asymp \frac n{(n+|i|)^3},
     \qquad E_{\rho_{1,k}} b_i^n\le C\frac n{(n+|i|)^3}.\quad}
 \end{split}                                                       \tag{1}
$$
其中 $\rho_{1,k}$ 是 $D_kT^N v_k$ 重权的局部极限。有限 $N\ge r_i$ 时用该归一权替代第二式的 $\rho_{1,k}$，上盖仍成立。这包含目标离起始标记很远的区域。它不自动给出[正梯度 Doob 链](doob.md)在第 $n$ 步的分布。与磁荷的关系见[两高度标定](height.md)。

## 两端分开

下文任意固定倍数更换振幅的半径只影响固定常数。以 $r=r_i$，当 $r\le C_1 n$ 时取 $A_i^n=g_n\alpha_i(c r)$。当 $r>C_1 n$ 时取
$$
                  A_i^n=\alpha_i(c r)a_{z_n}^\eta(c r) .
$$
$C_1$ 足够大，$c$ 足够小且 $C_1c$ 足够大，小下标取至少一。两个振幅只读分离的水平小片。由[贴壁比较](../wall.md)和[两段相乘 (7)–(9)](../second.md)，逐图样
$$
  b_i^n\asymp A_i^n
      \asymp g_n\,\alpha_i(r)\frac{\alpha_0(r)}{\alpha_0(n)}.       \tag{2}
$$
第二种写法在 $r\gg n$ 时，用 $a_{z_n}^\eta(c r)/g_n\asymp \Gamma_\eta(\sigma_{z_n},\sigma_{z_{Cr}})/(g_ng_{Cr})\asymp\alpha_0(r)/\alpha_0(n)$。第一种写法的下盖把两端和共同清洁中转站分别比较，见[平方稿 (2) 的逐底面证明](../second.md)。由镜像差及[平方稿 (1)](../second.md)，$r>C_1 n$ 时
$$
 E_\pi a_{z_n}^\eta(c r)\asymp (n/r)g_r,\qquad
 E_\pi a_{z_n}^\eta(c r)^2\asymp (n/r)^3 g_n^2 .
                                                                    \tag{3}
$$
第一式把振幅换成 $\Gamma_\eta(\sigma_{z_n},\sigma_{z_{Cr}})/g_{Cr}$ 再用轴向割线。

若 $F$ 为高度至少 $n$、距原点至多 $C_0 n$ 的任意有界读数，范数至多一，则
$$
               |D_i E_\eta F|\le C_{C_0}\,b_i^n/g_n .              \tag{4}
$$
$r$ 与 $n$ 可比时给近根半盒壁即可。$r$ 足够大时在根 $i$ 端给半宽 $c r$ 的半盒壁，付 $\alpha_i(c r)$。在目标端，把 $F-E_\eta F$ 投影到以原点为心的半宽 $c r$ 的侧顶壁。预测绝对值至多 $C\alpha_0(r)/\alpha_0(n)$，由[全记录影响 (1)](../oscillation.md)在内半径 $C'_0 n$ 的两端联合表及 (2) 的相乘比较。两壁分开且给定两壁后两端条件独立。用[单站系数](calibration.md)得 (4)。

## 一阶重权

先设 $|i-k|\le C_2r$，$C_2$ 大固定。由[局部密度 (3)](balance.md)，对 $A_i^n$ 只须在 $\pi$ 下乘 $\alpha_k(c' r)$ 再除以 $g_r/r$。取 $c'$ 足够小。对 $r\le C_1n$，Cauchy 给乘积期望至多 $C g_n r^{-3}$，$k=i$ 时有同阶下盖。除以 $g_r/r$ 得 (1)。

当 $r>C_1n$，$k$ 至少与 $i,0$ 中的一处相隔 $c_3r$。各小片半径取得足够小，以[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)剥离远处一片。若 $k$ 与零分开，则
$$
  E_\pi[\alpha_k(c' r) A_i^n]\le C r^{-3}(n/r)g_r .
$$
用到了两个根振幅上的 Cauchy 和 (3) 第一式。$k=i$ 时双向同阶。若 $k$ 与 $i$ 分开，改用 (3) 第二式，得上盖
$$
         C(g_r/r)\, r^{-3/2}(n/r)^{3/2}g_n
                         \le C(g_r/r)n r^{-3},
$$
末式用 $\sqrt n g_n\le C$。均得 (1)。

有限 $N\ge r$ 的重权在同样局部记录上也可比于 $\alpha_k(c'r)/(g_r/r)$。若 $N/r$ 有界，直接用固定倍半径。若 $N/r$ 足够大，同[局部密度 (3)](balance.md)的证明切出独立读远处的因子。现在设 $D=|i-k|>C_2r$。若 $N\le C_3D$，则 $\alpha_k(N)$ 可向内缩到不超过 $D/20$，至多损失固定倍数。与 $A_i^n$ 分离后，归一重权的期望由 $C E_\pi A_i^n$ 上盖。若 $N>C_3D$，取 $C_3$ 充分大，在 $k$ 的 $Q_{2D}$ 用刚证的有限局部密度，缩到 $D/20$ 后仍然分离。送 $N\to\infty$ 也相同。此时
$$
              E_\pi A_i^n\asymp n q_r/r^2\le C n/r^3 ,
$$
由 (3) 和两片混合，或 $r\asymp n$ 时直接用 (4) 的振幅输入。以上出现的有限个有界小半径均用有限能补常数。

## 两个高度的交叉和

记 $q_N=g_N^2$。对 $N\ge n$ 及任意水平位移 $l$，
$$
      \sum_i E_\pi[b_{i+l}^N b_i^n]\le C q_N/N,\qquad
             \sum_i E_\pi[b_i^N b_i^n]\asymp q_N/N .               \tag{5}
$$
$r_i\le N$ 时 $b_{i+l}^N\le Cg_N\alpha_{i+l}(N)$，后者均值可比 $q_N/N$。用 (1) 的有限高度式，乘 $n/r_i^3$ 求和即可。$r_i>N$ 时
$$
 \begin{split}
 \sum_{r_i>N} E_\pi[b_{i+l}^N b_i^n]
    &\le C\left(\frac{q_N}{N}\right)^{1/2}
          \left(\frac{q_n n^3}{N^4}\right)^{1/2}
      \le C\frac{q_N}{N}(n/N)^{3/2-b},
 \end{split}
$$
这里 $b<3/4$ 取滑动幂上指数。第一次 Cauchy 使用[平方稿 (2)](../second.md)与 $E(b_i^n)^2\lesssim q_n n^3/r_i^6$，在近轴处直接由 (2) 的首种表示。下盖取 $l=0$，只留 $|i|\le n$。在此处 $b_i^N\asymp g_N\alpha_i(N)$。有限 $N$ 的局部密度在 $i$ 附近半径 $n$ 有两侧比较，故每项至少 $c(q_N/N)n^{-2}$，证明 (5)。

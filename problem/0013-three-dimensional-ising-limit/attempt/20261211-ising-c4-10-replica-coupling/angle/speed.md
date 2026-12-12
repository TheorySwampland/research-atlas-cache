# 共同速度按自身质量加权的尾界

取[相对三阶界](relative.md)的任意 $k$，$L_h=\max(L_{X,h},L_{Y,h})$，$\lambda_h=h^3L_h^2$。沿用其候选前提与[增益稿 (2)](gain.md)的后验有序耦合。固定末时 $T$，可沿同一耦合同时读全部较早时刻 $0\le s\le T$ 的共同速度测度 $d_s$。以下对任一这样的耦合成立。

## 时刻与区间

对任意粗胞并 $B$，假设其直径至多 $C_0h$，体积可比于 $h^3$，$h\ge 1/R$。令 $M_h=|B|L_h$。在 $s\lambda_h\le c$ 时，几乎处处有
$$
  \boxed{\quad
 E_*[d_s(B)\exp\{c(d_s(B)/M_h)^2\}\mid\mathcal Z_s]
           \le C\,E_*[d_s(B)\mid\mathcal Z_s] .\quad}              \tag{1}
$$
右侧条件期望等于 $H_s^{-1}\int_B\min(a_s,b_s)$，其中 $H_s=E_s F_+$。用 $J$ 表任一正长度的时间区间，$J\subset[l,T]$，$\sup J\cdot\lambda_h\le c$。写
$$
                     D_J(B)=|J|^{-1}\int_J d_s(B)ds .
$$
则
$$
 E_*[D_J(B)\exp\{c(D_J(B)/M_h)^2\}\mid\mathcal Z_l]
                       \le C\,E_*[D_J(B)\mid\mathcal Z_l] .         \tag{2}
$$
这里 $J$ 只是区间符号。没有用格距比上盖。

事实上在给定 $\mathcal Z_s$ 时，权 $\min(p_s,q_s)(q_s,p_s)$ 非负有界，第一层在粗胞内按细胞体积平均。对这组权的[相对稿读数 $U$](relative.md)，恰有 $\Delta U=d_s(B)/M_h$。尽管耦合在 $T$ 才补出两端，给出 $\mathcal Z_s$ 后各端边际仍为对应时刻的后验按 $F_\pm/H_s$ 定权。有序性也保留。配平后验只加不超过 $s$ 的竖键密度及实场，故可用[相对稿 (3)](relative.md)。若 $\Delta U>v$，至少一端偏离共同后验的 $U$ 均值超过 $v/2$。故 $\Delta U$ 承担的这部分条件平均质量至多是总量的 $C e^{-c v^2}$ 倍。积分给出 (1)。函数 $x\mapsto x e^{c x^2}$ 在正轴凸，取时间平均再条件下投便是 (2)。

## 同时控制全部子块

取 $B$ 的边长为 $h=2^n/R$，按粗胞二分至单胞。对任意 $0<\alpha<3-b$，置
$$
 \mathcal E_M=\left\{\exists\ 0\le j\le n,\ C'\subset B\text{ 为第 }j\text{ 层子块},
                   \quad D_J(C')>M M_h\,2^{-\alpha j}\right\}.
$$
则对 $M\ge1$，
$$
 \boxed{\quad E_*[D_J(B)\mathbf1_{\mathcal E_M}\mid\mathcal Z_l]
            \le C_\alpha e^{-c_\alpha M^2}
                              E_*[D_J(B)\mid\mathcal Z_l] .\quad}  \tag{3}
$$
调小起初的 $c$ 保证 (2) 对每个子块都成立，因为 $\lambda_{h'}/\lambda_h\lesssim(h'/h)^{3-2b}$。第 $j$ 层每块的 $M_{h'}\le C M_h 2^{-(3-b)j}$。由 (2) 与 Markov，每层全部超限事件的条件概率上盖为
$$
       \frac{C2^{\alpha j}}{M M_h}
        e^{-c M^2 2^{2(3-b-\alpha)j}} E_*[D_J(B)\mid\mathcal Z_l] .
$$
这里先对子块求和，用正测度可加性消去子块数。求和后再用 (2) 的二阶矩推论
$$
          E_*[D_J(B)^2\mid\mathcal Z_l]
                          \le C M_h E_*[D_J(B)\mid\mathcal Z_l]
$$
并作条件 Cauchy，得 (3)。同理可以直接把 $D_J$ 换成 $d_s$，条件化到 $s$。

这一步控制的是早期共同位移**自身**在小盒中的集中。完整报告的异常事件还可以来自与这部分位移不同的层、位置和时间，不能把 (3) 当成[增益稿 (8)](gain.md)对所有 $s\le T$ 的相对版本。

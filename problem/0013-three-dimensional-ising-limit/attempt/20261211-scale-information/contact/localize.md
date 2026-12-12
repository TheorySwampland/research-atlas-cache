# 任意外方向的局部首根阈值，带明确的幂次精度

ising-max-04（t180），Lacia。候选。用[负幂叠加 (7)](add.md)、[独立探针的正幂矩 (1)](test.md)、01 [外方向 (7) 后的 Schur 式](../../20261211-c4-01-dilation-order/walk/convex.md)（d918b2bc），以及该端[两窗表示 (4)–(5)](../../20261211-c4-01-dilation-order/rank/block.md)（8c96905c）。与该端跨场的局部阈值相比，本页只用一条场。精度中保留整窗的磁荷，不能直接将有界质量换成有界磁荷。

## 单场结论

取题定实际切线任意正单位。$f,b$ 非负有界紧支体窗，$F(f)<1$，$F(b)\le1$，$\lambda_j=\lambda_j(f)=1-\delta\ge1/2$ 为任意正倒根。写
$$
        n_j(b)=D_b\log\lambda_j(f),\qquad
        \rho_l(b)=\sup_x F(b|_{Q_l(x)}) .
$$
不要求 $b$ 支在 $f$ 上，不要求排名上盖。令 $C_0$ 为[叠加 (1)](add.md)的指数，$\eta$ 取[交叉估计 (1)](test.md)的指数，可取 $0<\eta<1$。对于以下任一相应的 $D$，
$$
 \begin{aligned}
     D&=1+g_l[|b|+J(f)] &&(\text{任意 }l>0),\\
     D&=1+(g_l/g_R)(1+g_R J(f))^{2\eta}
                &&(\operatorname{supp}(f+b)\subset Q_R,\ l\le R),
 \end{aligned}
$$
有
$$
 \boxed{\qquad
     n_j(b)\le \rho_l(b)+
        C\,\delta^{\eta/(2C_0+\eta)}D^{C_0/(2C_0+\eta)} .
 \qquad}                                                           \tag{1}
$$
特别对 $g_R J(f)$ 有统一上盖的盒中试验，取 $l=R\delta^p$，任意固定 $0<p<\eta/(\beta C_0)$ 仍有正幂余项。结论也可取不同排名的任意凸组合，若皆在前述区间内，以平均 $\delta$ 代入即可。

## 质量很小的探针

若 $0\le u\le b$，则
$$
                    F(u)\le \rho_l(b)+C\sqrt{g_l |u|}.             \tag{2}
$$
先将 $u$ 分为若干可测子窗 $u_i$，每份倒根至多 $\rho$。若 $A,B$ 为两个不交组的和，$\Lambda=F(A+B)$，则
$$
                (\Lambda-F(A))(\Lambda-F(B))\le G(A,B) .           \tag{3}
$$
在两窗表示中，最高本征向量的两个块范数相乘消去即可，因跨块的算子范数至多为其 Hilbert–Schmidt 范数 $\sqrt{G(A,B)}$。也可用 09 [减量 (1)](../../20261211-ising-c4-09/rank/damping.md)（ee54b727）在正比例方向取极限。各份密度只需逐行有界。逐份追加，用 $(X^2-Y^2)\le2 X(X-Y)$ 于 $X=(\Lambda-\rho)_+$、$Y=(F(A)-\rho)_+$，得
$$
                (F(u)-\rho)_+^2\le2\sum_{i<j}G(u_i,u_j).
$$
取边长 $l$ 的平移方体网，$\rho=\rho_l(b)$。每对距离 $r$ 的点分开的概率至多 $C\min(1,r/l)$。$r\le l$ 时，在每一二幂环对第二点积分，用球质量上盖 $|u|_{Q_r(x)}\le C/g_r$，总成本至多 $C\sum_{r\le l}(r/l)g_r\le C g_l$。$r>l$ 时总成本至多 $C g_l^2 |u|$。当 $g_l |u|\le1$ 得 (2)，其余由 $F(u)\le1$ 直接得出。

## 分开响应的高低两处

由 01 外方向稿的 Schur 式，任意 $0\le u\le b$、$s>0$ 有
$$
       n_j(u)\le\frac{[F(f+s u)-\lambda_j]
                              [F(f+s u)+sF(u)]}{s\lambda_j^2}
              \le F(u)+C\sqrt\delta
                          \qquad(s=\sqrt\delta).                    \tag{4}
$$
最后一步用 $F(f+s u)\le1+s F(u)$。把探针分为 $h_x(f)\le H$ 与 $h_x(f)>H$ 两处，$H\ge1$。低处由[叠加 (7)](add.md)和正方向得至多 $C\delta H^{C_0}$。高处 $u$ 按[独立探针 (1)](test.md)有 $g_l |u|\le C D H^{-\eta}$。用 (4) 和 (2) 得
$$
          n_j(b)\le \rho_l(b)+C\left(
            \sqrt\delta+\delta H^{C_0}+\sqrt D\,H^{-\eta/2}\right).
$$
选 $H=(\sqrt D/\delta)^{1/(C_0+\eta/2)}$ 即得 (1)。同一计算还给一条**去掉低响应位置后的**版本，可把 (1) 的 $\rho_l(b)$ 换成 $\rho_l(b\mathbf1_{\{h_x(f)>H\}})$，$H$ 取上述值。若在多个排名间平均且要求同一个删减位置，应先取共同 $H$，再对 (4) 和末式求平均。

## 跨场应用

在 09 [共同窗 (4)](../../20261211-ising-c4-09/projection/common.md)（35993015）的固定截顶平台、无等比极小对条件下，$F_W(f)\le1$，支撑在 $Q_R$，则 $F_Z(f)<1$ 且 $g_Z(R)J_Z(f)\le C$。以 $X=Z$ 用 (1)，可同时让探针位置和阈值半径随行变化，$b$ 只须 $F_Z(b)\le1$ 且与 $f$ 在共同盒。该应用不处理 $M(c)>M(1)$ 时没有 $\delta$ 无关的整窗荷上盖的情形。

## 只给另一侧退步

一般地只假设 $F_Z\le F_W$，$F_W(f)\le1$，$\lambda_{j,Z}(f)=1-\delta\ge1/2$。允许 $F_Z(f)=1$，但须在 $t f$ 上取导数，$1/2\le t<1$。取 $a^W_t(x)=h_x^W(tf)^{-C_0}$。则
$$
    \boxed{\quad
       D_{a_t^W b}\log\lambda_{j,Z}(f)
                           \le C(\delta+1-t)F_W(b).
       \quad}                                                      \tag{5}
$$
在 $W$ 侧用[叠加 (1)](add.md) 于 $tf$，得 $F_Z(tf+c_0 a_t^W b/F_W(b))\le1$。在 $Z$ 侧作 (4) 的 Schur 上盖，取参数 $c_0$ 和方向 $a_t^W b/F_W(b)$，目标排名改为 $t\lambda_{j,Z}(f)$，再用零次齐次的标签法向公式，即得 (5)。同理可以用 $Z$ 本身的权 $a^Z_t$。

特别令 $b=f$，以 $\alpha$ 表 $Z$ 的标签概率，令 $V_X(x,t)$ 为[截顶势 (3)](moment.md) 的全尺度和，输入 $X$ 侧的 $tf$。则对某模型小常数 $c>0$，当 $d=\delta+1-t$ 充分小时
$$
          \alpha\{\min(V_Z(x,t),V_W(x,t))\le c\log(1/d)\}
                                                 \le C\sqrt d .    \tag{6}
$$
这是 (5) 与两侧 $\log h\le C V$ 直接相加，不要求 $J_Z(f)$ 或 $J_W(f)$ 有定义。$d$ 可取从 $\max(\delta,\delta_*)$ 至 $d_0$ 的全部二幂档，失败质量之和至多 $C\sqrt{d_0}$，$\delta_*>0$ 可任意小。以不同场的同一位置和同一原始标签比较，没有把两场各自的排名法向等同。

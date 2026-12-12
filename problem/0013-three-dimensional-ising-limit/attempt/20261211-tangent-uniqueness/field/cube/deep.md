# 高势部分的磁荷由有正频率的端点支付

沿用[端点低频 (1)–(3)](band.md)、[各尺度接合 (2)–(8)](cover.md)及其候选输入。$h=f\mathbf1_{\{U_f<\delta\}}$、$b=f-h$，取[端点下盖](band.md#弱点处的端点下盖)所需的小固定 $\delta>0$。$V_h$ 为三次直径势，$M_n=\int h V_h^n$。则对各整数 $n\ge1$，
$$
    \boxed{\qquad q(b)\le C^n(n-1)!\,B_n(f).\qquad}                 \tag{1}
$$
说明为什么不能只从 $B(f)\gtrsim H(f)$ 和完全单调性直接得到。若异处另有大质量弱部，$H(f)$ 可主要来自极低频。以下把几何速度的一端限制到平方势有固定下界的位置，才在同一批端点上去低频。

## 先扩大一次强点集

对任意固定 $0<\epsilon<\delta$，写 $F_\epsilon=\{U_f\ge\epsilon\}$。则
$$
          \boxed{\quad
        q(f\mathbf1_{F_\epsilon})
                        \le C_\epsilon q(b)+ C_\epsilon^n M_n .
             \quad}                                                 \tag{2}
$$
式中乘 $q(b)$ 的常数不随 $n$ 增长。取[磁荷分配](supply.md) $\mu$，将其分成 $\mu_b=\mu|_{F_\delta}$ 和其余部分 $\mu_h\le h$。由该稿 (2)–(3)，
$$
       E_3(\mu_b)\le C|\mu_b|\le Cq(b),\qquad
       c\epsilon\le V_\mu\le C(V_h+V_{\mu_b})
                         \quad\text{于 }F_\epsilon .
$$
故 $F_\epsilon$ 在 $F_\delta$ 外的部分可用两组上盖。在 $V_h\ge c'\epsilon$ 处用 $h$ 总量至多 $(c'\epsilon)^{-n}M_n$。另一组 $V_{\mu_b}\ge c'\epsilon$，对它的 $f$ 限制取一份分配，用[容量尾界 (2)](supply.md#给各个部分分配磁荷)给该处磁荷至多 $C_\epsilon E_3(\mu_b)$。按 GHS 次可加性加起即得 (2)。

## 只保留外部已有代价的层

记 $a_r(x)=g(r)q(f\mathbf1_{B(x,r)})$、$S_r(x)=\sum_{l\ge r}a_l(x)^2$，$r,l$ 遍历二幂。取 $\mu$ 特别为先加入 $b$ 后加入 $h$ 的分配，则 $\mu(F_\delta)=q(b)$。对 $x\in F_\delta$，按[接合稿 (2)–(3)](cover.md#从外向内只累计到一)，属于好半径 $\mathcal G(x)$ 的 $a_r^2$ 之和至少为 $c\delta$。其中 $S_r(x)<c\delta/2$ 的所有项相加至多 $c\delta/2$。称其余好半径为本页的选取层，则
$$
            q(b)\le C_\delta\int_{F_\delta}
                          \sum_{r\ {\rm 选取层}}a_r(x)^2\,d\mu(x).
                                                                    \tag{3}
$$
只要 $|y-x|\le(A+1)r$，其中 $A$ 是[高处双选择](high.md)的固定常数，就有
$$
                  U_f(y)\ge c_A S_r(x)\ge c_A c\delta/2 .
$$
因为每个 $l\ge r$ 的 $B(x,l)$ 均含于 $B(y,2^k l)$，$2^k\ge A+2$ 可固定，按相同层偏移及滑动幂比较。取 $\epsilon<\delta$ 充分小使这些 $y$ 全在 $F_\epsilon$，取值与 $\tau,n$ 无关。

对 (3) 中满足[高处稿 (2)](high.md#双选择)的项，按[接合稿 (4)](cover.md#测度积分中的重数)作相同求和，且 $\beta_f$ 所计两端均在 $F_\epsilon$，得到总费用上盖
$$
        C_{\delta,\tau}\beta_f(F_\epsilon\times\mathbb R^2).
$$
对其余集中项用[接合稿 (8)](cover.md#若质量集中改用更小的层)，在该式的 $y$ 积分中只用 $F_\epsilon$。同样交换并按层求和，由扩大的固定阈值 $D_*$ 和 (2) 得
$$
 \begin{aligned}
    \text{集中项总费用}
       &\le C_\delta\tau^{2a}
                  \int_{F_\epsilon}\min(1,U_f)\,d\mu\\
       &\le C_\delta\tau^{2a}
                  [C_\epsilon q(b)+C_\epsilon^n M_n].
 \end{aligned}
$$
这里 $a>1/2$ 是滑动幂下端。取 $\tau$ 为充分小固定二幂，吸收第一项，得
$$
        q(b)\le C\,\beta_f(F_\epsilon\times\mathbb R^2)+C^n M_n .
                                                                    \tag{4}
$$

## 低频和正频率

用[端点低频 (1)](band.md#低频上盖)，对任意 $0<u<1$，
$$
 \begin{aligned}
       \beta_f(F_\epsilon\times\mathbb R^2)
            &=\int_{x\in F_\epsilon}e^{-\lambda}d\beta(x,\lambda)\\
            &\le C u\,q(f\mathbf1_{F_\epsilon})
                      +(n-1)!\,u^{1-n}B_n(f).
 \end{aligned}
$$
先用 (2)，再取充分小的固定 $u$，将含 $q(b)$ 的项吸收到 (4) 左侧。结合[弱部分 (3)](band.md#任意固定阶)，即得 (1)。所有选择 $\delta,A,\epsilon,\tau,u$ 按此顺序，均不依赖 $n$。

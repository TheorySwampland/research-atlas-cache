# 表面键的远处总响应与首矩

沿用[逐点式](point.md)的 $\mathbf x,y_j(h),a,b_i,B_h$ 及
$$
  A_h=\prod_j\sigma_{y_j(h)},\qquad
  w_{i,h}=\operatorname{Cov}_H(\varepsilon_i,A_h),\qquad
  V_m(\mathbf x)=\sum_{h\ge m,i\in P} w_{i,h}.
$$
令 $L,P(r,s)$ 为[热系数稿](heat.md)的记号，$m$ 为整数。以 $E_0$ 表全格期望，$\varepsilon^{[s]}$ 为高度 $s$ 处一枚平行于 $e_1$ 的单位键。置
$$
                    d_s=E_0\varepsilon^{[s]}-E_H\varepsilon^{[s]} .
$$
则 $d_s\asymp P(1,s)$。对 $m\ge K R$，$K$ 充分大而固定，有
$$
 \boxed{\quad
      c_\partial V_m(\mathbf x)
        = d_{m-1} L(A_0)
              \left[1+O\big((R/m)^\zeta+m^{-\eta}\big)\right]
                           \asymp g_R^n P(R,m).\quad}                 \tag{1}
$$
$L$ 只在**全格**中定义。$\eta$ 来自整层标定，$\zeta$ 来自热秩一。另有
$$
          \sum_{b_i\ge m} w_{i,h}\asymp g_R^n P(R,m),                 \tag{2}
$$
左侧同时对 $i,h$ 求和。特别地，按 $w_{i,h}$ 归一的分布在空间和高度上都具有一致可积的第一矩，长度单位为 $R$。

## 离墙足够远时的亏量

以高度 $s$ 的短键为中心，取离中心半径 $s/2$ 的完整盒面。给定盒面时两种模型内部核相同，故[偶混合](../../../20261211-tangent-uniqueness/thermal/even.md)给 $d_s\le C P(1,s)$。下界在被删去的下半空间中取两枚 $u,v$，它们到键及彼此的距离与 $s$ 可比，在被删区域中两点间的线段有半宽 $c s$ 的完整缓冲。由[整盒删除 (2)](../../../20261211-tangent-uniqueness/harnack/surface.md)，
$$
  C q_s d_s\ge \operatorname{Cov}_0(\varepsilon^{[s]},\sigma_u\sigma_v)
                          \ge c q_s P(1,s).
$$
下界用[双臂分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)。可先在有限自由图中删除所需半盒，再随宿主扩大。故 $d_s$ 两侧成立。

令 $s\gg R$，取 $A_s$ 中最低的一点为中心，在半径 $c s$ 处取完整面。先把 $A_s$ 投至半径 $C_1 R$ 的包围面，得到有界偶函数 $F$，如[热系数稿 (3)](heat.md)，$L(F)=L(A_0)$、$\|F\|_\infty\le C g_R^n$。再将 $F-E_0 F$ 投到半径 $c s$ 的面，得 $J_s$，全格与自由半空间共用同一函数。由偶混合及[热秩一 (1)](../../../20261211-tangent-uniqueness/thermal/rank.md)，
$$
 \begin{aligned}
       \|J_s\|_\infty &\le C g_R^n P(R,s),\\
       E_0 A_s-E_H A_s
                &= L(A_0)d_s
                         +O\big(g_R^n P(R,s)(R/s)^\zeta\big).
 \end{aligned}                                                       \tag{3}
$$
第二式在热秩一中以任意格面图样的归一指示作外记录，再按半空间实际面分布积分。误差上盖不依赖该分布与全格面分布的密度比。

## 层费用也带同一热系数

在高度 $s$ 用[整层标定 (7)](../front.md)时，直接使用 $J_s$。改动底面任意站不改变它的投影定义。支撑直径 $O(s)$，离底面有固定比例 $s$ 的缓冲。因而
$$
       E_H A_s-E_H A_{s-1}
            =c_\partial\sum_i w_{i,s}
                  +O\big(g_R^n P(R,s)s^{-1-\eta}\big).               \tag{4}
$$
由[准乘](../../../20261211-tangent-uniqueness/thermal/product.md)及[偶通道上幂](../../../20261211-tangent-uniqueness/thermal/wedge.md)，对 $s\ge m$ 有 $P(R,s)\le C P(R,m)(m/s)^{2\alpha}$，$\alpha>1/2$。因此余误之和至多 $C g_R^n P(R,m)m^{-\eta}$。把左边望远镜，用 (3) 及[分离磁积的热系数](heat.md)，得到 (1)。若整层标定前未先投到 $c s$ 面，绝对误差在 $m/R$ 很大时可能盖住主项。

## 横向尾部

取二幂壳 $B\le b_i<2B$，$B\ge K R$。于是 $a\le2B$，每个高度的候选底键数至多 $C_n B^2$。给底键取半宽 $c B$ 的贴壁缓冲，中心化投影至多 $C B^{-3}$。其余磁组在分开的缓冲内投影。写 $l=\max(R,a)$，则
$$
       0\le w_{i,h}\le C B^{-3}g_R^n P(R,l)(l/B)^3 .                \tag{5}
$$
在 $a$ 远大于 $R$ 时，先按 (3) 投到 $c h$ 的完整面，在半空间下再减均值，上确界至多 $C g_R^n P(R,l)$。在 $a\le C_2 R$ 时，用[逐点上盖 (2)](point.md)证明中的单点投影之积代替它们，在半空间下减均值，上确界至多 $C g_R^n$，与所需同阶。此时 $C_2$ 可以固定得足够大，覆盖前一情形的门槛。若 $B$ 还远大于 $l$，将所得偶中心化磁组从半宽 $C l$ 的贴壁半盒送到半宽 $c B$ 的半盒，取[表面三次](../../surface/third.md)，多得 $(l/B)^3$。否则这最后一个因子只差有界倍数。所选缓冲在 $B\gg l$ 时可分别以最近底点和磁组投影中心取心，在 $B\asymp l\gg R$ 时磁组只须用足够小比例的完整盒，故两区可始终分开。

记 $p_+=1+2\gamma<5/2$。由热下幂和滑动界，$P(l,B)\gtrsim (l/B)^{p_+}$ 于 $l\le B$，故
$$
         P(R,l)(l/B)^3\le C P(R,B)\quad (R\le l\le2B).
$$
壳内至多 $C B^3$ 项，(5) 总计 $C g_R^n P(R,B)$。由上幂对 $B$ 求和得 (2) 上界，(1) 直接给下界。

由 $b_i\ge a$，且 $|i-z_1|_\infty\le b_i+C_0R$，从 (2) 可取任意 $0<p<2\alpha$ 得
$$
       \sum_{i,h} w_{i,h}
         \left(1+\frac{h+|i-z_1|_\infty}{R}\right)^p
                                      \le C_{n,c_0,C_0,p}g_R^n .
$$
在低高度，因 $B_h\ge R/a$ 于 $a\le R$，[逐点式 (3)](point.md)另给
$$
       \sum_{1+h\le \delta R,i} w_{i,h}
                        \le C g_R^n\delta^{1+\kappa-\gamma}
                             \qquad(0<\delta\le1).
$$
这些估计同时排除归一权向无穷远或零高度集中。

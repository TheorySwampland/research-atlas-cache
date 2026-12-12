# 最浅根的正向振幅

**条件证明。** 使用[中转 (1)、(2)、(5)](../relay.md)、[线段屏蔽](../screen.md)、[任意正背景中的全记录](../hull.md)、[全正壁](../positive.md)。只用全正外壁预测和均值之差。所有常数都与洞形、深度、周期无关。

设 $h$ 为有界非负整数深度，$h(0)=0$，正钉集 $D=\{(y,z):z\le-h(y)\}$。取 $u=(0,0,1)$，$w_r=(0,0,r)$，$b_D=\chi_D(\sigma_u)\ge1$，$\Sigma_r=\partial Q_r(0)\setminus D$ 是以原点为心的**完整**立方盒外壁去掉硬钉。对 $r\ge2$ 令
$$
   p_D(r)=E_D[\sigma_u\mid\Sigma_r\equiv+]-E_D\sigma_u,\qquad
   S(h)=\sum_{y\in\mathbb Z^2}
             \frac{d_h(y)}{(1+|y|_\infty)^3}.
$$
全正记录使条件均值最大。由分隔性，$p_D$ 非增。结论为
$$
 \boxed{\qquad
      p_D(r)\asymp\Gamma_D(\sigma_u,\sigma_{w_r})/g_r
                      \le C b_D/r^3\qquad(r\ge2).
       \qquad}                                                       \tag{1}
$$

## 先把清洁区域钉正

固定充分小的 $\epsilon>0$，$r$ 充分大，令 $s=\lceil\epsilon r\rceil$。在中环取
$$
     U=\{x:r/3\le |x|_\infty\le 5r/6,\
                     \operatorname{dist}_\infty(x,D)\ge s\}.
$$
将 $U$ 全部钉正，记新律为 $\nu$。有
$$
           0\le E_\nu\sigma_u-E_D\sigma_u
                     \le C_\epsilon\Gamma_D(\sigma_u,\sigma_{w_r})/g_r .
                                                                        \tag{2}
$$
确实，$U$ 周围厚度 $c s$ 的缓冲外壁可用至多 $C_\epsilon$ 枚半宽 $c' s$ 的清洁盒覆盖，每盒有完整的大倍缓冲。各盒心可先竖直向上到高度 $r$，再水平移到 $w_r$，全程离正钉和 $u$ 至少 $c s$。到正钉的距离在上行时不减，因为正钉集向下封闭。若起点在非正高度，因原点下方整列正钉，其水平坐标必须离原点至少 $c s$；在正高度的点可直接上行。用[中转 (5)](../relay.md)及内区 Harnack 即得 (2)。

令 $J=\Sigma_{\lfloor r/4\rfloor}$。在 $\nu$ 中，环带 $\lfloor r/4\rfloor<|x|_\infty<r$ 的中间三分之一，每个位置在其 $2s$ 邻域内都有长 $s$ 的竖直正钉段。若距 $D$ 小于 $s$，从最近正钉沿原列往下取。否则从该点往上取，整段都在 $U$。故按[线段屏蔽 (1)](../screen.md)，
$$
       \sup_j\left|\frac{\nu(J=j\mid\Sigma_r\equiv+)}
                            {\nu(J=j)}-1\right|\le C\epsilon.       \tag{3}
$$
这里须先强制 $U$，才能对余下环带统一用屏蔽。该强制的费用已经计在 (2)，常数 $C$ 与 $\epsilon$ 无关。

## 吸收

写 $F(j)=E_D[\sigma_u\mid J=j]$。给出 $J$ 后内区核不随 $U,\Sigma_r$ 改变。由 (3)，在 $\nu$ 中再强制 $\Sigma_r$ 全正的代价至多
$$
           C\epsilon E_\nu[\max F-F(J)]
                      \le C\epsilon p_D(\lfloor r/4\rfloor).
$$
这是因为 $E_\nu F(J)\ge E_D\sigma_u$，减掉常数 $\max F$ 不改变两概率之差。额外强制 $U$ 只增大内点预测。连同 (2) 得
$$
       p_D(r)\le C_\epsilon\Gamma_D(\sigma_u,\sigma_{w_r})/g_r
                        +C\epsilon p_D(\lfloor r/4\rfloor).          \tag{4}
$$
在上半空间内，$\Gamma_D(\sigma_u,\sigma_{w_r})/g_r$ 在固定倍半径下可比。选 $\epsilon$ 使乘上四倍半径的比较常数后 $C\epsilon$ 仍小于 $1/2$。从小向大归纳得到 (1) 的第一条上盖。起始有界半径补成水平正壁后用 GHS 与[全正壁 (1)](../positive.md)。最后在 $w_r$ 周围清洁盒用中转 (1)，配对 $\sigma_u,T_t$。因 $\chi_D(\sigma_{w_r})\ge \chi_+(\sigma_{w_r})\gtrsim r^3 g_r$，即得 (1) 末项。

反向在高度 $2r$ 的点周围半宽 $cr$ 的完整盒测它的预测，其绝对值至多 $Cg_r$。给出 $\Sigma_r$ 后根的预测减均值的一阶绝对矩至多 $2p_D(r)$。条件化后相乘，故
$$
             \Gamma_D(\sigma_u,\sigma_{w_{2r}})
                           \le C g_r p_D(r).                        \tag{5}
$$
按固定倍比较移回 $w_r$ 即可。

还将使用
$$
        \max h\le 2k,\ k\ge32
              \quad\Longrightarrow\quad
                 b_D\le C k^3 p_D(\lfloor k/8\rfloor).              \tag{6}
$$
在深度 $2k$ 的完整正壁上将其余正钉看作额外背景。给出 $\Sigma_{\lfloor k/8\rfloor}$ 时，$T_t$ 的预测振幅由[全记录 (2)](../oscillation.md)至多 $C k^3 L_t$，先将 $T_t$ 换成其上方清洁盒预测。根的条件预测减均值后一阶绝对矩至多 $2p_D(\lfloor k/8\rfloor)$。分隔后相乘并送远，得到 (6)。

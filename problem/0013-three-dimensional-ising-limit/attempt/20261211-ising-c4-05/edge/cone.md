# 任意斜率上盖下的两端乘积

**条件证明。** 使用[正向振幅](record.md)的中环补钉、[中转](../relay.md)、[线段屏蔽](../screen.md)、[图样赔率](../../20261211-tangent-uniqueness/box/posterior.md)与[高度 (1)–(3)](../height.md)。这里用向上高度 $f$，允许正负两种方向。只在本页特别注明时要求两侧锥约束。

设 $f$ 为有界整数高度，$f(0)=0$，且
$$
                         f(y)\le L|y|_\infty .                        \tag{1}
$$
令 $D=D_f=\{(y,z):z\le f(y)\}$，$u=(0,0,1)$，$w_s=(0,0,s)$，$T_t=\sigma_{w_t}$，$b_f=\chi_D(\sigma_u)$，$K=\lceil 20(1+L)\rceil$。写 $\Sigma_r=\partial Q_r(0)\setminus D$，定义两端正偏差
$$
 \begin{aligned}
  p_f(r)&=E_D[\sigma_u\mid\Sigma_r\equiv+]-E_D\sigma_u,\\
  q_f(r)&=\lim_{t\to\infty}
      \frac{E_D[T_t\mid\Sigma_r\equiv+]-E_D T_t}{L_t},\\
  W_f(r)&=\chi_D(\sigma_{w_{Kr}})/g_r .
 \end{aligned}
$$
$L_t$ 是完整水平正壁的标准配对，$q_f$ 是加钉 $\Sigma_r$ 的容量增量。则对全部整数 $r\ge2$，
$$
 \boxed{\quad
       p_f(r)\asymp_L \Gamma_D(\sigma_u,\sigma_{w_{Kr}})/g_r,\qquad
       q_f(r)\asymp_L W_f(r),\qquad
       b_f\asymp_L p_f(r)q_f(r).
       \quad}                                                        \tag{2}
$$
因此小幅度相对误差可同时从内端和外端取得，不要求不同尺度坡度的和有界。

## 两个方向的正偏差

固定倍率内，$W_f(r)$ 在各尺度可比。与根配对的 $\Gamma_D(\sigma_u,\sigma_{w_{Kr}})/g_r$ 亦如此。按 (1)，高度 $s$ 的轴点有半宽 $c_Ls$ 的完整清洁盒。沿轴作 Harnack 即得，远端先取得足够远再送极限。

内端证明照[正向振幅 (2)–(5)](record.md)。中环的清洁点与 $w_{Kr}$ 之间先沿竖直方向上行，距正钉只增不减。再横移时按 (1) 有至少 $r$ 的清洁余量。目标站沿轴在有限倍率处，故吸收和反向比较完全相同。小尺度的下盖用竖轴上的有界步数有限能与二值中转。

外端则在 $r<|x|_\infty<4r$ 作同样的中环补钉。取 $\epsilon>0$ 充分小，$s=\lceil\epsilon r\rceil$，把 $5r/4\le|x|_\infty\le 15r/4$ 中距 $D$ 至少 $s$ 的所有站 $U$ 补正。由[中转 (5)](../relay.md)作用于 $T_t$ 和这批清洁点，再送远，此步费用至多 $C_{\epsilon,L}W_f(r)$。强制 $U$ 后每个中环点要么靠近原正钉的向下线段，要么向上有长度 $s$ 的新钉段。故[线段屏蔽 (1)](../screen.md)给 $\Sigma_{4r}$ 在再强制 $\Sigma_r$ 全正时的密度变化至多 $C\epsilon$。把 $T_t$ 在外壁的预测减去其最大值，正如正向振幅稿 (4) 所做，得
$$
             q_f(r)\le C_{\epsilon,L}W_f(r)+C\epsilon q_f(4r).
$$
选 $\epsilon$ 使固定倍比较后可吸收。对每个固定的有界 $f$，当 $r\gg 1+\|f\|_\infty$ 时，$q_f(r)\le Cr^3$。只须在最低完整基面上用[任意正背景的全记录](../hull.md)于 $\Sigma_r,T_t$。同一情形由 GHS 补成最高完整平面，再用[全正壁 (1)](../positive.md)，得 $W_f(r)\ge c_L r^3$。故从大向小可得一致上盖，固定有界小半径用 $q_f(r)$ 非减和轴上 Harnack。

## 一阶绝对矩与乘积

内外壁 $\Sigma_r,\Sigma_{2r}$ 的联合密度相对边际乘积有固定上盖，由[实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)及[中转稿 (4) 后的分片](../relay.md)。在两张壁上分别测 $\sigma_u,T_t$ 的预测。中心化后的一阶绝对矩均至多为正偏差的两倍。分隔后相乘再送远，得
$$
         b_f\le C p_f(r)q_f(2r)\le C_L p_f(r) W_f(r).
$$
反向在 $w_{Kr}$ 的清洁盒用中转 (1)，得 $b_f\ge c_L p_f(r) W_f(r)$。将第一处上盖改用 $\Sigma_{\lfloor r/2\rfloor},\Sigma_r$，就有 $q_f(r)\gtrsim_L W_f(r)$。有界小 $r$ 可用 $q_f(r)\ge H_D(\{u\})\ge b_f/2$，因为全正壁记录的外部预测达最大。这样得到 (2)。

## 在粗环内任意改动

若 $f,f'$ 都满足 (1)，两张正钉集只在
$$
                      r\le |x|_\infty\le M r
$$
之间有差，则
$$
                       b_f/b_{f'}\asymp_{L,M}1 .                    \tag{3}
$$
确实在 $\Sigma_{\lfloor r/4\rfloor}$ 的内预测相同，在 $\Sigma_{\lceil4Mr\rceil}$ 的外预测相同。两张壁各自的图样边际在两系统中有固定的相对密度上下界。将共同正钉集为背景，把两系统分别看作钉住所需的不同站；这些变化与目标壁有固定比例间隔，用图样赔率即可。正偏差是同一个非负的「最大预测减预测」的均值。故内端 $p$ 与外端 $q$ 在相应的壁上均可比。应用 (2) 及固定倍槽位的比较即可。小 $r$ 时内端用有限能，根未钉。特别，若 $|f(y)|,|f'(y)|\le L|y|$，水平距离 $r$ 到 $2r$ 档内的任意更改可取 $M=2(1+L)$。

进一步，令 $f_{\mathrm{in}}, f_{\mathrm{out}}$ 为同一两侧锥高度 $f$ 在 $|y|<r$ 和余下各列的限制，未保留的列取零。则
$$
                  b_f\asymp_L b_{f_{\mathrm{in}}}
                                      b_{f_{\mathrm{out}}}.          \tag{4}
$$
在内壁上，$f$ 和 $f_{\mathrm{in}}$ 有完全相同的内预测，在外壁上 $f$ 和 $f_{\mathrm{out}}$ 有完全相同的外预测，即使其余变化无界远，边际密度比较仍只用固定比例缓冲的分片。用同一论证将 $f_{\mathrm{out}}$ 的内端、$f_{\mathrm{in}}$ 的外端分别与零图比较。将三份 (2) 相除，零图的 $b$ 等于一，即得 (4)。该式是单次切分的常数比较，多次应用时不能省去这些常数。

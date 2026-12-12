# 非齐次温度窗的偶混合

承接[局部比较](local.md)、[单键振荡](variation.md)、[外键传递](transport.md)及[变温热差 (1)](response.md)的候选输入。完整盒 $Q_{2l}$ 中 $|J-\beta_c|\le B/\mathcal T_R$，$l\le R$，外图任意零场铁磁。$F$ 翻号偶，支在 $Q_r$，$G$ 在 $Q_l$ 外，$1\le r\le l/C_0$。则
$$
         \boxed{\quad
           |\operatorname{Cov}_J(F,G)|
              \le C\,(p_l/p_r) E_J|F|\,E_J|G| .
          \quad}
 \tag{1}
$$
亦即 $F$ 向半径 $l$ 外投影减均值的上确界至多 $C(p_l/p_r)E_J|F|$。常数独立于边界条件的稀有程度。由于固定面以外的图不影响内条件律，用基准零场自由盒作比较，也给常数倍的任意两种外自旋图样之间的振荡。以下不处理盒内实场。

## 两个尺度的外键

取两站 $i,j$ 位于半径 $C_*r$ 内，$x,y$ 在距中心可比于 $l$ 的内壳上且留固定比例缓冲，$r$ 充分小于 $l$，$C_*$ 固定。记
$$
              w(i,j)=\operatorname{Cov}_J(\sigma_i\sigma_j,
                                               \sigma_x\sigma_y).
$$
有
$$
                     0\le w(i,j)\le C q_l q_r p_l/p_r .
 \tag{2}
$$
先取内端的一对标准站 $u,v$，间距为 $l$ 的小固定比例，中心取在 $i$。有 $w(u,v)\le C q_l^2$。若 $x,y$ 也相隔固定比例 $l$，分开四小盒投影即得。若 $s=1\vee|x-y|$ 很小，先将 $\sigma_x\sigma_y$ 投影在两者附近、尺度 $C s$ 的共同壳上，代价 $C q_s$。再按[粗偶比较 (2)](variation.md)投向 $c l$ 的外面，减均值后的上确界为 $C q_l$。$u,v$ 各付 $C g_l$。这证明标准站的界。重合站给零差。

将上述 $w$ 看成新增外键 $xy$ 的导数。[热差 (1)](response.md)在 $i$ 附近半径 $c l$ 的盒给
$$
               \operatorname{Cov}_J(A_e,\sigma_x\sigma_y)
                                    \le C p_l q_l ,
$$
$e$ 自 $i$ 出发。再用同一比较的下界，这次盒半径为 $1\vee|i-j|=u'$ 的充分大固定倍，得到 $w(i,j)\le C(q_{u'}/p_{u'})p_l q_l$。有界小 $u'$ 时取足够大的固定格盒，仍需处理间距低于外键传递的最小格距的情形。可直接用[传递 (1)](transport.md)第三行对有界的 $\sigma_i\sigma_j$，再用固定盒热差下界。因 $q_{u'}/p_{u'}\le C q_r/p_r$，得 (2)。没有使用近临界热臂概率本身的准乘性。

## 双臂与任意偶读数

在两副本分歧域和一致域取实 FK 键，令 $Z(r,l)$ 为从半径 $r$ 到 $l$ 有两个域同时实穿越的概率。按 t16v [偶混合 (4)](../20261211-tangent-uniqueness/thermal/even.md)的薄簇证明，固定大 $D$ 后可得
$$
      Z(r,l)\le \epsilon[Z(Dr,l)+Z(r,l/D)]
          + \frac{C_\epsilon}{(r^3 g_r)^2(l^3g_l)^2}
                 \sum_{i,j,x,y}\mathbf P
                 (i\xleftrightarrow S x,\ j\xleftrightarrow T y).
 \tag{3}
$$
各位置落在内外两片固定比例壳上，距中心分别 $\asymp r,\asymp l$。只用[近临界传递的薄簇输入](transport.md#只需要磁量级的步骤)。具体可在半径 $4r,l/4$ 两处以有限个小盒覆盖。两种域的穿越在两处各有一枚局部穿越簇。若当中一枚质量不足相应 $c_\epsilon s^3g_s$，给该小盒外的记录后保留更短双臂，薄簇尾即给误差。否则对两枚跨越簇在两端分别数站，得和式。小半径可直接用一站下界，$D$ 先固定再令 $\epsilon$ 小。实双臂固定点权至多 $w(i,j)/4$，由[双域分解](cell.md#行列式的来源)。故 (2) 给和式项至多 $C_\epsilon p_l/p_r$。先选 $\epsilon$ 吸收两个定倍尺度比，再按半径比归纳得 $Z(r,l)\le C p_l/p_r$。

对有界偶函数和外读数取两份独立配置的差积，给定域标与实键，若任一域无实穿越，则可在内组交换两份自旋或交换并同时翻号，条件平均消去。于是协方差绝对值至多 $2 Z(r,l)\|F\|_\infty\|G\|_\infty$。再把两端分别向缓冲面作条件投影，局部相对赔率给两投影上确界至多 $C E_J|F|,C E_J|G|$。半径只变固定倍数，得 (1)。这个证明保留了外部单键比较作为前件，不需预先有非齐次剖面的热秩一。

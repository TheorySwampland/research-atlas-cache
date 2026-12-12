# 正硬钉下二点损失的二次上盖

本页把 t13v [实场下盖 (1)][weak] 的局部弱场判断推进到正硬钉。核心是先拆去单站的归一化，再沿 $p_i=\tanh h_i$ 的直线积分。只需 t13t [双流删除 (2)][delete] 的两条有限图恒等式和 GKS、GHS。

## 任意有限铁磁图

有限零场铁磁二体图 $G$，同一字母写二点 $G_{ij}$。$0\le h_i\le\infty$，令 $p_i=\tanh h_i$，硬钉时取一。记 $\Gamma_h$ 为带场截断二点，$U(a,b,i,j)=-\kappa_{4,0}(a,b,i,j)$。则
$$
       \boxed{\qquad
       0\le G_{ab}-\Gamma_h(a,b)
                 \le \tfrac12\sum_{i,j} U(a,b,i,j) p_i p_j .
                     \qquad}                                      \tag{1}
$$
位置可重合。小剂量时二次系数精确。对单站施场，任意强度下均为等号。式 (1) 不取对数，不能将 $p$ 直接用在[原对数式][weak]。

### 删除压差

写 $P_G(h)=\log E_0 e^{h\cdot\sigma}$。若 $D$ 为自由删图，缺站二点补零，则对有限正场
$$
   0\le P_G(h)-P_D(h)\le
       \sum_{i\notin D}\log\cosh h_i
                 +\sum_{i<j}p_i p_j(G_{ij}-G^D_{ij}).               \tag{2}
$$
首项是精确的孤站代价。在 $D$ 上补回孤站后逐键恢复。任一中间图仍记 $G$，对正在恢复的键 $uv$，压强的键导数为 $Q_{uv}(h)-Q_{uv}(0)$，其中 $Q$ 表该图原二点矩。令 $H_i(s)=\operatorname{arctanh}(s p_i)$，$0\le s\le1$。由[删除式 (2) 的次式][delete]，
$$
  \partial_{H_i} Q_{uv}(H)=
       \sum_{(x,y)=(u,v),(v,u)}
           G_{ix}\, E^{ix,\varnothing}_0
                [e^{-2(P_G(H)-P_{G\setminus K}(H))}
                                     m_{G\setminus K}(y;H)] .
$$
这里随机根分量 $K$ 总含 $i$，缺站磁化取零。GKS 给压差至少为 $\log\cosh H_i$，故
$$
  e^{-2(P_G(H)-P_{G\setminus K}(H))}\le1-s^2p_i^2,\qquad
  m_{G\setminus K}(y;H)\le s\sum_j G^{G\setminus K}_{yj} p_j .
$$
后一式由 GHS 分成各站单独施场，再用单站精确公式。前一式的因子正好消去 $H_i'(s)$ 中的分母。因此
$$
       \frac d{ds} Q_{uv}(H(s))
             \le s\sum_{i,j} p_i p_j
                         \operatorname{Cov}_0(\sigma_u\sigma_v,
                                                         \sigma_i\sigma_j).
$$
确实应用同一删除式在零场再沿 $H_j$ 求导，导数只打在删图磁化上，就得到右边的各个系数。零场的这个协方差对 $i=j$ 为零。积分 $s$，再对键积分，利用 $\partial_{J_{uv}}G_{ij}=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_i\sigma_j)$，得 (2)。

### 根分量

$G_{ab}=0$ 时两站在不连通分量，直接成立。否则按[删除式 (2) 首式][delete]令 $K$ 为 $ab$ 的双流根，$D=G\setminus K$，于是
$$
      \Gamma_h(a,b)/G_{ab}=E_0^{ab,\varnothing}
                                   e^{-2(P_G(h)-P_D(h))}.
$$
每一 $K$ 上由 (2) 和 $1-e^{-v}\le v$ 对 $v\ge0$，
$$
  1-e^{-2(P_G(h)-P_D(h))}
       \le\sum_{i\notin D}p_i^2+2\sum_{i<j}p_i p_j(G_{ij}-G^D_{ij})
       =\sum_{i,j}p_i p_j(G_{ij}-G^D_{ij}).
$$
零场 Taylor 二次系数给 $G_{ab}E(G_{ij}-G^D_{ij})=U(a,b,i,j)/2$。取期望得 (1)，再送相应场到正无穷即可。固定有限站表的无限自由格及下文的有限附加边由自由耗尽传递。

## 局部正场与远处的一枚自由鬼点

在三维临界无限格，固定 $i$，两份正场 $A,B$ 支持在 $0<|x-i|_\infty\le r$ 及 $|x-i|_\infty\ge C_0 r$，$C_0$ 足够大固定。设 $p_x=\tanh A_x$，$q_l=G(0,\lfloor l\rfloor e_1)$。有
$$
   \boxed{\quad
   m_i(A+B)-m_i(A)\ge\frac{m_i(B)}2
      \left[1-C\sum_{x,y}p_x p_y q_{\max(|x-i|_\infty,|y-i|_\infty)}
                                                        \right].\quad}   \tag{3}
$$
误差只计到原点的两枚内端半径，与它们互相的短距离无关。

给 $B$ 加一枚自由鬼点 $o$，星号表示这张零场增广图。固定鬼点为正即在原格施加 $B$，$G^*_{io}=m_i(B)$。于是由 GKS，
$$
     m_i(A+B)-m_i(A)
       =m_i^*(A)-m_i(A)+\frac{\Gamma_A^*(i,o)}{1+m_o^*(A)}
       \ge\tfrac12\Gamma_A^*(i,o).
$$
任一内站 $x$ 有 $G^*_{xo}\le C G^*_{io}$，由[任意外图 Harnack][harnack]，或直接将[环带磁化 (1)](../annulus.md)用于 $m_x(B)$ 与 $m_i(B)$，各自二幂层仅错固定层数。又有 $G^*_{ix}\le C q_{|x-i|_\infty}$。事实上这就是仅施 $B$ 下 $i,x$ 的原二点，截断部分由 DSS 上盖到原二点，均值的积由无场缓冲的全正臂上盖到 $C q_r$。

零场四点换源给 $U^*(i,o,x,y)\le2G^*_{ix}G^*_{oy}$，交换 $x,y$ 亦然。因此按 (1)
$$
  G^*_{io}-\Gamma_A^*(i,o)
       \le C G^*_{io}
           \sum_{x,y}p_xp_y q_{\max(|x-i|_\infty,|y-i|_\infty)} .
$$
这就给出 (3)。零场四点在任一配对积上的上盖可参照[四点式 (2)](../growth.md)，其有限图部分只须换源。这里 $A,B$ 均可含正硬钉，$B=0$ 时不必作比。

[weak]: ../../20261211-ising-kac-fold/weak.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[harnack]: ../../20261211-tangent-uniqueness/harnack/extension.md

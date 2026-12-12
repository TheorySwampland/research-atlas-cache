# 固定底面记录后半环带中的正传递收缩

**ising-c4-05，条件证明。** 在半空间 $H=\{x_3\ge1\}$ 每个底面位置 $x_3=1$ 任给实场 $|h_i|\le\beta_c$，包括由真实零层自旋确定的任意符号。其余为原临界最近邻、零体场。写 $\Sigma_s=H\cap\partial Q_s(0)$。给定 $\Sigma_s$ 的图样 $b$，对 $\Sigma_{4s}$ 上的函数 $f$ 记
$$
                       K_s f(b)=E[f\mid\Sigma_s=b].
$$
所有底面场始终固定。可在外壁还远的有限自由上半盒中先算，也可取无限体积。关于 $\Sigma_s$ 的条件律只需其与外侧连接的地点有全支撑。对本页的有限实场这自动成立。

[壁上逐图样比较](wall.md)给出如下结论。对内层图样的每次向上翻一站 $i$，以 $\nabla_i$ 记新值减旧值。存在严格递增函数 $A_s(b)$、$\Sigma_{4s}$ 上递增非常数函数 $B_s(c)$，两者上确界范数均至多通用常数，使下式对所有递增 $f$ 成立。以 $\nu$ 记 $c$ 在任一固定 $b_*$ 下的条件律，
$$
   \boxed{\qquad
   \nabla_i K_s f(b)
       \asymp (\nabla_i A_s(b))\,\operatorname{Cov}_\nu(f,B_s).
   \qquad}                                                         \tag{1}
$$
允许两边都为零。比较常数与 $s$、底面图样、外层外面的铁磁几何和 $f$ 无关。外层外图只通过外层自旋与环带相连，比较时取定外图。若外层还钉住某些自旋，各比值和梯度只在两种内壁共同许可的外图样上计算，仍要求 $K_{s,R}f,K_{s,R}g$ 非常数才使用 (2)。下文只对充分大 $s$ 使用。

对 $R=4^k s$，记 $K_{s,R}=K_s K_{4s}\cdots K_{R/4}$。若 $f,g$ 是 $\Sigma_R$ 上的递增函数且 $K_{s,R}f,K_{s,R}g$ 非常数，任意两次内层有序变化 $e,e'$（可取两幅不同且逐点可比的图样之差），都有
$$
 \boxed{\quad
  \frac{\nabla_e K_{s,R} f\cdot\nabla_{e'}K_{s,R} g}
       {\nabla_{e'}K_{s,R} f\cdot\nabla_e K_{s,R} g}
        =1+O((s/R)^\gamma),\qquad k\ge1 .
       \quad}                                                      \tag{2}
$$
其中 $\gamma>0$ 一致。这里考察给定同一张底面下的相对影响，未在两种截断响应之间加固定绝对余量。该结论本身并不控制改变底面实现后，各个传递总量随格距的变化。

## 混合差分

写 $Z(b,c)$ 为 $s<|x|<4s$ 半环内的自旋配分，保留两端的入射键，舍掉只在单端图样内的键。$|\cdot|$ 取最大范数。则 $c$ 的条件密度 $\mu_b(c)$ 正比于 $Z(b,c)w(c)$，外部权 $w$ 与 $b$ 无关。给定 $b$ 后，$\mu_b$ 由铁磁系统边际得到，仍有 FKG 正关联。

取半环中 $z=(0,0,2s)$，记 $m(b,c)=E[\sigma_z\mid b,c]$。固定参考图样 $b_*,c_*$，取
$$
                 A_s(b)=m(b,c_*)/g_s,\qquad
                 B_s(c)=m(b_*,c)/g_s .
$$
范数上盖来自中心清洁盒的臂上界。对内站 $i$ 和外站 $j$，
$$
      \nabla_i\nabla_j\log Z(b,c)
                     \asymp \nabla_i A_s(b)\,\nabla_j B_s(c).       \tag{3}
$$
确实把两个给定符号在 $[-1,1]$ 上连续改变，记关联到的内部邻站集为 $I,J$。混合微分为 $\beta_c^2\sum_{x\in I,y\in J}\Gamma(x,y)$。固定中间参数时，[逐图样式 (2)](wall.md)把它夹在
$$
      \beta_c^2
          \left(\sum_{x\in I}a_x(\rho)\right)
          \left(\sum_{y\in J}a_y(\rho)\right)
$$
的两侧固定倍之间。$\rho$ 取充分小的固定倍 $s$，两侧可用同一半径，由 [式 (1)](wall.md) 及 Harnack 固定倍比较。首括号只依赖 $b$ 侧参数，第二个只依赖 $c$ 侧参数。$\partial_i m(b,c_*)=\beta_c\sum_{x\in I}\Gamma(x,z)$，与 $g_s$ 乘相应括号可比，因在清洁内区接到 $z$ 只需固定数目 Harnack 步。外侧的 $\partial_j$ 同理。因此积分即得 (3)。外层有些边棱站没有内向邻站，此时 $J$ 为空，等号两侧全零。内层每站至少有一枚径向朝外的邻站，故 $A_s$ 严格递增，$B_s$ 亦非常数。

## 比较两种外层边际

以下只需 (3)、$A_s,B_s$ 的有界性与 FKG。略去下标。令 $r_b=\mu_b/\nu$。对任意外层翻位，
$$
        |\nabla_j\log r_b|\le C\nabla_j B,\qquad
        C^{-1}\le r_b\le C .                                      \tag{4}
$$
第一式从 $b\wedge b_*$ 向两个端点分别沿单调路径求和，费用至多 $2\operatorname{osc} A$ 乘 $C\nabla_j B$。对外层图样再用单调路径，得 $\log r_b$ 振幅有界，再用 $\nu r_b=1$。由此亦有 $|\nabla_j r_b|\le C\nabla_j B$。记 $a=\mu_b B$。因
$$
      \operatorname{Cov}_{\mu_b}(f,B)
              =\operatorname{Cov}_{\nu}(f,r_b(B-a)),
$$
右边第二函数的每个单站差的绝对值至多 $C\nabla_j B$。$C B\pm r_b(B-a)$ 都递增，与 $f$ 用 FKG 得到上盖。反向用 $1/r_b$ 及 $\mu_b$ 下的 FKG 即可。故
$$
        \operatorname{Cov}_{\mu_b}(f,B)
                 \asymp\operatorname{Cov}_\nu(f,B).                 \tag{5}
$$
只有有界密度比时不能直接得到 (5)，这里还用了差分。

设 $b^+$ 是从 $b$ 翻正一站 $i$，$l=\mu_{b^+}/\mu_b$。由 (3)–(4)，$\nabla_j l\asymp\nabla_i A\,\nabla_j B$。用 FKG 两次夹住 $\operatorname{Cov}_{\mu_b}(f,l)$，结合 (5) 证明 (1)。

## 正锥中的相对误差

把各面上的函数模常数，只对递增函数定义偏序 $u\ge v$ 为 $u-v$ 递增。由 (1)，送入相邻小一层后，非零两像的全部单边梯度比的最大值与最小值之比至多 $D$，$D>1$ 是固定常数。记某层两像为 $u,v$，$a=\min\nabla u/\nabla v$，$b=\max\nabla u/\nabla v$。若 $b>a$，则 $u-av$ 和 $bv-u$ 均递增。下一步正传递为 $K$。在任一内边上计算
$$
       \frac{\nabla Ku/\nabla Kv-a}{b-a}
             =\frac{\nabla K(u-av)}
                    {\nabla K(u-av)+\nabla K(bv-u)} .
$$
其中一个分子核恒为零，则所有梯度比相同。否则上式的赔率在各边之间之比至多 $D$。所以新振幅至多旧振幅的 $1-1/D$ 倍，且新最小比不小于 $a$。从最外一步给出的 $b/a\le D$ 出发，迭代得 (2)。对多站有序变化，把单站梯度逐步相加即可。全程没有使用底面符号对称性。

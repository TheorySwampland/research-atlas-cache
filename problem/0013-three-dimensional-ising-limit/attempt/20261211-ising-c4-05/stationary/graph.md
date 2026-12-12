# 图上压力与高度相关的竖直变形

**条件证明，ising-05。** 用[压力同胚 (1)–(4)](homeomorphism.md)、[严格单调性](strict.md)、[闭柱连续性](weak.md)、[指数截深](tail.md)与[统一伸缩模 (1)](modulus.md)。取最高值为零的上半连续闭柱图 $u$，令 $P_Z(u)$ 为其唯一压力。将其提升到真正的柱尖位置，
$$
       \Pi_Z(u)=(x\mapsto(x,u(x)))_\# P_Z(u)
                        \quad\text{在 }\mathbb T^2\times\mathbb R .
$$
$u=-\infty$ 处质量为零。距离取三个坐标的最大值。以下常数与高度振幅、立柱间距及柱数无关。

## 结论

$\Pi_Z(u)$ 的支撑恰是全部有限柱尖的闭包。它有统一的下尾，
$$
                \Pi_Z(u)\{z<-K\}\le C e^{-c K}\qquad(K\ge1).
                                                                    \tag{1}
$$
该测度对 $Z,u$ 联合弱连续。设 $G$ 是三维闭集，$G_r$ 为其闭 $r$ 邻域。若 $\|u-v\|_\infty\le\epsilon$，两图的无穷深位相同，则
$$
 \boxed{\quad
        \Pi_Z(u)(G)\le \Pi_{T_tZ}(v)(G_{C\delta})+C\delta,
             \qquad\delta=(\epsilon+|t|^\beta)^{1/20}.
       \quad}                                                       \tag{2}
$$
$\beta$ 来自[相对幂模](relative.md)。两组柱尖可水平交错，只要它们的顶高有间隙就可用 (2) 区分。高度扰动的统一展开为
$$
   \boxed{\quad
      \mathcal C_Z(u+s f(\cdot,u))-\mathcal C_Z(u)
            =s\int f\,d\Pi_Z(u)+O(|s|^{1+1/20})
          \quad (|s|\le1/4)
       \quad}                                                       \tag{3}
$$
对全部三维取值在 $[-1,1]$、Lipschitz 常数至多一的 $f$ 成立，$-\infty$ 处的高度不改。平移后使用 (2) 时，提升的竖直位置要一同移回。

## 支撑与尾

支撑不等式可代入任意闭柱，不要求两图之差连续，见[闭柱稿 (5)](weak.md)。将 $u$ 截在 $-K+1$，用[指数尾](tail.md)得
$$
        \int(-K+1-u)_+\,dP_Z(u)
           \le \mathcal C_Z(u\vee(-K+1))-\mathcal C_Z(u)
           \le C e^{-cK},
$$
证明 (1)。给定有限柱尖 $(x,u(x))$ 的任意开邻域，取其中在该点严格正、非负、有界、Lipschitz 常数至多一的函数 $f$。对 $0<s<1$，$z\mapsto z-s f(y,z)$ 严格递增，因此 $u-s f(\cdot,u)$ 仍上半连续。它至少在一点严格降低。用[严格单调性](strict.md)和支撑性，$s\int f\,d\Pi_Z(u)$ 至少为该次容量降低量，故开邻域有正质量。反向包含直接由定义。

若 $Z_n\to Z$、$u_n\to u$ 为逐层闭柱收敛，由 (1) 图上测度紧，其任一弱聚点 $\pi$ 的水平投影按[同胚 (1)](homeomorphism.md)为 $P_Z(u)$。$\pi$ 支在 $z\le u(x)$，直接用逐层闭柱收敛。由 (1) 一阶矩一致可积，且
$$
       \int z\,d\Pi_{Z_n}(u_n)
              =\mathcal C_{Z_n}(u_n)
                 +\mathcal C_{Z_n}^*(P_{Z_n}(u_n))
                 \longrightarrow\int u\,dP_Z(u).
$$
故 $z=u(x)$ 在 $\pi$ 几乎处处成立，聚点唯一。

## 两片在三维分离

在三维取 $0\le a,b\le1$，两支撑距离至少 $r$，Lipschitz 常数至多 $C_0/r$，$0<r<1/4$。令 $a_u(x)=a(x,u(x))$，$b_u$ 同理，$-\infty$ 处置零。若 $0<s<c_{C_0}r$，$u+sa_u,u+sb_u,u+s(a_u+b_u)$ 都是闭柱图，因高度坐标的变换递增。则
$$
               0\le M_u(sa_u,sb_u)
                    \le C r^{-8}(1+|\log s|)^7 s^2.               \tag{4}
$$
$M_u$ 是[同胚 (3)](homeomorphism.md)中四项混差。

仅需说明该稿分箱在这里仍适用。先截深 $K$ 并在截深图自身评价两个函数。用每个水平闭胞最高值作离散化，以该柱顶在三维坐标中评价 $a,b$，升幅下整。格极限是所需闭柱图，因高度变换对 $x$ 连续、对 $z$ 递增。两批活动的三维尖端相隔至少 $rP$。按[同胚稿 (3)](homeomorphism.md)用半宽 $rP/1000$ 的三维小箱，补每箱上端的费用只读各自外壁。近处分开的两小箱只需在三维不交且有间隔，未用水平坐标分离。远处两胞的水平距离仍可用原估计。若不同活动箱的水平投影有重叠，每列最高值仍然只分到一个箱，因而新增的站组仍不交。送 $P$ 极限即得截深版。对原图，截深后升高和原图升高的结果有序，且差别只在起始高度低于 $-K$ 的列，较高者不超过 $-K+s$。同样用指数尾得到 (4)。

## 夹逼

取 $a$ 在 $G$ 为一、在 $G_r$ 外为零，取 $b$ 在 $G_{2r}$ 为零、在 $G_{3r}^c$ 为一，均取距离的分段线性函数。对两图分别使用[同胚稿压力唯一性的两行](homeomorphism.md)，得到
$$
 \begin{aligned}
      s\Pi_Z(u)(G)
         &\le\mathcal C_Z(u+sa_u)-\mathcal C_Z(u),\\
      s\Pi_{T_tZ}(v)(G_{3r})
         &\ge\mathcal C_{T_tZ}(v+sa_v+sb_v)
                           -\mathcal C_{T_tZ}(v+sb_v).
 \end{aligned}
$$
将第二行换回 $u,Z$，最多付 $C(\epsilon+|t|^\beta)$，因为各高度变换是统一 Lipschitz，容量对高度的一致模为 $c_0$ 倍上确界距离，且有[全柱伸缩模](modulus.md)。于是由 (4) 得
$$
       \Pi_Z(u)(G)-\Pi_{T_tZ}(v)(G_{3r})\le
            C r^{-8}(1+|\log s|)^7 s+C(\epsilon+|t|^\beta)/s .
$$
取 $s=\delta^{10},r=\delta$，对 $\delta$ 小时得 (2)，余下用总质量。两图共同无限深处不计入高度差。

令 $v=u+s f(\cdot,u)$。由两端支撑，容量增量夹在 $s\int f\,d\Pi_Z(u)$ 和 $s\int f(\cdot,u)\,dP_Z(v)$ 之间。后一积分内将 $u$ 换为 $v$ 只多付 $O(|s|)$。再由 (2) 比较两图的 $f$ 积分，至多 $C|s|^{1/20}$。具体地，若 $v$ 的最大值变动，先移回零应用 (2) 再平移回来，误差同阶。对所有 $f$ 超水平闭集使用双向 (2) 并积分，因 $f$ 有统一 Lipschitz 上盖就得到积分比较。这证明 (3)。

## 高度尾的几何尺度

可将 (1) 的单位周期换成各处的内接半宽。令 $h=-u$，$d_h$ 如[最高点稿](top.md)，积分在一个周期内进行。对所有 $K>0$，
$$
   \boxed{\quad
          \int(h-K)_+\,dP_Z(u)
             \le C\int d_h(y)\exp(-cK/d_h(y))\,dy .
        \quad}                                                      \tag{5}
$$
$d_h=0$ 处取零。特别，若每个点距某根高度至少 $-r$ 的柱不超过 $r$，则对 $K\ge r$ 有 $\Pi_Z(u)\{z<-K\}\le C e^{-c'K/r}$。这是对按真实柱尖选出的压力质量的界，允许在密网之间有无穷深的列。

由支撑性只需上盖 $\mathcal C_Z(u\vee(-K))-\mathcal C_Z(u)$。离散格用[内接盒 (3)](../cavity.md)的逐胞证明，从深度 $k$ 到 $2k$。在那里把短线段的任意幂屏蔽换成[指数屏蔽 (1)](tail.md)，同样得到每个边长 $k$ 方胞 $Q$ 的成本至多
$$
              C k^3 e^{-c k/D_Q},\qquad
              D_Q=\max_{\operatorname{dist}(i,Q)\le3k}d_h(i).
$$
$D_Q\gtrsim k$ 只用常数上盖。对 $D_Q<k$ 在见证点半宽 $D_Q/2$ 内分摊，$D_Q\ge k$ 时用半宽 $k/2$。由 Lipschitz 性和 $x^2e^{-cx}\le C e^{-cx/2}$，该胞至多付
$$
         C\sum_{\operatorname{dist}(y,Q)\le5k}
                           k e^{-c' k/d_h(y)} .
$$
各档重叠有界。在周期图可先取越来越大的水平方片，按格胞切分，只计算该方片的统一截深变化。固定 $k$ 时受边界切割的胞仍有同一上盖，按[周期值](period.md)除以副本数再送极限。对从 $k_0$ 起的二幂 $k$ 求和，每处至多 $C d_h(y)e^{-c'' k_0/d_h(y)}$。使 $k_0/P\to K$，按[最高点稿](top.md)的闭胞近似和距离一致逼近，再用[闭柱极限](weak.md)，得到 (5)。密网下 $d_h\le r$，在 (5) 取 $K/2$ 即得所述质量尾。

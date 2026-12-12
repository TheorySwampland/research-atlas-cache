# 两个锐半面组确定小片上的真空态

沿用[有限组面与代数识别](screen.md)及其候选输入。对 $P_s$、$Q$，以同一个局域代数的态范数比较，取任一固定有界开片 $O$，有
$$
   \boxed{\quad
           \|\omega_{\log R}-\omega_{-\infty}\|_{\mathcal M_Q(O)_*}
                                      = o(R) \quad(R\downarrow0).
   \quad}                                                            \tag{1}
$$
若 $w(u)=O(u^a)$，$a>1$，可改成 $O(R^\nu)$，$1<\nu<\min(a,2\alpha)$。等价地，在相同的磁场单位和坐标下，比较 $X/A$ 与 $Q$ 在 $R O$ 上的所有局部有界算子。这个结论不止对磁迹乘法成立。证明参照[两份半壳的分解 (5)–(9)](../../../20261211-ising-kac-fold/modular/split.md)，改用锐立方，并给出只需一份有限面表的稳定界。

## 几何与条件表

固定 $l$ 使 $O$ 紧含于以原点为心、半边长 $l$ 的零时方片。取 $u$ 为该方片记录，$e$ 为半边长 $l$ 与 $3l$ 间的方环，$c$ 为平面余下部分。再用以原点为心、半边长 $2l$ 的立方边界，上半部的线性迹为 $y$，下半部关于零时面反射后为 $y'$。各个面棱及面与零时面的交线在面迹中按二次极限舍去。用任一份场律计算，给定 $e$ 后记
$$
       \nu(du)=\mathcal L(u\mid e),\quad
       \gamma(dc)=\mathcal L(c\mid e),\quad
       \tau(dy)=\mathcal L(y\mid e).
$$
记 $p_c(u)=d\mathcal L(u\mid e,c)/d\nu$，$k_c(u;y)=d\mathcal L(y\mid e,c,u)/d\tau$。则
$$
                 C^{-1}\le p_c(u),k_c(u;y)\le C .                  \tag{2}
$$
前者由给定 $e$ 后 $u,c$ 的分离比较，后者由给定 $e$ 后 $y$ 和 $(u,c)$ 的分离比较。$y$ 可先取离零时面有正距的紧片并由上半空间内的体场逼近，按[片迹条件比较](../../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)或[乘积表示 (4)](../../../20261211-ising-kac-fold/modular/split.md)可取固定常数。再穷尽上半边界即可。两组比较均有正的共同缓冲。

给定 $u,e,c$ 后，$y,y'$ 独立同律。给定 $e,y,y'$ 后，$u,c$ 条件独立。两者分别由[平面与立方面锐分隔](../../../20261211-tangent-uniqueness/fk/sharp.md)得到。第二条还用到 $e$ 可以按立方内外分开，交线无需额外记录。置
$$
              h_c(u;y)=\sqrt{p_c(u)} k_c(u;y).
$$
给定 $e,c,y,y'$，$u$ 的律因此为 $\nu$ 乘以 $h_c(u;y)h_c(u;y')$ 再归一化，同时与 $c$ 无关。记此共同概率为 $\Gamma_{yy'}$，置 $q_{yy'}=d\Gamma_{yy'}/d\nu$。由 (2)，几乎所有参数上 $q$ 都有固定的双向界，$(y,y')$ 给出 $e$ 后的边际相对于 $\tau\otimes\tau$ 也有共同双向界。特别这些等式可在 $\gamma\otimes\tau^{\otimes3}$ 下同时用于三对参数。

## 不取对角条件概率的公式

在 $u$ 纤维上以 $B_e$ 表示任一局部有界算子 $B$，用[局域同构 (2)](screen.md)所采用的 $e$ 条件表示。对于第三个辅助参数 $z$ 独立取 $\tau$，定义
$$
     a(y;y',z)=
         \sqrt{\frac{q_{yy'}q_{yz}}{q_{y'z}}}\quad\text{于 }L^2(\nu).
$$
那么
$$
 \boxed{\quad
   \omega(B)=\int
      \left\langle a(y';y,z),B_e\,a(y;y',z)\right\rangle_{L^2(\nu)}
                    \,\mathcal L(de,dy,dy')\,\tau(dz).
 \quad}                                                            \tag{3}
$$
所有输入均由 $(e,u,y,y')$ 的一份联合律确定，无需在 $y=y'$ 的零集上取条件概率。

确实，给定 $e,c$ 后的真空是 $u$ 纤维上的 $\sqrt{p_c}$，又等于 $\int h_c(\cdot;y)\tau(dy)$。先展开两端积分。记 $d_c(y,y')=\int h_c(u;y)h_c(u;y')\,d\nu$，则
$$
     a(y;y',z)=
           h_c(\cdot;y)
          \sqrt{\frac{d_c(y',z)}{d_c(y,y')d_c(y,z)}} .
$$
两槽系数相乘正好为 $1/d_c(y,y')$。而 $d_c(y,y')$ 是 $y,y'$ 在给定 $e,c$ 时相对 $\tau\otimes\tau$ 的联合密度。故积分 $c$ 后便是 (3)。

## 共同范数上盖

取两律并用下标 $1,2$。假定它们在有界零时面互相绝对连续。置
$$
        H=\mathrm{Hell}(\mathcal L_1(e,u,y,y'),\mathcal L_2(e,u,y,y')).
$$
则对所有 $\|B\|\le1$，
$$
                          |\omega_1(B)-\omega_2(B)|\le C H .         \tag{4}
$$
给出证明。对任一联合律 $P_i(dt,dx)=p_i(dt)K_{i,t}(dx)$，有
$$
       \int \mathrm{Hell}(K_{1,t},K_{2,t})^2\,p_1(dt)
                  \le4\,\mathrm{Hell}(P_1,P_2)^2 .
$$
用中间律 $p_1 K_2$ 和三角不等式，另用边际距离不增。故 (3) 的两份外积分概率相距至多 $C H$，先比较 $(e,y,y')$ 再加条件 $\tau$ 即可。被积项一致有界。将两项都放在第一份外积分概率下时，另需比较 $a$ 向量。

固定 $e$，令 $\lambda=(\nu_1+\nu_2)/2$。乘以 $\sqrt{d\nu_i/d\lambda}$ 把两份 $u$ 空间放在共同表示中，同构使两份 $B_e$ 完全相同。此时向量 $a_i(y;y',z)$ 的表达式只须将原来的三个 $q$ 分别替换为 $d\Gamma_{i,ab}/d\lambda$，$(a,b)=(y,y'),(y,z),(y',z)$。这三个密度在每一律内部彼此可比，由 (2) 保证。函数 $(U,V,W)\mapsto UV/W$ 在 $0\le U,V\le C W$ 的锥内 Lipschitz，原点取零。代入三个密度的平方根，得
$$
   \|a_1(y;y',z)-a_2(y;y',z)\|_{L^2(\lambda)}
       \le C\sum_{(a,b)} \mathrm{Hell}(\Gamma_{1,ab},\Gamma_{2,ab}).
$$
$y,y'$ 用实际联合律，另两对参数在第一律下用 $\tau_1\otimes\tau_1$，与实际联合律共同可比。于是上式的积分至多 $C H$。若辅助参数的两份边际不等价，可对任一律在其自身零集上将相应条件律补成 $\nu_i$，不破坏共同可比性；上面的条件 Hellinger 界允许这种版本。两槽分别估计即得 (4)。

最后对包含 $e,u,y,y'$ 的有限组面用[面距离 (1)](screen.md)，得到 (1)。这里没有把局部态的范数界提升为相对熵上盖，也未把两个局部真空态当成同一真空。

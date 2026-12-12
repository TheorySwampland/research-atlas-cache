# 一片弱减键的角响应

用[接线稿 (5)](wire.md)的 $M,N,P_R$，以及[单层稿 (1)–(3)](single.md)和[热秩一 (1)](../../20261211-tangent-uniqueness/thermal/rank.md)的候选输入。记 $p_R=P(1,R)$，$T_0=(\sigma_{e_3}-\sigma_{-e_3})/2$，$\varepsilon_w=\sigma_w\sigma_{w+e_1}$。取面上固定正面积方片 $Q=[1,2]^2$。对 $w/R\in Q$ 置 $l_w=\lfloor\delta R|w/R|^2\rfloor$，$\delta>0$ 充分小。$s=0,+1,-1$ 三种图中，分别将各枚 $\varepsilon_{w+s l_w e_3}$ 的键强改为
$$
                  \beta_c-\frac{u}{R^2p_R},
                 \qquad 0<u\ll1 .
$$
其余不改，取相对原格的归一密度 $W_s$。对充分大 $R$ 是正键。记
$$
          m_C=M(W_0),\qquad n_C=N(W_0),\qquad
               a_C=-\frac{P_R(W_+)-P_R(W_-)}{4\delta}.
$$

**结论。** 有与 $\delta,u$ 无关的常数使
$$
   \boxed{\quad
         1-Cu\le m_C\le1-cu,\quad
         1\le n_C\le1+Cu,\quad |a_C|\le C(u+u^2/\delta).
         \quad}                                                      \tag{1}
$$
若所取格列的实际切线 $X$ 有维数 $\lambda$ 的尺度律，使用[共形提升](../ward/sum.md)，则还有
$$
      \limsup_{R\to\infty}
       \left|\frac{a_C}{n_C-m_C}-\lambda\right|
                             \le C_X(\delta+u/\delta).                \tag{2}
$$
例如 $u=\delta^2$ 时 (2) 右边趋零。(1) 用于产生必要的对向改动，(2) 用于检查反向判据确实与尺度律相容。

## 方向和大小

按[二维热展开 (1)、(4)](../choice/seam/sheet.md)，在包含中心的内壳与包含改动区的外壳上，$E[W_s\mid\text{两壳}]$ 对 $u$ 在统一小圆盘解析且与一相差 $O(|u|)$。每片的水平投影仍是原来的方片，故单位格球计数满足该稿的二维条件。先在内壳投影中心，再把远泛函放在外壳，三种系数均可作一致展开。$P_R(1)=0$。置
$$
        B_{w,l}=\frac{\varepsilon_{w+l e_3}-E\varepsilon_0}{p_R}.
$$
有
$$
 \begin{aligned}
      m_C&=1-\frac u{R^2}\sum_w M(B_{w,0})+O(u^2),\\
      n_C&=1-\frac u{R^2}\sum_w N(B_{w,0})+O(u^2),\\
      a_C&=-\frac u{R^2}\sum_w A_{w,\delta}+O(u^2/\delta),
             \quad A_{w,\delta}
                 =-\frac{P_R(B_{w,l_w})-P_R(B_{w,-l_w})}{4\delta}.
 \end{aligned}                                                       \tag{3}
$$
$M(B_{w,0})\asymp1$ 由[近短键 (1)](../choice/seam/charge.md)。$N(B_{w,0})\le0$ 由[单流删除 (1)](../choice/magnetic/delete.md)及 GKS。更一般地，$n_C\ge1$ 精确成立。事实上给反号根配对后，面上仍完整的改键片在每个删图中的配分比至少为它在原图中的配分比。沿 $u$ 积分看两者的对数，导数为对应图上该片二点和乘同一负系数。沿途铁磁而删图较小，故得到该序。有限盒耗尽再送远反号标至无穷即可。

对 $1\le l\le cR$，将 $\varepsilon_{w+l e_3}-\varepsilon_{w-l e_3}$ 投到以 $w$ 为心、半径 $c'R$ 的独立小壳，范数至多 $C(l/R)p_R$。先投到 $O(l)$ 壳，中心化的单键代价 $C p_l$；再由[镜奇热投影 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)付 $(l/R)p_R/p_l$。常数安排使最外小壳与中心壳分开。故 $|A_{w,\delta}|\le C$，$l_w=0$ 时为零。代入 (3) 得 (1)。

## 只用磁点检查尺度律时的归一

此节假设该条切线有尺度律及共形提升。证明在 $w/R\in Q$ 一致有
$$
        \limsup_{R\to\infty}
             |A_{w,\delta}-\lambda(N(B_{w,0})-M(B_{w,0}))|
                               \le C_X\delta.                       \tag{4}
$$
以下先固定 $\delta$，允许 $w=w_R$。

取固定小 $\rho>0$，$r=\lfloor\rho R\rfloor$。记 $L_r=L(\sigma_0\sigma_{r e_1})\asymp q_r/p_r$，见[两点热荷 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)。将 $B_{w,l}$ 换为
$$
          D_{w,l}=
             \frac{\sigma_{w+l e_3}\sigma_{w+r e_1+l e_3}-q_r}
                       {p_R L_r}.
$$
在距此对固定比例 $R$ 的小壳上，$D_{w,l}$ 的投影为 $O(1)$，$D_{w,l}-B_{w,l}$ 的投影为 $O(\rho^\eta)$。具体地，先把长对的两点投到各自不交的半径 $c r$ 壳，乘积和常数均有 $O(q_r)$ 的代价。热荷不变，因其定义只配更远的窗。短对也先投到同一量级的共同壳，中心化后成本 $C p_r$。在除以 $p_R$ 并给长对再除 $L_r$ 后，两者费用至多 $C p_r/p_R$，均值为零，热荷相同。由热秩一、准乘即得两项上盖，和[热插入 (3)](../../20261211-tangent-uniqueness/thermal/insertion.md)的平方窗替身同理。故替换在 (4) 所付不超过 $C_X\rho^\eta/\delta$。

抽列令 $w/R\to x\in Q$，$\kappa=\lim q_R/(p_R L_r)$ 存在，固定 $\rho$ 时它在正常数之间。令 $y=x+\rho e_1$，记
$$
       B(t)=\kappa\left\{
          \mathcal L[X(te_3)X(x)X(y)]-K(x-y)\right\}.
$$
由磁点分离，$M(D_{w,0})\to B(0)$，$N(D_{w,0})\to\kappa(n_0(X(x)X(y))-K(x-y))$。对 $P_R$ 用[中心差商 (5)](ring.md)，对 $D$ 先在独立小壳投影以控制费用。由全部位置的平移不变性，$P_R(D_{w,\pm l_w})\to B'(\mp\delta|x|^2)$。因而 $A_{w,\delta}$ 替换后的极限是
$$
       \frac{B'(\delta |x|^2)-B'(-\delta |x|^2)}{4\delta}
                         =\frac{|x|^2}{2}B''(0)+O_X(\delta).
$$
余项**不依赖 $\rho$**。上面的 $D$ 在固定比例壳上已有一致有界的代表，此界也传给 $\kappa(X(x)X(y)-K(x-y))$ 的分离配对。确切地说，先把两点换成互离小窗，格上逐对作同一投影，用外侧有界连续柱函数作测试传到切线，再令窗缩点。所得分离泛函由外测试的一次范数上盖，故有外侧有界代表。外测试可取中心内壳、远磁壳以及刚体平移的任意过渡层。按[弯曲稿中中心平移](curve.md#刚体平移与反射的合用)，$B$ 在零点固定邻域内三阶导一致有界。

写 $U=\mathcal L[X(0)X(x)X(y)]$，$D_{0x}U,D_{0y}U$ 表相应各两点的法向混合导。由共同平移，$B''(0)=-\kappa(D_{0x}U+D_{0y}U)$。两项在括号内非负，故把第二项的 $|x|^2$ 换成 $|y|^2$ 所付至多 $C_X\rho$。现在由[单层稿 (2) 的反向](single.md#全律与反向)，
$$
          -\tfrac{\kappa}2
               (|x|^2 D_{0x}U+|y|^2 D_{0y}U)
                        =\lambda\kappa(n_0(X(x)X(y))-U).
$$
这正是 $D$ 版本右边的极限。任意子列均可作上述抽取，故总上盖 $C_X(\rho^\eta/\delta+\delta+\rho)$ 对 $w$ 一致。固定 $\delta$ 令 $\rho$ 趋零，得到 (4)。最后在 (3) 中使用 (4)，以 (1) 的严格差除去 $u$ 得 (2)。此处没有用热场本身的有限共形变换律。

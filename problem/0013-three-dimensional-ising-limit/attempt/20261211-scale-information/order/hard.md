# 全强度的软场到硬钉误差与磁化乘积

ising-04，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用 [全尺度幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[远端磁荷 (1)–(4)](../../20261211-tangent-uniqueness/transport/charge.md)、[有号投影 (1)](../../20261211-tangent-uniqueness/higher/signed.md)、[固定硬盒 (1)–(7)](../../20261211-tangent-uniqueness/box/fixed.md)、[正强度壳的任意幂版本](../../20261211-tangent-uniqueness/box/positive.md#任意幂的加强)、[齐次场 (1)](../../20261211-tangent-uniqueness/field/positive-field.md) 及其候选输入。这一页需要保留误差幂的大小，以便在 [磁荷熵的迹](trace.md) 中与磁化相乘后再积分。

## 共同单位

设 $D=[0,1)^3$，$R$ 为正整数，$c_R$ 为同一固定高斯体窗的磁密度标准差。采用格胞常值
$$
       X_R(x)=\sigma_{\lfloor Rx\rfloor}/c_R,\qquad
        c_R\asymp g_R=\sqrt{G(0,Re_1)},\qquad
     c(s/r)^\beta\le c_r/c_s\le C(s/r)^\alpha
                 \quad(1\le s\le r),\quad 1/2<\alpha\le\beta<3/4 .
$$
对 $f$ 读 $X_R(f)=\int_D f X_R$，实际站权为各格胞的 $f$ 积分除以 $c_R$。给定远端泛函 $\mathcal L_R=c_R\ell_{\rm lat}$，$\ell_{\rm lat}(\sigma_i)=1$。记
$$
      Q_R(h)=\frac{\mathcal L_R(e^{X_R(h)})}{E e^{X_R(h)}},
      \quad q(t)=Q_R(tf),\quad
      m_t(x)=E_{tf} X_R(x),\quad DQ_R(tf)[u]=\int_D b_t u .
$$
$E_{tf}$ 用 $e^{tX_R(f)}$ 归一改权。$m_t,b_t$ 在格胞上各自常值，$m_t$ 非减，$0\le b_t\le1$ 且 $b_t$ 沿正剂量非增。记 $q(\infty)$ 为全盒硬钉的归一远磁荷。

## 估计

设 $0<a\le f\le b<\infty$ 几乎处处，不要求连续。令 $\theta=\beta/(3-\beta)<1/3$。对任意充分靠近 $1/3$ 且小于它的 $\delta$，可取 $\delta>\theta$，一致于全部上述 $f,R$ 和 $t\ge1$，
$$
 \boxed{\qquad
      0\le q(\infty)-q(t)\le C t^{-\delta},
      \qquad \|m_t\|_\infty\le C t^\theta .
       \qquad}                                                      \tag{1}
$$
常数可依赖 $a,b,\delta$。$0<t\le1$ 时有 $\|m_t\|_\infty\le Ct$，$0\le q'(t)=\int f b_t\le b$。于是
$$
 \boxed{\quad
      \int_T^\infty\!\int_D m_t b_t\,dx\,dt
           \le C T^{\theta-\delta}\qquad(T\ge1).
       \quad}                                                       \tag{2}
$$
用 $\int b_t\le q'(t)/a$ 和二幂强度分段立即得到。所有式子按同样单位传给实际切线。

## 磁化

正强度 $t$ 的各站磁化由全格均匀场下的磁化上盖，此场强为 $h=b t/(R^3 c_R)$。令 $v_s=s^3 g_s$。按 [齐次场 (1)](../../20261211-tangent-uniqueness/field/positive-field.md) 及全尺度平方泡，场强至多固定常数倍 $1/v_s$ 时原站磁化至多 $C g_s$。$1\le t\le R^{3-\beta}$ 取 $s\asymp R t^{-1/(3-\beta)}$。由 $v_R/v_s\gtrsim(R/s)^{3-\beta}$ 及 $g_s/c_R\lesssim(R/s)^\beta$，得到 (1) 的磁化界。更大的 $t$ 直接用 $1/c_R\le C R^\beta$。$t\le1$ 用 GHS 及二点行和。

## 远端的硬钉

取包住 $D$ 且离它固定正距的一层完整原格壳 $F$，例如距中心的最大范数约为 $3R$。对任一只使用 $D$ 内自旋的实读数 $W$，有
$$
        \mathcal L_R(W)= E[H_R W],
                \qquad H_R=H_R(\sigma_F),\quad \|H_R\|_\infty\le C .
                                                                    \tag{3}
$$
确实远站与 $D$ 在给出 $F$ 后独立，对壳用 [有号投影 (1)](../../20261211-tangent-uniqueness/higher/signed.md) 即可。由单调性只须处理均匀窗 $a\mathbf1_D$。$q(\infty)\le C$ 也由 (3) 得到。

先取
$$
          \gamma=3-\alpha/2,\qquad
           \max\{\theta,(1-1/\gamma)/2\}<\delta<1/3 .
$$
设 $1\ll t\le R^\gamma$，$u=t^{-\delta}$。复用 [固定盒 (4)–(6)](../../20261211-tangent-uniqueness/box/fixed.md#固定几何余量时的正场比较) 的证明，但保留任意幂。各面缩进 $uR$ 格，取整，代价 $O(u)$。每个覆盖小盒半径 $s\asymp uR$，共至多 $C u^{-3}$ 个。小盒外五倍盒仍在 $D$ 内。当前均匀场在该小盒的专用厚壳上至少是 $\lambda/v_s$，其中
$$
            \lambda=c t u^3\to\infty,\qquad
          \frac{s}{\lambda}\gtrsim R\,t^{-(1-2\delta)}
                                   \ge R^{1-\gamma(1-2\delta)} .
$$
第一项用 $g_s\gtrsim g_R$。第二项有严格正幂，故任意预定 $j$ 的 [壳上盖](../../20261211-tangent-uniqueness/box/positive.md#任意幂的加强) 所需的 $s\ge C_j\lambda$ 均可满足。$uR\to\infty$ 一致，取整误差也由 $u$ 支付。

具体地，把 $F$ 收为一枚自由自旋。只施专用厚壳场时，给定小盒全正或全负对这枚自旋的磁化差至多 $C_j\lambda^{-j}$。在没有收缩小盒的图上，这就上盖了把小盒钉正所能增加的磁化。按 GHS，恢复其余正场及此前的小盒正钉，增量只会减小。逐块加回，再用固定盒稿的双端增量比较和移动面式，得壳 $F$ 上的两份边际
$$
           \left\|\log\frac{d\mu_F^{+D}}{d\mu_F^{t a\mathbf1_D}}\right\|_\infty
               \le C u+C_j u^{-3}(t u^3)^{-j}.
$$
记号中的场已经按 $X_R$ 换算。选 $j(1-3\delta)\ge4\delta$，右端至多 $C t^{-\delta}$，由 (3) 得所需误差。此处只让**一个**小盒的专用壳承受屏蔽代价，不要求这些壳互离。

最后 $t\ge R^\gamma$ 时只要单站换场。将第 $i$ 站的场 $h_i$ 先去掉，记余下非负场为 $h'$。对任一远站 $y$，
$$
   \operatorname{Cov}_h(\sigma_i,\sigma_y)
       =\frac{\operatorname{sech}^2 h_i}
                   {(1+E_{h'}\sigma_i\tanh h_i)^2}
                      \operatorname{Cov}_{h'}(\sigma_i,\sigma_y)
       \le\operatorname{sech}^2 h_i\,G(i,y).
$$
由二值改权和 GHS。故 $q'(t)\le b\operatorname{sech}^2(a t/(R^3c_R))$。从 $t$ 积至无穷至多 $C R^{3-\alpha}\exp(-c t/R^{3-\alpha})$。因 $\gamma>3-\alpha$，此项快于 $t$ 的任意逆幂。其余有界 $t,R$ 以共同上盖补齐。

## 传递

沿 $X_R\Rightarrow X$，对每个固定有界窗，$X_R(f)$ 可用固定光滑窗作一致均方逼近，由核的可积上盖、Wick 及 (3)，磁荷与任意固定组有界窗上的有限阶导数都传递。对 $m_t$ 用 GHS 夹逼的平移模，或将距测试点 $r$ 内的场先撤掉，代价至多 $Ct r^{3-2\beta}$，再用 [条件磁化梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)。固定 $t$ 时给 $m_t$ 的一致收敛，$b_t$ 则有 $L^\infty$ 弱星收敛。硬钉取 (1) 后再送 $t$ 到无穷。由此得切线版本及 (2)。变化的窗只须一致有界、同一正下盖且在 $D$ 上弱星收敛，具体传递见 [迹稿](trace.md#沿切线的迹范数收敛)。

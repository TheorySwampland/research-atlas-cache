# 同轴上一枚纵窗的二磁接触

本端 Lacia，条件证明。沿用[法向稿](jet.md)、[接触稿](cusp.md)的全部假设和候选输入。这里把反轴法向各阶的撤窗读数放回原轴。只须在一枚固定的正纵窗内测量全部剪切导数。测试支撑可避开 $v=0$，两磁点在求导时都取 $u=v=0$。

## 精确的接触项

仍取实的 $w,h,\eta$，两端横区间彼此分离，且都与 $\operatorname{supp}h$ 有正距，允许源在内段。记 $d>0$ 为这两份源端横距的下界。取实 $q,\theta\in C_c^\infty(\mathbb R)$，令
$$
        2uv<d^2\qquad
            (u\in\operatorname{supp}q,\ v\in\operatorname{supp}\theta).
$$
本页 $\theta$ 不要求积分一。用 $\mathcal F_m(q,\theta)$ 记
$$
       \left.\partial_t^m\Im\langle W(q(u)\theta(v)h(y_0)),Z_t\rangle
                                                              \right|_{t=0}.
$$
对每个 $m\ge0$，有
$$
   \boxed{\quad
       \mathcal F_m(q,\theta)
        =\sum_{l=0}^{m-1}
           \frac{T^{[l]}(Y^m)}{2^{l+2}l!}\,
                      q^{(m-l-1)}(0)\int v^l\theta(v)\,dv .
        \quad}                                                       \tag{1}
$$
空和为零。这里 $T^{[l]}$ 仍由[法向稿 (1) 前](jet.md#法向读数)定义，未将 $W$ 的质量带截断穿过单侧实性。(1) 是开域 $2uv<d^2$ 内的分布恒等式。未把右侧沿 $v$ 延长到类时部分再作全轴 Fourier 变换。

## 推进决定纵坐标的次数

对固定 $m$，在实源测试中 $\mathcal F_m$ 是连续分布，由[接触稿的能量带计算](cusp.md#撤源窗和读出接触)即知。只要 $u$ 避零，在固定紧支撑上可按其正负分开，对充分小 $t$ 两磁点处于源的共同一侧。横距和严格不等式保证类空，故 $\mathcal F_m$ 在此开域内只支在 $u=0$。

先取关于 $v$ 的任意有界开区间 $J_0$，包含零。选 $\delta>0$，使 $(-\delta,\delta)\times J_0$ 的闭包仍满足上述严格不等式。存在固定有限的 $N$ 和 $J_0$ 上的实分布 $C_j$ 使
$$
        \mathcal F_m(q,\theta)=\sum_{j=0}^N q^{(j)}(0)C_j(\theta) .
                                                                    \tag{2}
$$
可直接在 $u=0$ 附近把 $q$ 展至该紧片的分布阶数，以恒一小窗乘这个多项式。余项在零点的导数逐阶消失，乘宽度趋零的截断后在所需有限阶半范数趋零。取 $q_j$ 在零点附近等于 $u^j/j!$ 即可分别读出 $C_j$。

记 $\theta_\epsilon(v)=\epsilon^{-1}\theta(v/\epsilon)$。由保持横坐标的推进 $(u,v)\mapsto(\epsilon u,v/\epsilon)$，常值外波在该标架不附带因子，$Z_t$ 变为 $Z_{\epsilon t}$。故
$$
     \mathcal F_m(q,\theta_\epsilon)
                  =\epsilon^{m-1}\mathcal F_m(q(\cdot/\epsilon),\theta),
 \qquad
     C_j(\theta_\epsilon)=\epsilon^{m-1-j}C_j(\theta)
                          \qquad(0<\epsilon\le1).
                                                                    \tag{3}
$$
首式的 $\epsilon^{-1}$ 来自一枚归一化纵窗，时空整体变换的行列式为一。

由[法向稿 (1)](jet.md#法向读数)，对任意 $q$ 及所有固定阶 $l$，有
$$
   \lim_{\epsilon\downarrow0} \mathcal F_m
       \big(q,(-\partial_v)^l\theta_\epsilon\big)
      = 2^{-l-2}T^{[l]}(Y^m)\,
                        (G_{l+1}q)^{(m)}(0)\int\theta .
                                                                    \tag{4}
$$
这先用积分一的窗，再以线性组合处理任意积分。$m\le l$ 时右侧由[法向稿 (1) 首行](jet.md#法向读数)为零。取 $l=0$，(3) 表明 $j\ge m$ 的 $C_j$ 全为零，否则对一份固定 $\theta$ 的极限发散。对 $0\le j<m$，取 $l=m-1-j$，则 $(-\partial_v)^l\theta_\epsilon=\epsilon^{-l}((-\partial_v)^l\theta)_\epsilon$。用 $q_j$ 代入 (4)，得
$$
              C_j^{(l)}= 2^{-l-2}T^{[l]}(Y^m)
                                 \quad\text{于整个 }J_0 .
$$
因而 $C_j$ 与 $2^{-l-2}T^{[l]}(Y^m)v^l/l!$ 至多相差次数低于 $l$ 的多项式。(3) 的齐次性消去全部低次项。即得 (1)，并排除了 $v=0$ 处的额外点接触或正负半轴上的不同常数。去掉小 $u$ 窗限制时，余部由一侧实性为零。以乘积窗分割可得所述开域上的分布等式。

## 一枚正窗

任取非零 $\theta_*\ge0$，光滑紧支在 $(1,2)$。若 $h$ 支在磁端闭凸包左侧，以下两条等价。

1. 对每份这样的 $h$，对每个 $m\ge1$、支在充分小零邻域的每个实 $q$，有 $\mathcal F_m(q,\theta_*)=0$。零邻域可随 $h$ 改变。
2. 对 $j>0$ 的每个有号自旋、每个正紧 Borel 质量集 $K$ 和每个实 $k$，有
   $$
         \langle w,E_{K,j}\widehat\zeta_\eta(k)\rangle=0 .           \tag{5}
   $$

确实 $\int v^l\theta_*(v)dv$ 永不为零，(1) 的 $q$ 各阶独立。因此第一条恰给全部 $T^{[l]}(Y^m)=0$，$m>l$。$m\le l$ 原已为零，故每个 $T^{[l]}$ 为零，再用[法向稿 (6)–(11)](jet.md#外段逐角分离)即可。反方向同理。右段换 $j<0$。非正负定的实窗若每一矩均非零也可用。

这给一份不经过 $v=0$ 的检验。对每一 $m$，(1) 的右侧是以 $u=0$ 为支撑、在切向 $v$ 为次数至多 $m-1$ 的接触项。要消去它们仍须额外的跨侧信息。正总纵动量紧带上的估计并不直接测到右侧的这些多项式。

## 混合两楔趋近同一零面

另一种检验可直接用靠近同一零面的磁端，保留一枚固定的正纵窗。令 $\theta_*$ 如上一节，取全部实 $Q\in C_c^\infty(\mathbb R)$，$\tau>0$，写
$$
       J_Q(\tau)=
           \Im\left\langle W\left(
                 \tau^{-1}Q(u/\tau)\theta_*(v)h(y_0)\right),
                                                Z_{-\tau}\right\rangle.
$$
有任意阶的右侧光滑延拓和展开
$$
   \boxed{\quad
       J_Q(\tau)=
           \sum_{l=0}^{N-1}\frac{\tau^l\int v^l\theta_*(v)dv}
                                    {2^{l+2}l!}
                        T^{[l]}\big(Y\mapsto G_{l+1}Q(-Y)\big)
                          +O_N(\tau^N).
            \quad}                                                   \tag{6}
$$
确实对每个 $\tau>0$ 用 $(u,v)\mapsto(u/\tau,\tau v)$，左端变为以 $Q(u)(\theta_*)_\tau(v)h(y_0)$ 配 $Z_{-1}$。在测试中有
$$
      \partial_\tau^l (\theta_*)_\tau
                =(-\partial_v)^l\big((v^l\theta_*)_\tau\big) ,
$$
这里括号内是先取函数 $v\mapsto v^l\theta_*(v)$ 再作归一化缩放。由[法向稿 (1)](jet.md#法向读数)，每一阶导数在 $\tau\downarrow0$ 有极限，正是 (6) 相应系数的 $l!$ 倍。逐阶积分得右侧光滑性和 Taylor 余项。未主张关于 $\tau$ 的解析性。

因此对于全部左外段源窗，(5) 也等价于每个固定 $Q$ 和每个 $N$ 有 $J_Q(\tau)=O_N(\tau^N)$。确实 (6) 各主项都为零时，固定 $l$ 可用 $Q$ 取出 $T^{[l]}$，再由[外段逐角分离](jet.md#外段逐角分离)得到 (5)。反方向逐项代入即可。

说明这里的几何。若 $y_0<y<z$，磁端为 $(-\tau y,0,y),(-\tau z,0,z)$，源的 $u$ 在两端之间时，第一磁端的相对 $u$ 为正，第二磁端的为负。取正数 $\lambda$ 满足
$$
              \lambda(y-y_0)< v <\lambda(z-y_0).
$$
作保持原轴的零旋转
$$
          (u,v,y)\longmapsto
                 (u,v+\lambda y+\lambda^2u/2,y+\lambda u).
$$
相对源，第一磁端的 $v$ 严格负，第二磁端的 $v$ 严格正，对充分小 $\tau$ 仍然如此。因而在这部分，源相对的两磁端确在两枚相反标准楔内。可用紧支撑的有限分割确保每小片选一枚固定 $\lambda$ 并有共同的纵向余量。右外段可换成负纵窗或作整体横反射与相应的剪切反号。几何只用来指出哪些开片需要混合信息，(6) 在原坐标中使用全部 $Q$。同号开片自动由真实单侧实性给零。

若只有在 $Q$ 的支撑严格介于两磁端投影区间之间时的估计，则不能在此处直接将它视为所有 $Q$ 的估计。尤其从相对 $u$ 离零至少为 $c\tau$ 的开片回到 (6)，还须核对两条相对 $u=0$ 的接缝。即使在开片内，t16v [双正转移 (1)](../../20261211-tangent-uniqueness/shell/ground/central.md)也只对严格正总纵动量带和一枚相对纵距高斯窗给出估计，(6) 则使用整枚时域窗。此处尚未撤去该频率限制。

# 平面上的强源排除非平凡谱乘子

**条件证明。** 这是 04 的[全空间乘子](../../20261211-scale-information/intertwine/multiplier.md)与[强场变分](../../20261211-scale-information/pressure.md)在真二维面迹上的版本。该稿的体积上盖不能原样代入面积。这里用分离方片的有限染色直接给出面积上盖。前提为实际磁切线的[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[分离相对密度](../../20261211-tangent-uniqueness/fk/mixing.md)、[面迹](../../20261211-tangent-uniqueness/fk/trace.md)、[有号次高斯](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)，以及有限原格上的 FKG、GHS 和磁矩非负性。前提未独立审读。

## 命题

取实际磁切线的两份真面迹 $\xi,\eta$，磁单位允许不同，记其协方差谱密度为 $c_\xi,c_\eta$。假设 $w$ 为正径向函数，在 $\mathbb R^2\setminus\{0\}$ 光滑且
$$
            0<c\le w\le C,\qquad
          |\partial^\gamma w(p)|\le C_\gamma |p|^{-|\gamma|}.
$$
设 $Wf$ 的 Fourier 变换为 $w\widehat f$。假设对全部实 Schwartz 窗
$$
                  \xi(f)\overset{\rm law}=\eta(Wf).                \tag{1}
$$
则 $w$ 是常数。右边的窗可在方差完备化中取，谱密度及该解释另见[频带稿](spectrum.md)。

## 不用体磁化的面积估计

对 $Z=\xi,\eta$，令 $P_Z(f)=\log E e^{Z(f)}$，$a_Z(t)=P_Z(t{\bf1}_D)$，$D$ 为开单位方片。写 $g_Z(r)^2$ 为轴距 $r$ 的磁二点。对 $t>0$ 选 $r_t>0$ 使
$$
             t r_t^2 g_Z(r_t)=1,\qquad b_Z(t)=r_t^{-2}.
$$
由滑动幂和连续性有解，各解之比有界。对 $s\ge1$，
$$
   c s^{q_-}\le b_Z(ts)/b_Z(t)\le C s^{q_+},\qquad
           q_-=\frac2{2-\alpha},\qquad q_+=\frac2{2-\beta}<2 .     \tag{2}
$$
半径若反序则倍率和半径比均有固定上盖。对任意边长 $L$ 的方片 $Q_L$，
$$
   P_Z(t{\bf1}_{Q_L})\le C L^2 b_Z(t),\qquad
                        a_Z(t)\asymp b_Z(t)\quad(t\ge1).           \tag{3}
$$
确实 $L\le r_t$ 时 Wick 给 $C t^2 L^4 g_Z(L)^2\lesssim (L/r_t)^2$，只需 $\beta<1$。若 $L>r_t$，分成 $O((L/r_t)^2)$ 个尺度 $r_t$ 的小片，染固定数目颜色，使同色任一片与其余同色片之并相隔至少 $K r_t$，其中 $K$ 是相对密度界需要的固定常数。以 Hölder 拆色，任一色的各片指数期望可用相对表逐片分开，每片只付常数倍。单片在固定倍强度下的对数压力由 Wick 上盖为常数。于是得到上盖。$t$ 大时在 $D$ 放 $c r_t^{-2}$ 枚不交小片，FKG 给压强的和下盖。每片 $t Z({\bf1}_{Q_{r_t}})$ 方差有正常数下盖，故指数期望至少为一加该方差的一半。剩余紧强度用连续正性即可。相对表、GHS 及 FKG 先在格上用，再以幂比较、Wick 和面积逼近传到面迹。这里不对相接的矩形使用相对表。

## 局部极限

沿任一趋于无穷的正强度列可共同抽子列 $t_j$，使两份 $a_Z(t_j u)/a_Z(t_j)$ 各局部一致趋于 $\varphi_Z(u)$。这是凸性和 (2)–(3)。$\varphi_Z(0)=0,\varphi_Z(1)=1$，函数偶、凸，对非零点严格正，满足 $C u^{q_+}$ 的大 $u$ 上盖。由 GHS，$a_Z'(t)/t$ 非增，故 $s\mapsto\varphi_Z(\sqrt s)$ 凹。

对任一实光滑窗 $h$ 且 $|h(x)|\le C_h(1+|x|)^{-2}$，有
$$
           \lim_j\frac{P_Z(t_j h)}{a_Z(t_j)}
                          =\int_{\mathbb R^2}\varphi_Z(h(x))\,dx.   \tag{4}
$$
先限于固定紧集。由零场磁矩非负性，取 $|h|$ 并增至常数窗给上界，(3) 及凸性使左边序列在每个上确界有界球上一致 Lipschitz。任意有限个互隔正距的子方片，联合压强与各压强和只差依几何的常数，用分离密度比较各片的正指数因子即可，片内实源符号任意。对任意小的固定间隙，用厚度趋零的条带连接相邻方片，受影响的面积会消失。精确地，若 $h-h'$ 有界且只支在总面积 $\delta$ 的有限个小方片之并上，边长均为同一 $\ell$，则对 $0<\epsilon<1/2$，
$$
  P_Z(t h)\le (1-\epsilon)P_Z(t h'/(1-\epsilon))
                         +\epsilon P_Z(t(h-h')/\epsilon).
$$
末项除以 $a_Z(t)$，在 $t\to\infty$ 时上极限至多 $C_{\epsilon,h,h'}\delta$，常数只随 $\epsilon$ 和两窗统一上界。确实固定几何后 $r_{tC/\epsilon}\ll\ell$，将整个小片并覆盖于一个共用的 $r_{tC/\epsilon}$ 格网内，所需小格数至多 $C\delta/r_{tC/\epsilon}^2$，再用 (3) 的同一染色。首项除以 $a_Z(t)$ 后与 $P_Z(t h')/a_Z(t)$ 之差为 $O(\epsilon)$，由上述 Lipschitz 界。交换两窗，先送条带面积为零，再送 $\epsilon$ 为零。因此可对有共同边的有限个方片使用归一极限的可加性。把单位方片分为 $m^2$ 份，由平移不变性得到每份固定常数窗的极限，继而得到全部有理网格阶梯窗的积分式。紧支连续窗按上确界逼近即可，固定矩形截断也适用。

对无穷远的尾部，可令 $0<\tau<\alpha$，在 $2^j\le1+|x|<2^{j+1}$ 上用 $2^{-j(2-\tau)}$ 作单位包络，配 Hölder 权 $\gamma_j=(1-2^{-\epsilon})2^{-j\epsilon}$。据 (2)–(3)，$h$ 在此包络单位球内的归一压力由常数乘
$$
           1+\sum_{j\ge1}
             \gamma_j 2^{2j}
                   (2^{-j(2-\tau)}/\gamma_j)^{q_-}
$$
上盖，取 $\epsilon$ 充分小使之有限。开头有限项允许用 $q_+$。窗在方差空间的同一档范数至多 $C 2^{-j(\alpha-\tau)}$，故无限和可用有号次高斯与方差连续性传递。凸性在加权上确界的各固定球上给一致 Lipschitz 界，原 $h$ 的矩形截断在此范数收敛。右边尾部由 (2) 的小参数幂 $q_->1$ 可积。证得 (4)。

## 保持支撑不交

对任意实 Schwartz 窗，$W f$ 为实光滑函数且衰减为 $O_f((1+|x|)^{-2})$。高频部分为 Schwartz，低频 $2^{-j}$ 的二幂壳由乘子导数界给 $C_{f,N}2^{-2j}(1+2^{-j}|x|)^{-N}$，求和即得。方差完备化中的谱乘子和此普通函数一致，因为两份谱密度的倒数局部可积且在无穷远至多多项式增长，方差空间连续单射到温和分布。

于是对任一非零实 $f$，(1) 及 (4) 给 $a_\xi(t_j)/a_\eta(t_j)$ 有正有限极限 $c_0$。对所有 $f$，
$$
                  \int\varphi_\eta(W f)=c_0\int\varphi_\xi(f).
$$
按 [04 保不交论证](../../20261211-scale-information/intertwine/multiplier.md#乘子保不交)，$fg=0$ 则 $(Wf)(Wg)=0$。具体地，对 $u,v$ 实，$2\varphi(u)+2\varphi(v)-\varphi(u+v)-\varphi(u-v)\ge0$，由根号变量凹性及零点值。若对全部 $(nu,nv)$ 取等且 $uv\ne0$，凹函数须在任意大的初始区间仿射，与 $q_+<2$ 矛盾。故把此差积分，对每个正整数用上式传递，可数交后得到几乎处处的不交性，再由连续性逐点成立。

若卷积核 $\mathcal F^{-1}w$ 的支撑有两个不同点，可在各自不交小邻域取实光滑紧支窗，使两窗反射后施以 $W$ 在原点均非零。故支撑只有一点，径向性迫使该点为零，点支撑分布的 Fourier 变换为多项式且有界，必为常数。证毕。

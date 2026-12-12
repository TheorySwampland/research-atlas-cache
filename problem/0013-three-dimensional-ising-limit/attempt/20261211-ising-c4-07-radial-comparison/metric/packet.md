# 两束迹波在双零点的强极限

本页在伸缩不变概率上工作，使用 [08 的实时间应力和时空能带界](../../20261211-ising-c4-08-even-spectrum/operator.md)、[应力真空谱及伸缩换元](../../20261211-ising-c4-08-even-spectrum/average.md)、[物理因果分裂](output.md)。以下为候选证明。关键是时间平均的 $\Theta$ 槽为量纲三的 Lorentz 标量。这里 $T,S$ 表时间尺度，物理能量为 $H$。本页的 $\Theta$ 是实时间应力的迹。

## 命题

取两个紧环扇形 $K_1,K_2\subset\mathbb R^2\setminus\{0\}$，空间方向有严格正夹角。对充分小 $\epsilon_0>0,\ 0\le q,r\le\epsilon_0$，写
$$
       k_q(\mathbf k)=(\omega_q(\mathbf k),\mathbf k),\qquad
       \omega_q(\mathbf k)=\sqrt{|\mathbf k|^2-q^2},\qquad
              l_r(\mathbf l)=(\omega_r(\mathbf l),\mathbf l).
$$
记 $\mathcal U(p,k)$ 为两迹的共同因果振幅，含[双槽校准](double.md)约定的接触。先取 $q,r>0$。对 $f\in C_c^\infty(K_1^\circ\times K_2^\circ)$，定义取值于总动量表示中的向量
$$
 \Psi_{q,r}(f)(p)=\int f(\mathbf k,\mathbf l)\,
         \delta^3\big(p-k_q(\mathbf k)-l_r(\mathbf l)\big)
              \mathcal U(p,k_q(\mathbf k))\,d^2k\,d^2l .            \tag{1}
$$
常数 Fourier 单位不影响本页。总动量只在一个固定的严格类时紧集，$\delta^3$ 指普通 Lebesgue 坐标中的密度，必要时可把光滑测度换元乘子吸入 $f$。有如下结论。
$$
 \boxed{\displaystyle
        (q,r)\longmapsto\Psi_{q,r}(f)
   \quad\text{在 }[0,\epsilon_0]^2\text{ 有 Hilbert 范数连续延拓。} }   \tag{2}
$$
上盖只用 $f$ 的固定有限阶半范数，允许参数连续的共同光滑测试。下文先证明对 $f(\mathbf k,\mathbf l)=g(\mathbf k)h(\mathbf l)$ 的结论。一般情形可在两枚紧盒上作 Fourier 级数并乘支在原角片的截断，有限阶半范数代价按任意高阶衰减求和。

## 一个时间壳上的估计

记 $A_q(t)$ 为第一个空间波包的迹插入，
$$
         A_q(t)=\int_{\mathbb R^2} F_q(t,\mathbf x)
                                           \Theta(t,\mathbf x)d^2x,\qquad
 F_q(t,\mathbf x)=\int g(\mathbf k)
                   e^{-it\omega_q(\mathbf k)+i\mathbf k\cdot\mathbf x}d^2k .
$$
只按 $t$ 分布理解。用第二枚测试 $h$ 得 $B_r(s)$。对 $\chi$ 为固定有界族的光滑紧支窗，支在 $1/2\le|t|\le 2$，置
$$
              A_T=\int\chi(t/T) A_q(t)\,dt,\qquad T\ge1 .
$$
两份重要估计是
$$
 \boxed{\begin{aligned}
        \|(1+H)^m A_T\Omega\|&\le C_{m,N}\,T^{-1/4}(1+Tq^2)^{-N},\\
                      \|A_T^* A_T\Omega\|&\le C_N\,T^{-1/2}(1+Tq^2)^{-N}
 \end{aligned}}                                                     \tag{3}
$$
对每个固定非负整数 $m,N$ 一致。两行均可用于同尺度不同时间窗或不同紧环上的测试，第二行右侧的 $q$ 仍指两窗共同的虚度参数。第一行的证明也适用于 $\chi$ 在零附近非零的任意固定紧支时间窗。

第一行直接用真空谱。位于空间动量 $\mathbf k$、质量 $m_0$ 的波为 $m_0^2\ell$ 乘 $T\widehat\chi(T(E_{m_0}-\omega_q))g(\mathbf k)$，$E_{m_0}=\sqrt{|\mathbf k|^2+m_0^2}$，略去整体符号和共同常数。小质量时 $E_{m_0}-\omega_q\asymp m_0^2+q^2$，大质量按线性增长。$d^2k\,dm_0/(2E_{m_0})$ 给第一行的平方上盖，低质量换元 $m_0=T^{-1/2}z$ 即可。

第二行要估计的是一整个乘积。把 $A_T$ 的动量转移测试
$$
           g(\mathbf k)\,T\widehat\chi\big(T(k^0-\omega_q(\mathbf k))\big)
$$
按 $|T(k^0-\omega_q)|\lesssim1$ 和 $|T(k^0-\omega_q)|\asymp L$ 的二幂薄层分开，最低层也记 $L=1$。再将空间方向按 $T^{-1/2}$ 的角宽作光滑有限重叠分片。记相应算子 $A_{T,L,i}$，角中心为 $n_i\in S^1$。每个角窗归一到单位尺度后各阶导数一致有界。

看 $A_{T,L_2,j}^* A_{T,L_1,i}\Omega$，每份转移支撑中的动量记为 $k_1,k_2$，两者均为未取伴随时的转移。非零贡献必须有
$$
 k_1\in\overline V_+,\qquad k_1-k_2\in\overline V_+ .
$$
因此 $Tq^2\lesssim L_1$，且
$$
 k_1^0-\mathbf k_1\cdot n_i\le C L_1/T,\qquad
 k_2^0-\mathbf k_2\cdot n_i\le C L_1/T .
$$
由 $k_2^0\ge|\mathbf k_2|-C(q^2+L_2/T)$ 和紧环的正内径，得
$$
                 |n_i-n_j|\le C\sqrt{(L_1+L_2)/T} .                 \tag{4}
$$
每个 $i$ 至多剩 $C(1+\sqrt{L_1+L_2})$ 个 $j$。即使薄层很大，此上盖仍可用。

以 $n_i$ 为第一轴，把动量写成 $p_\pm=(p^0\pm\mathbf p\cdot n_i)/\sqrt2$ 和 $p_\perp$。用正伸缩与 Lorentz 推进的组合把动量变为
$$
              (p_+,T p_-,\sqrt T p_\perp).                          \tag{5}
$$
共同酉保持真空。由于 $\Theta$ 为量纲三的标量，一个原转移测试在变后坐标中是原测试与逆变换的复合，乘 $T^{-3/2}$。这是 (5) 的逆 Jacobian，亦可由真空波的 $m_0^2$ 和测度因子直接核对。故两枚窗变后的前系数为 $T^{-1/2}$。

其余的任一固定阶 Schwartz 半范数至多为
$$
                 C_{N}\,(1+L_1+L_2)^d (1+L_\alpha)^{-N}
                      \quad(\alpha=1,2),                           \tag{6}
$$
固定半范数下 $d$ 不依赖 $N$，每窗用自身的 $L_\alpha$ 计迅降。具体地，支撑上 $p_+$ 有界于 $C(1+L_1+L_2)$，$T p_-$ 和 $\sqrt T p_\perp$ 同样有此上盖。小层 $L_1+L_2\ll T$ 时纵向空间分量离零，在变后坐标中
$T(|\mathbf p|-\mathbf p\cdot n_i)$
为变后横分量的平方除以 $|\mathbf p|+\mathbf p\cdot n_i$，且 $T(|\mathbf p|-\omega_q)=Tq^2/(|\mathbf p|+\omega_q)$。两式及其固定次导数只花 $L_1+L_2$ 的多项式。角窗用 $\sqrt T\,p_\perp$ 及上述纵向分量读取，偏离 $n_i$ 的数额由 (4) 支付。大层 $L_1+L_2\gtrsim T$ 时直接以多项式支付全部 $T$ 因子。最后 $\widehat\chi$ 及其导数在相应层有任意次衰减。

在新坐标用两次[能量估计 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)和 Fourier 对 Schwartz 空间的连续性，得到每对的范数至多
$$
      C_N T^{-1}(1+L_1+L_2)^{d'}(1+L_1)^{-N}(1+L_2)^{-N}.
$$
按 (4) 每个 $i$ 只多付层数的固定幂，$i$ 总数 $O(\sqrt T)$。因 $L_1\gtrsim T q^2$，先取足够多衰减再求和，即得 (3)。这里没有按 $T$ 估计未缩放的高能算子范数。

## 同号时间的局域化

在 $|t|\asymp T$，包 $F_q(t,\mathbf x)$ 集中于方向 $\mathbf x/t$ 落在稍大角片、且
$$
              1\le |\mathbf x|/|t|\le 1+\epsilon_1
$$
的区域，$\epsilon_1$ 可借缩小 $\epsilon_0$ 而预先指定。精确地说，允许**内侧**放宽
$|\mathbf x|\ge |t|-L$，$L\ge1$。用光滑截断，在去掉的部分，固定数目的时空加权半范数至多 $C_N(1+T)^d(1+L)^{-N}$，这里 $1\le L\le cT$，$d$ 只依赖所需半范数。角片外及外径以外用通常的非驻相分部，在稍大的固定角片和外径上截断即可。内侧用极径 $\rho=|\mathbf k|$ 分部。相位一阶导数模至少
$|t|\,\rho/\omega_q-|\mathbf x|\ge c(L+Tq^2)$，更高阶径向导数至多 $C_j Tq^2$，故每次可多得 $(1+L)^{-1}$。截断的导数不增加正幂，时空导数只乘有界的频率。两份时间窗用同样的控制。全包本身在任意固定 Schwartz 半范数下至多 $C(1+T)^d$，这也适用于不作内侧删减的情形。

取时间同号，$|t|\asymp T, |s|\asymp S$。用 $L=c_1\min(T,S)$ 作上述删减，取 $c_1,\epsilon_1$ 充分小，两个稍大角片的夹角仍有正下界。保留的两段时空支撑严格类空。事实上
$$
  |\mathbf x-\mathbf y|^2-(t-s)^2
   = (|\mathbf x|^2-t^2)+(|\mathbf y|^2-s^2)
                         +2(ts-\mathbf x\cdot\mathbf y).
$$
头两项的下界合计为 $-C c_1 TS$，末项至少 $c TS$。这说明在时间相差很大时为何内侧只准许较小时间的一小倍。下文只在两尺度互为固定多项式上盖时用此删减。

由此对于任意固定 $K>1$ 及 $N$，在
$\max(T,S)\le C\min(T,S)^K$、$T,S$ 足够大时，
$$
   \|A_T B_S\Omega\|+\|B_S A_T\Omega\|\le C_K (TS)^{-1/4}.           \tag{7}
$$
其中时间窗已经限制到同号。证明为先在上述两段上交换，删减误差在任意固定次数的应力乘积中为 $O_{K,N}(\min(T,S)^{-N})$，用[应力能量界](../../20261211-ising-c4-08-even-spectrum/operator.md)逐次估计即可。于是
$$
   \|A_T B_S\Omega\|^2
     =\langle A_T^* A_T\Omega,B_S^* B_S\Omega\rangle
                         +O_{K,N}(\min(T,S)^{-N}).
$$
现在用 (3)，反序相同。当两点交换子额外乘一个有界光滑的时间差窗，且其所有导数有界时，交换子读数仍是任意次幂小。此处用两点真空乘积的联合 Schwartz 半范数连续性，删减后完全为零。没有对任意时间分别取算子点值。

## 时序的安排

在两点坐标 $(t,\mathbf x),(s,\mathbf y)$ 上写过去分裂为
$$
        R^+=\beta(s-t)[\Theta(t,\mathbf x),\Theta(s,\mathbf y)]\Omega
                         +R_{\rm loc}.
$$
$\beta$ 光滑，在 $z\le-1$ 为零，在 $z\ge1$ 为一。此节先按未除公共 Fourier 单位的分裂写。余项支在 $|t-s|\le1,\ |\mathbf x-\mathbf y|\le1$。可先取[同向稿](parallel.md#带高次横导数的限制)的全空间分裂，最后在共同动量紧集上加回真实分裂的点支撑项。所有时间积分先乘两枚独立大截断 $\chi_0(t/R),\chi_0(s/R)$，$\chi_0$ 在零附近为一，$R$ 沿二幂趋于无穷。另取固定光滑的 $\rho_\pm$，$\rho_+$ 在 $s\ge2$ 为一，$s\le1$ 为零，$\rho_-(t)=\rho_+(-t)$。

当 $q,r>0$ 固定，去大截断的极限中，交换子一项可写为
$$
 \begin{split}
   &(\beta(s-t)-\rho_-(t))\,A_q(t)B_r(s)\Omega\\
   &\quad-(\beta(s-t)-\rho_+(s))\,B_r(s)A_q(t)\Omega .               \tag{8}
 \end{split}
$$
这里是两个时间积分内的核。确实新增的项各自在最右一槽作完整时间积分，其真空波满足 (3) 首行且相应虚度严格为正，所以是 $O_{q,r,N}(R^{-N})$ 于任意固定能量图范数，足以支付左槽的多项式。无需在 $q=r=0$ 直接作这个替换。

把两个时间轴分别按正负二幂壳和有界中心窗光滑分割。大截断只把归一化时间窗换成一致有界的紧支光滑族。

* 两时间异号且都充分大时，(8) 为零。同号且 $\max(T,S)\le C\min(T,S)^K$ 时，正时间可将 (8) 写为 $B_r(s)A_q(t)\Omega$ 加 $\beta(s-t)$ 乘交换子，负时间为 $-A_q(t)B_r(s)\Omega$ 加同样的交换子。按 (7) 整块的范数至多 $C_K(TS)^{-1/4}$。
* 当尺度相差更大，较大的时间记作 $S$。由 (8) 直接见最右一槽是这枚较大时间窗，系数可分离。比如 $s\gg |t|+1$ 时第二行消失，第一行的系数为 $1-\rho_-(t)$。其它三种顺序同理。有界中心窗也允许作较小的一端。此时由 (3) 首行和左槽固定的能量估计，代价至多 $C(1+T)^{d_0}S^{-1/4}$，其中 $T$ 为较小尺度，$d_0$ 是预先固定的整数。取 $K>4d_0+4$，全部这些块的代价可和。剩余有限多个尺度直接使用 Schwartz 连续性。
* 对 $R_{\rm loc}$，大尺度只剩同号、相近的两时间。上述两段删减后和支撑不交，未删部分的误差为任意次幂小。这一步也适用于把全空间分裂换成真实分裂的点接触。点接触在固定输出带上只是有限阶相对坐标导数的作用，具有同样的连续性。

因此先在右端的重排中去 $R$，获得一致于整个参数方块的绝对可和上盖。每枚时间块的应力窗关于 $q,r$ 在 Schwartz 空间连续，故去截断后的向量关于 $q,r$ 强连续。此推导只保证重排后连续，不使用未重排的无质量极限。

## 恢复动量读数

对固定 $q,r>0$，两枚大时间截断在两个时间频率中给出通常的近似单位。去大截断后得到 (1)。具体可先把两频率限制到离开真空谱锥的一个小邻域，外面的误差在任意所需的有限半范数中迅降。用 $(\mathbf k,\mathbf l)\mapsto k_q+l_r$ 作分解。Jacobian 满秩，因为 $\mathbf k/\omega_q,\mathbf l/\omega_r$ 相隔正距。加两枚小的频率偏差后仍如此。无跳跃开集中的实际核按[全能带去磨光](../chart/hard.md)可在相对动量和频率上作光滑代入，总动量积分只用固定紧带上的谱乘法。有限分片以总动量、壳上一枚角参数和两个频偏为坐标，允许在总动量上取光滑紧支测试后再用其任意固定阶偏导估计，故确实有 Hilbert 范数收敛。结合重排的强连续性即得 (2)。

## 范围

(2) 是按物理锥方向作光滑测试的强结论。它保留所有质量及自旋重数。化到输出静止系时，不能仅由角测试的平滑性删去全部角平均。下页讨论其对[零轴公式](trace.md)的使用。所有结论都以上述物理量的存在、谱估计和几何校准为前提。

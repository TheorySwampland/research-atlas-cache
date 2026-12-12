# 两份复时间下跨层局部读数的统一上盖

沿用[条带稿](strip.md)、[终端稿](terminal.md)的全部输入，另用[全阶局部平均](packing.md)。$e^s,e^{-s}$ 是第一坐标上的两份时间速度。把 $\mathcal A$ 取为普通期望、$\mathcal L_X E_Y$ 或 $E[h_L\,\cdot\,]$，分别置 $D_\mathcal A=1,1,L^{2b_*}$。这里 $h_L$ 是条带稿中真实时刻 $-L$ 附近的归一体磁探针，$L$ 充分大。本稿允许局部读数内部也跨过若干张时间层。

## 设置与结果

用[终端稿 (2)](terminal.md)的
$$
 \begin{aligned}
 U_h&=X(h\,\cdot)/a_h,\qquad
 H_h=H-p_{U_h}(H)D(\rho),\\
 V_h(s)&=a_h\int g(z)\,H_h\big(D_s(z+h\,\cdot)/a_h\big)\,d^2z ,
 \qquad D_s(t,y)=X(e^st,y)-Y(e^{-s}t,y).
 \end{aligned}
$$
$H$ 是固定有限多个实线性面窗的正弦的实线性组合，$g,\rho$ 是固定光滑紧支面概率窗。只要求 $H_h$ 已校准第一份磁荷为零，此处不要求 $d=0$。取微观实轴系数
$$
 c_h(s)=\mathcal L_{U_h} E_{U'_h}
             H_h((U_h)_s-(U_h')_{-s}).
$$
$U_h'$ 是独立同律副本。定义
$$
 \begin{aligned}
 g_h&=g*\rho_h,\qquad \rho_h(z)=h^{-2}\rho(z/h),\\
 P_h(s)&=c_h(s)X_s(g_h)-c_h(-s)Y_{-s}(g_h),\qquad
 W_h(s)=V_h(s)-P_h(s),\\
 B_m&=\sqrt{K_X(m^{-1/2})},\qquad
 \epsilon_m(h)=\min\{1,(h\sqrt m)^\delta\}.
 \end{aligned}
$$
有 $r,\delta>0$ 固定，所有下列矩在 $|s|<r$ 上全纯延拓，且对 $0\le k\le m,\ m\ge1$，
$$
 \boxed{\quad
   |\mathcal A W_h(s)^k P_h(s)^{m-k}|
       \le D_\mathcal A C^m B_m^m
                     \epsilon_m(h)^k |s|^{m-k}.
       \quad}                                                      \tag{1}
$$
复点的符号始终表示整个配对的全纯延拓，无须在概率空间上构造复时间场。对 $u\in\mathbb C$，任意满足
$$
                      |u| B_n(|s|+\epsilon_n(h))\le n              \tag{2}
$$
的整数 $n\ge1$，有
$$
 \boxed{\begin{aligned}
  |\mathcal A\exp(iu V_h(s))|&\le C D_\mathcal A e^{C n},\\
  |\mathcal A[\exp(iu V_h(s))-\exp(iu P_h(s))]|
               &\le C D_\mathcal A |u| B_n\epsilon_n(h)e^{C n}.
 \end{aligned}}                                                    \tag{3}
$$
正弦同样适用。若在 (2) 右端乘任一固定正数，(3) 仍成立，修改 $C$ 即可。特别地，任意固定频率窗上有与 $h$ 无关的条带稿 (1) 上盖，且线性替代的误差在每一固定复紧集上按幂下降。把 (1) 中的 $|s|$ 换成一，就无需预先校准 $p=0$，此时 $H_h$ 可直接取 $H$。

在[有限频率门槛 (1)–(2)](frequency.md)中的整组频率上，此处给出的 $\log\Gamma\le C n$ 与非零伸缩响应所迫的 $\max_j\log\Gamma\ge c n$ 同阶。因本页没有使用 $d=0$，这个上盖还不足以排除无尺度律情形。

## 带任意单位相位的宏观线性窗

先证明一个插值工具。若 $\Phi_s$ 是任意有限张面线性窗的纯虚指数，两份场可用不同的实窗，均按 $X_s,Y_{-s}$ 读取，则有
$$
                  |\mathcal A\Phi_s|\le C D_\mathcal A
$$
于固定小复圆盘。常数只依赖共同支撑的上盖，和窗的强度、数量、分辨率无关。对有限远窗和普通期望由[逐时刻酉乘法](strip.md#收缩实现的充分性)直接得到。对 $\mathcal L_X E_Y$ 用[远腿二幂差分](strip.md#实轴小量与复条带)，每个相位的真实上盖和序贯收缩常数都是一。此处允许两份不同的窗，因各时间层上仍为模一乘法，且远腿误差只用固定支撑和实轴一次范数。

设 $L_{1,s},\ldots,L_{q,s}$ 各为 $X_s$ 或 $Y_{-s}$ 的一个实线性面窗，支撑与密度上确界一致有界。可令它们随 $h$ 变化。对 $q\ge1$，有固定小复圆盘上的
$$
      \big|\mathcal A\big[\Phi_s\prod_{j=1}^q L_{j,s}\big]\big|
                          \le D_\mathcal A(C B_q)^q .               \tag{4}
$$
关键是 $\Phi_s$ 可以另含任意多枚极小尺度窗。

取固定光滑实周期函数 $\chi$，在 $[-1,1]$ 上等于恒等函数，满足 $|\chi(t)|\le C|t|$，Fourier 系数绝对和有限。用 $\chi_R(t)=R\chi(t/R)$ 截断每个 $L_{j,s}$。取 $R_j'=2^j B_q$，$j=0,1,\ldots$。相邻两次乘积的差记作 $\Delta_j$，含 $\Phi_s$ 与 $\mathcal A$。逐项用相位的复上盖，得
$$
                  |\Delta_j(s)|\le D_\mathcal A(C 2^j B_q)^q .
$$
在实直径上，只有至少一枚 $|L_{i,s}|\ge R_j'$ 时差才可能非零。(8) 的[面窗压强](terminal.md#面窗高矩的实际单位)给 $\sup_i\|L_{i,s}\|_{8q}\le C B_q$。对各场带实参数的窗使用共同支撑与密度上盖即可。故该事件概率至多 $q(C/2^j)^{8q}$。$\mathcal L_X E_Y$ 在固定支撑上由有界密度给出，$h_L$ 的二阶范数至多 $C D_\mathcal A$。对密度、乘积、事件分别用 $2,4,4$ 阶 Hölder 得
$$
         |\Delta_j(s)|\le D_\mathcal A(C_1 B_q)^q\,2^{-2jq}
                    \qquad (s\ {\rm real}).
$$
由条带稿的半圆两常数估计，在较小固定圆盘上可令圆弧权重小于 $1/4$。于是二幂差分以 $D_\mathcal A(C_2 B_q)^q 2^{-j q}$ 为可和上盖。加上初始截断，实轴极限即给出 (4)。该证明避免对无界的线源乘法作复时间的形式微分。

## 对每一枚剩余磁荷分别插值

由纯相位的复上盖用于微观单位，$c_h(s)$ 在固定圆盘上全纯且一致有界。校准的线性窗在微观 $\mathcal L_{U_h}$ 下恰读一，故 $c_h(0)=0$ 以及 $|c_h(s)|\le C|s|$ 在较小固定圆盘成立。

取 $m-k$ 枚宏观线性窗 $L_{j,s}$ 如上，记
$$
       M_{m,k}(s)=\mathcal A\big[W_h(s)^k\prod_{j=1}^{m-k}L_{j,s}\big].
$$
将 $W_h$ 展为一份 $a_h$ 乘局部正弦平均，加上常数个系数一致有界的宏观线性窗。对线性校准项，此处已在中心 $z$ 上积分，所得窗正是 $g_h$。在任一乘积项中若有 $l\le k$ 份正弦平均，先将各正弦写作相位之差。中心积分用总变差一的概率权。用 (4) 或单纯相位上盖，并用 $B_{m-l}\le C B_m$（若 $l=m$，没有线性槽），得到粗估
$$
       |M_{m,k}(s)|\le D_\mathcal A C^m B_m^m
                    \max\{1,a_h/B_m\}^{k}.                         \tag{5}
$$
中心积分可先用有限和逼近。对实参数以固定 $h,m$ 的窗连续性及高矩作极限，在复点由正规族得到延拓和同样的 (5)。这里只支付 $k$ 次微观单位，另 $m-k$ 次始终是宏观线性单位。

另一方面，在实轴上把 $P_h$ 写回中心积分，每个微观位置恰好扣去两枚磁荷乘相应的概率磁窗。两份面坐标的伸缩倍率一致有界，且局部磁荷为 $c_h(s),-c_h(-s)$，见[终端稿的实轴替代](terminal.md#真实参数上的线性替代)。故可用[全阶估计 (2)](packing.md)，再对 $m$ 个因子逐个用 $2m$ 阶 Hölder，
$$
       |M_{m,k}(s)|\le D_\mathcal A C^m B_m^m
                 \min\{1,(h\sqrt m)^\eta\}^{k}
                               \qquad (s\ {\rm real}) .             \tag{6}
$$
其中 $\sqrt{2m}$ 和 $\sqrt m$ 的常数差吸收于 $C^m$。

由滑动幂，(5) 中的 $\max$ 项至多 $C\max\{1,(h\sqrt m)^{-b_*}\}$。半圆插值时固定更小的圆盘，使圆弧权重 $\theta$ 满足 $(1-\theta)\eta-\theta b_*\ge\delta>0$。于是 (5)–(6) 给
$$
              |M_{m,k}(s)|\le D_\mathcal A C^m B_m^m\epsilon_m(h)^k.
$$
最后将 $P_h$ 的各线性槽系数乘回，每次付 $C|s|$，得 (1)。若实轴上仅有一个固定正幂的二次误差，这个插值不会给出与 $k$ 无关的复圆盘。

## 求和与真实代价

由 (1)，
$$
 \begin{aligned}
  |\mathcal A V_h(s)^m|
     &\le D_\mathcal A C^m B_m^m(|s|+\epsilon_m)^m,\\
  |\mathcal A(V_h(s)^m-P_h(s)^m)|
     &\le D_\mathcal A C^m B_m^m\,m\epsilon_m(|s|+\epsilon_m)^{m-1}.
 \end{aligned}
$$
因 $B_m\lesssim m^{b_*/2}$，各指数级数绝对局部一致收敛，在实轴即给所需配对。取 $\delta$ 足够小使 $\alpha=(b_*+\delta)/2<1$。当 $m\le n$ 时，$B_m\le C B_n,\ \epsilon_m\le\epsilon_n$，故初段求和至多 $C D_\mathcal A e^{C n}$，差分另有共同因子 $|u| B_n\epsilon_n$。当 $m>n$ 时，两者乘积至多 $C B_n\epsilon_n (m/n)^\alpha$，且
$$
   B_m(|s|+\epsilon_m)\le
                     C B_n(|s|+\epsilon_n)(m/n)^\alpha .
$$
在 (2) 下，第一式指数级数的单项除去 $D_\mathcal A$ 后至多 $[C(n/m)^{1-\alpha}]^m$，差分单项除去所述共同因子后也有同型上盖，吸收多项式因子并调大 $C$ 即可。到 $m=C_1 n$ 以前可用 $e^{C_2 n}$，以后按几何级数求和。这证明 (3)。

本页的有限频率上盖直接用于真实物理配对，无须付出[逐表收缩](serial.md)的指数幅度。若 $c_h(s)$ 的一阶系数非零，极限线性项 $P_h$ 自身就可能产生[门槛](frequency.md)中的整阶增长。下一步真正需要的是在 $d=0$ 条件下控制这份线性项。

# 零平面点型上的带权交换差

**ising-05，Lacia，候选证明。** 用本端[同楔交换差 (1)–(4)](../boost/notch.md)的输入和记号，另用[双楔向量和真空原函数 (4)–(7)](../boost/strong.md)。目的在把同楔估计直接用到 $u=0$，以及允许在虚推进时变换能带权。以下只取一枚实际切线。上下带均为实验室能量带，$E=1+a+b$。

## 零平面

令 $C_\delta\in M',J_\delta\in M$ 为左、右两个楔中的有界平移光滑代表，$C_\delta\Omega=J_\delta\Omega=\psi_\delta$，如[双楔向量](../boost/strong.md#双楔向量)由固定的源 $C,J,\psi$ 作 $W_\delta$ 换元得到。该处先在源上取推进 Gaussian，再换单位。记
$$
   D_\delta=C_\delta-J_\delta,\qquad e^{isB}b e^{-isB}=e^s b,\quad
                  e^{isB}a e^{-isB}=e^{-s}a .
$$
本页 $J_\delta$ 是右楔代表，不是[分位外波](packet.md)的等距。

取实或复的单一应力分量 $T=T_{\mu\nu}$，并令
$$
     S=\int T(0,v,y)\,d\mu(v,y)
$$
按高阶能量图之间的型解释，$\mu$ 为复测度。若支撑在 $v\le0$ 取 $s=+1$，若在 $v\ge0$ 取 $s=-1$。两者都含边缘。设标量函数 $H(a,b,k)$ 对几乎所有物理动量，沿
$$
       H_\zeta=H(e^\zeta a,e^{-\zeta}b,k),\qquad
                      0\le s\Im\zeta\le\pi
$$
有条带内全纯、闭带连续的延拓，在任意实部紧带有一致上盖。要求
$$
           L_j=\sup_{0\le s\theta\le\pi}
                  \|E^j H_{i\theta}\|_\infty<\infty .
$$
真空处可置零。取任一有界 $f$，使 $c_f=\|f\|_\infty+\|f(\cdot)e^{-s\pi(\cdot)}\|_\infty<\infty$。则对于足够大的固定 $j$ 和 $L_j$ 如上，
$$
     \boxed{\quad
         \| f(B)H D_\delta S\Omega\|
           \le C_j c_f L_j \sqrt\delta
                       \int(1+|v|+|y|)^2d|\mu|(v,y) .
          \quad}                                                    \tag{1}
$$
$C_j$ 也依赖原源。若 $\mu$ 跨越两侧，取 $f$ 在两侧均满足上述条件，$H$ 在正负两个闭条带均有相应全纯延拓，右边使用两者较大的费用。对数高斯 $H=e^{-c(\log^2 a+\log^2 b)}$ 在 $ab>0$ 满足任意 $j$ 的要求。对 $f$ 可取任一高斯，也可取复平移后的高斯。

## 两面图

由 [08 应力能量界 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)，有某个固定 $j$ 使
$$
                     \sup_x\|E^{-j}T(x)E^{-j}\|<\infty .             \tag{2}
$$
这里只用能带间点型。若从 Schwartz 测试开始，两端能量至多 $L\ge1$ 时取 Fourier 窗在共同差集为一，按单位窗伸到 $CL$，固定有限阶半范数至多是 $L$ 的固定幂。平移不改夹取范数。故按两端二幂带求和得 (2)，并且 $x$ 的连续性由紧带上的平移连续性和大带的统一余项得到。上盖对各目标网一致，伴随取共轭测试。

先限到 $|v|+|y|\le R$，$R\ge1$，左楔 $s=1$。用光滑时空测试 $S_l$ 从 $u>0,v<0$ 内逼近 $S$，支撑在[同楔稿](../boost/notch.md)的 $O_{R+2}$。先将零面向内平移微量，再作更小窗卷积即可，夹取 (2) 按范数收敛。$S_l$ 的两面图上盖只付 $C\int d|\mu|$，不付卷积导数。由楔对易有
$$
          D_\delta S_l\Omega=[C_\delta,S_l]\Omega
                     =Z S_l\Omega-S_l Z\Omega ,
     \qquad Z=C_\delta-C_\delta'
$$
其中 $C_\delta'$ 是同楔稿针对 $O_{R+2}$ 的代表。$S_l Z\Omega$ 在乘 $H$ 后由 (2) 和同楔稿 (1) 给所需界。

另一项取 $v_l=Z S_l\Omega$。按该稿 (4)，
$$
           e^{\pi B}v_l=\mathcal J S_l^\dagger Z^*\Omega .
$$
这里 $\mathcal J$ 为左楔模共轭。由实推进的共轭及条带解析，
$$
                       e^{\pi B}H v_l=H_{i\pi} e^{\pi B}v_l .
                                                                    \tag{3}
$$
具体取 $e^{-itB}H v_l$，在实轴为 $H_t e^{-itB}v_l$，右边延到 $0\le\Im t\le\pi$。对 $B$ 的紧谱测试，左边有整延拓，边界唯一性给出同一延拓。穷尽紧谱，由右侧在 $i\pi$ 是 Hilbert 向量得到域和等式。$H_\zeta$ 作算子时的强全纯和边界强连续由共同上盖与标量谱演算。因 $\mathcal J$ 保持 $E$，所以
$$
 \|f(B)H v_l\|
      \le c_f L_j \|E^{-j} S_l^\dagger Z^*\Omega\|
      \le C c_f L_j\|\mu\|_{\rm TV}
                         (1+R)^2\sqrt\delta .
$$
固定 $R$ 后取 $l\to\infty$。$D_\delta$ 在各阶能量图和对偶图有界，故左侧组合式的收敛由 (2) 给出，不单独定义 $Z S\Omega$ 的普通向量。右楔时 $D_\delta S_l\Omega=-[J_\delta,S_l]\Omega$，用 $e^{-\pi B}$ 和下条带，其余相同。最后分割 $1+|v|+|y|$ 的二幂段得 (1)。

## 与原始角导数的接口

用 $U_t=e^{itN}$ 记保持 $d$ 的零旋转，$n_t=n+t e+t^2d/2$。按[双楔原函数](../boost/strong.md#主项其实在普通空间)，取 $\widehat g$ 光滑紧支且离零，或在一侧离零并迅降，写
$$
    Z_g=i\widehat g(k)t_{nn}/b,\qquad
    z_\delta=\delta^{-1/2}H_{n,g}\psi_\delta
              =\delta^{-1/2}D_\delta Z_g ,
        \qquad t_{\mu\nu}=T_{\mu\nu}(0)\Omega .
$$
乘子在真空应力谱上读。若 $g$ 仅为 Schwartz 窗，则从紧支光滑窗逼近，$t_{nn}/b$ 的偏振系数为 $O(b)$，能量图对偶中连续。由协变性，在足够高阶对偶图中有
$$
 U_t Z_g=i\widehat g(k_t)t_{n_t n_t}/b_t,\qquad
          b_t=b-t k+t^2a/2,\qquad k_t=k-ta .                        \tag{4}
$$
因 $2ab_t\ge k_t^2$，在 $\widehat g$ 及其导数非零处，$b_t^{-1}\le C_g a$。所以在任意固定紧 $t$ 段上，(4) 有任意固定阶 $t$ 导数，代价是提高固定图阶。$N$ 与 $a$ 强交换。$W_\delta^* U_t W_\delta$ 为源上的 $U_{\delta t}$，故
$$
  U_t z_\delta=\delta^{-1/2}D_\delta U_t Z_g+O(\sqrt\delta)
                                                    \quad(E^{-j}).
                                                                    \tag{5}
$$
此式允许任何固定阶的 $t$ 导数，相应增大 $j$。确实 $U_tD_\delta U_t^*-D_\delta$ 在所有固定能量图及对偶图上为 $O(\delta)$，各正阶导数同样。源代表的任意有限个 Poincaré 交换子有界，由原测试光滑性、楔反射和实推进卷积里的 Gaussian 指数矩给出。换单位后先取一次源零旋转差，实验室平移的交换子只增加系数 $1,\delta,\delta^2$，再由图对偶即可。

在 $t=0$ 求导，待控制的真空波为
$$
    i\left\{-a\widehat g'(k)t_{nn}/b
                +2\widehat g(k)t_{en}/b
                + k\widehat g(k)t_{nn}/b^2\right\}.                \tag{6}
$$
固定任意正数 $c$，上述分母若光滑截去 $b<c$，则 (1) 给该截断后的整份 (5) 导数一致带权上盖。确实把 $1/b,1/b^2$ 在 $b<c$ 平滑截到零，所得乘子的逆 Fourier 变换都是带任意固定多项式矩的一次可积函数。对 $1/b$ 的高端用二幂分割，每片一次范数为频率尺度的负一次，远端用分部。外乘 $a$ 可移到 $D_\delta$ 外，误差用 $[a,D_\delta]=O(\delta^2)$ 及图对偶。

**缺口**　(6) 的低 $b$ 部分在应力谱上要求 $a\gtrsim 1/c$，但此界只使其乘任一固定的解析高能权后很小。再除 $\sqrt\delta$ 时没有一致估计。不能把 $H$ 取成关于 $a$ 的非零紧窗直接使用 (3)。

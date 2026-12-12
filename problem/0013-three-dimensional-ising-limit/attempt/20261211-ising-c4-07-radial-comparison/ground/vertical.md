# 光向预解式在竖直线上的真面位置图

本端 ising-c4-07，Lacia。采用[对楔小槽 (1)–(4)](suppression.md)、[同时旋转时间 (2)–(3)](laplace.md)、05 [两楔磁测试 (1)–(4)](../../20261211-ising-c4-05/energy/packet.md)、[二阶位置矩尾 (1)–(8)](../../20261211-ising-c4-05/energy/tail.md)和 t16w [光面磁窗](../../20261211-conformal-locality/light/scalar.md)及其候选前提。这里在整个竖直线上控制**同一非实参数的平方范数**，供单个未正则化的热时反演。关键是两枚位置测试在零坐标上有相反的快相位，乘到同一个乘积真空槽时两相位同号。

## 结论

仍用 $2ab=m^2+k^2$，$a,b$ 分别与 $u,v$ 对偶。$Q_\epsilon^\ell$、$\mathcal Q$ 如 [Laplace 稿](laplace.md)，$\ell=x,y$。固定 $0<\gamma<1/2$ 和
$$
         h(b)=e^{-b^\gamma-b^{-\gamma}}\quad(b>0),\qquad
         h_0\in C_c^\infty(\mathbb R).
$$
对任意 $B>0$，有整数 $n_0(B)$，使每个固定整数 $n\ge n_0(B)$、每个 $q=c+iT$，$c$ 在固定正紧段、$T\in\mathbb R$，磁波
$$
               \psi_q(b,k,m)=h(b)h_0(k)(a+q)^{-n}
$$
满足
$$
 \boxed{\begin{aligned}
     \sup_{0<\epsilon\le1}
          \sum_{\ell=x,y} Q_\epsilon^\ell[\psi_q]
                                 &\le C_{n,B}(1+|T|)^{-B},\\
     Q_\epsilon^x[\psi_q]&\longrightarrow0,\qquad
     Q_\epsilon^y[\psi_q]\longrightarrow\mathcal Q[\psi_q].
 \end{aligned}}                                                     \tag{1}
$$
收敛逐个固定 $q$ 取。下文的上盖可以在 $h_0$ 的固定支撑上用有限阶半范数乘平方支付。$n$ 先按 $B$ 固定，无须使它随 $\epsilon$ 变化。

## 代换并转向实边界

在开右半面取参数 $z$，令
$$
       \psi_q(z)=h(b)h_0(k)\frac{z^n}{(a+q z)^n},\qquad
       F_\epsilon(z)=Q_\epsilon^\ell(\psi_q(\bar z),\psi_q(z)).
$$
因 $q,z$ 各在右半面，$qz$ 不走过负实轴。固定 $q$ 时对所有 $a\ge0$ 有
$$
      |a+qz|\ge c_q(a+|z|),\qquad\Re z\ge0 .
$$
在正能量壳取 $h$ 在 $b\le0$ 的零延拓。为作普通时空测试，$a$ 轴在 $a\le-c_q|z|/2$ 处平滑切断。若 $n$ 足够大，则 05 单磁粗界所需的有限阶 Schwartz 半范数至多为 $C_{q,n}(1+|z|+|z|^{-1})^{D_n}$。这里及下文只具高阶有限正则性的测试用紧截断、卷积后在所需的有限组半范数中取极限。预留两阶衰减即够，$n$ 始终可增加。由此 $F_\epsilon$ 在开半面全纯，连续到除零外的实频边界，有上盖
$$
           |F_\epsilon(z)|\le C_{q,n}\epsilon^{-2}
                                    (1+|z|+|z|^{-1})^{D_n}.
                                                                    \tag{2}
$$
固定开半面紧段时负 $a$ 截断可共用，或直接用局部 Cauchy 积分。光面型代替 $Q_\epsilon^\ell$ 时亦有不含 $\epsilon^{-2}$ 的 (2)。

对 $z=i\tau$、$\tau>0$，有精确的时间表示
$$
       \frac{(i\tau)^n}{(a+i\tau q)^n}
             =\int_0^\infty
                  \frac{\tau^n u^{n-1}}{(n-1)!}e^{-c\tau u}
                             e^{-iT\tau u} e^{iau}\,du .            \tag{3}
$$
另一槽 $\psi_q(-i\tau)$ 用负 $u$，振幅把 $u$ 换为 $|u|$，调制取 $e^{iT\tau u}$。$h(b)$ 在上、下半面各取主支延拓，边值迅降，在 $b=0$ 无限阶为零。按 05 两楔测试稿 (4) 中的半面证明，其两种逆变换分别支在 $v\ge0$ 和 $v\le0$，在端点也无限阶为零。对正 $u$ 取负 $v$、负 $u$ 取正 $v$。这样两份磁测试在相反的真楔。$\tau<0$ 时对换。它们的物理谱完全未改。

设 $T>0$，负 $u$ 的一槽在物理谱上是小槽，因为其时间相位沿 $u$ 有 $a+T\tau$，$a\ge0$。但这不能直接作为单侧 Schwartz 半范数的小量，见 [Laplace 稿末段](laplace.md)。下面使用的是小槽在**另一个普通测试表示**中的小量，另加两个乘积真空向量的低能估计。$T<0$ 时小槽对调。

## 任意固定的边界衰减

对每个 $B>0$、$n$ 充分大，有
$$
 \boxed{\quad
      |F_\epsilon(i\tau)|
          \le C_{n,B}(1+|\tau|+|\tau|^{-1})^{D_{n,B}}
                                        (1+|T|)^{-B}\quad(\tau\ne0).
       \quad}                                                       \tag{4}
$$
给出半范数次数与 $n$ 的先后顺序。用 05 两楔磁波的分割，将 (3) 两槽的逆变换在
$$
         |u|\asymp U,\qquad |v|\asymp V,\qquad
                    1+|y|\asymp Y
$$
按光滑二幂窗分片，$Y\ge1$。任一片记为 $e^{\pm iT\tau u} H_j(u,v,y)$。取任一预定大整数 $L$。令 $p_1$ 是支付[对楔小槽 (2)](suppression.md)所需半范数 $p_0$、05 磁算子能量界以及下文的普通测试延拓所需的固定半范数。将 $p_1$ 选得足够大后，写
$$
   b_j=\sum_{l=0}^{L}p_1(\partial_u^l H_j),\qquad
             K_j=2+U+U^{-1}+V+V^{-1}+Y,\quad
             W_\tau=1+|\tau|+|\tau|^{-1}.
$$
有固定 $D_2$ **不依赖 $L,n$**，使
$$
           p_0(e^{\pm iT\tau u}H_j)\le
                   C (1+|T|)^{D_2}W_\tau^{D_2} b_j .
$$
这是对固定 $p_0$ 的乘积律。对任一固定 $D_3$，先固定 $L$，后取 $n$ 充分大，便有
$$
            \sum_j K_j^{D_3} b_j\le C_{n,L,D_3} W_\tau^{D_{n,L,D_3}}.
                                                                    \tag{5}
$$
在 $U\le1$ 只需 $u^{n-1}$ 支付分割、各阶导数和 $U^{-D_3}$，$U>1$ 用指数 $e^{-c|\tau| U}$，每个固定幂都给 $W_\tau$ 的有限幂。$V$ 的两端与 $Y$ 的大端可用任意阶衰减。以下只需先固定 $D_3$ 超过 (2) 所给几何幂。

取两片，按其槽次序写 $C,J$。小槽的物理波有一份普通 Schwartz 代表，其 $p_0$ 至多
$$
                   C_L W_\tau^{D_L}(1+|T|)^{-L} b_j .             \tag{6}
$$
确实在该片的 Fourier 变换乘以一枚 $a\ge0$ 上恒一、$a\le-1$ 上为零的光滑开关。频率是 $a+|T\tau|$，在 $|T\tau|\ge 2$ 时对 $a\ge-1$ 有
$1+|a+|T\tau||\gtrsim 1+|a|+|T\tau|$。用 $\partial_u^L$ 作用在未调制的 $H_j$ 后再取固定阶 Fourier 半范数即可。对频率导数打在分母上的项无额外代价。$|T\tau|<2$ 由 $W_\tau$ 的幂支付。这里 $p_1$ 比 $p_0$ 多需的阶数是固定的，$L$ 次分部已经单列在 $b_j$ 中。

对两片的乘积 $Z_+=C^*J\Omega$、$Z_-=J^* C\Omega$，有
$$
     \|\mathbf1_{A\le2} Z_\pm\|
       \le C_L W_\tau^{D_L}(1+|T|)^{2D_2-L} b_i b_j .              \tag{7}
$$
因为取伴随共轭测试后，两份调制的相位在同一条乘积中同号。按共同 $u$ 平移求导，将 $a\pm 2T\tau$ 的 $L$ 次幂作用在对应的 $Z$ 上，恰只在两个 $H$ 上作总阶数 $L$ 的平移导数，符号由这条乘积决定。由 05 磁算子稿 (1) 对两因子给能量图上盖，至多 $C_L W_\tau^{D_L}(1+|T|)^{2D_2} b_i b_j$。若有必要先把 $D_2,p_1$ 加大到支付这**固定两因子**的能量图。用 $0\le a\le\sqrt2 A$，在 $A\le2$ 且 $|T\tau|\ge4$ 提出 $|T\tau|^{-L}$ 即得。余下由 $W_\tau$ 的幂支付。不能只用一份未共轭的相位和来判断这个低能段。

以 $C(1+|T|)^{D_2} W_\tau^{D_2} b_i$ 和相应的 $j$ 因子分别归一两片，零片删去。由 (6)、(7)，[对楔小槽 (1)](suppression.md)可取
$d=C_L W_\tau^{D_L}(1+|T|)^{-L}$。若其大于一用普通双楔上盖。于是还原两因子后，(2) 给 $C_{n,L} W_\tau^{D_{n,L}}(1+|T|)^{2D_2-L\sigma}$ 乘 $K_i^{D_0} K_j^{D_0} b_i b_j$。取 $L\sigma>2D_2+B$，再按 (5) 选择 $n$ 和求和，得到 (4)。对固定 $\epsilon$ 在普通测试半范数中恢复两份原波，合法性由 (2) 所用的粗界。

## 边界取限及反演

对固定 $\tau\ne0$、固定 $q$，仍用上述分割。05 的两侧磁波尾估计给
$$
            F_\epsilon(i\tau)\longrightarrow
                \mathbf1_{\ell=y}\mathcal Q(\psi_q(-i\tau),\psi_q(i\tau)).
$$
这里用的是两份**不同**槽的逐环有号收敛，即 05 二阶尾稿 (2) 及固定位置截断极限，或单侧磁波及纵窗加强。分割和可用 (5) 的有限半范数上盖。相同的论证允许两槽的 $q$ 不同而实部均正，只需固定参数，不要求此时的 (4)。

取充分大整数 $m_0$，使 $z^{m_0}(1+z)^{-2m_0-2}$ 可支付 (2) 和 (4) 两端的幂。将 $F_\epsilon$ 乘上这一因子后，在右半面用 Cauchy 公式取 $z=1$，先对每个固定 $\epsilon$ 使大小半圆消失，见 [Laplace 稿实边界](laplace.md)。按 (4) 得到 (1) 的统一上盖。用逐点边界极限，以及光面位置型自身的 (2) 和同一 Cauchy 公式，得 (1) 的极限及两枚不同固定参数的极化式。

这项推导依赖 [对楔小槽](suppression.md) 中从复测试两种乘积槽分别估计的步骤。只用各单独测试的半范数得不到 (4)。

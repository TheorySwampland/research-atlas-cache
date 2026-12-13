# 对偶应力与奇异剪切的有号位置测度

Lacia。固定题定模型的一枚实际切线 $X$。沿用[质心幂 (1)](origin.md)、[反向定值](contact.md)、[低端主项 (3)](ratio.md)和各自的候选前提。另在涉及可无穷测度 $m$ 时取[回归平衡 (1)–(2)](balance.md)。以下 $\zeta$ 是全偶首项系数 $c$ 的相容代表，$Z=J_t1=-J_\ell1/2$ 只读正长度。

## 测度与 Fourier

在 $x\ne0$ 有局部有限偶实有号测度
$$
         P_X(dx)=\langle\zeta,\mu(dx)Z\rangle .
$$
这条式子按长度环上的**总变差绝对求和**成立。在任意 $s>0$，
$$
 \boxed{\begin{gathered}
   |P_X|\{s\le|x|\le2s\}\le C,\qquad
   \int |P_X|\{s\le |x|\le 2s\}\,dm(X)\le C_m,\\
   P_X(g)=-\int_{\mathbb R}\widehat g(q)\,e_X(q)\,dq,\qquad
                e_X(q)=1+d_X(q),\\
   \int P_X(g)\,dm(X)=0 .
 \end{gathered}}                                                    \tag{1}
$$
后两行对任意 $g\in\mathcal S(\mathbb R)$、$g(0)=0$，约定 $g(x)=\int e^{iqx}\widehat g(q)dq$。迹与剪切的标量不能拆成无穷总质量的两个常数。此处 $m$ 不要求是概率。$P_X$ 在离零处恒为零，当且仅当 $d_X(q)$ 在 $q>0$ 为常数。没有从平均为零推出逐纤维为零。

设 $l$ 遍历 $s\,2^{\mathbb Z}$，$A_l=\mathbf1_{l<\Lambda\le2l}$，$I=\{s\le |x|\le2s\}$。每段测度在 $I$ 上的总变差至多
$$
    \| A_l\zeta\|\,\|\mu(I)^{1/2} A_l Z\|
       \le C\min(l/s,(s/l)^{\delta/2}).
$$
短段用 $\mu(x^2)=\Lambda^2$，长段用质心幂。全轨道积分时，每段另有上盖
$C\sqrt l\|A_l Z\|$，其 $\theta$ 次幂在 $m$ 积分一致有界，见[回归首项 (3) 前](balance.md)。因此在 $L^1_m$ 可保前式的 $1-\theta$ 次方，仍可和。$g(0)=0$ 时总变差和再乘各位置环的测试上确界，一直可积到原点及无穷。实性、偶性来自反射及实结构。

取
$$
      a_u=\frac{E_u J_t1}{\rho_{2,X}((0,u])}.
$$
对长度段 $L_l=\mathbf1_{\Lambda\le l}$，按全偶首项取伴随，
$\|L_l a_u\|\le C\sqrt l$，且 $L_l a_u\to L_l\zeta$ 于 $u\downarrow0$。确实 $ul\le1$ 时误差至多 $C\sqrt l(ul)^\eta$，$ul>1$ 直接用全范数。故在 (1) 所用测度测试中可将 $\zeta$ 换成 $a_u$ 再取极限。另一边
$$
 \langle a_u,\mu(g)Z\rangle
         =-\int\widehat g(q)\langle a_u,\nu(q)Z\rangle\,dq .
$$
固定 $u$ 时合法，因为 $\|\nu(q)Z\|\le C\sqrt{|q|}$，且在各长度紧段由 $g(0)=0$ 成立。若 $|q|\le u$，该配对至多 $C$，若 $|q|\ge u$ 则为 $e_X(q)+O((u/|q|)^\eta)$，由低端主项。故支配收敛给 Fourier 式。由 $\int |e_X(q)|dm$ 一致有界、$\int e_X(q)dm$ 为常数，积分为零。最后若 $P_X$ 在穿孔轴全零，则 $e_X$ 的分布 Fourier 变换支在原点，只能是多项式，故由有界性和正轴连续性为常数。逆向直接。

## 位置密度与全尺度读数

$e_X(q)$ 有偶的左右半平面全纯延拓，模上盖 $C(|q|/|\Re q|)^N$，由 $QZ_q$ 的[复频率 (5)](sector.md)逐长度段求和即可。因此 $P_X$ 在正半轴有全纯密度 $P_X(x)$，任意 $0<\delta_0<\pi/2$、固定阶 $j$ 下，
$$
          |P_X^{(j)}(x)|\le C_{\delta_0,j}|x|^{-1-j}
               \qquad (|\arg x|\le\pi/2-\delta_0).                 \tag{2}
$$
这里只称正轴密度可延拓至右半面。具体对固定 $\theta_0\in(0,\pi/2)$ 及 $|\arg x|<\theta_0$ 取
$$
        P_X(x)=-\frac1{2\pi}\sum_{\pm}
         \int_0^{e^{\pm i\theta_0}\infty}
                         e^{\pm iqx} e_X(q)\,dq .
$$
先在实 $x>0$ 原频率乘 $e^{-\epsilon |q|}$ 后转动两段，近零圆弧直接消去。沿两射线去阻尼并作复参数积分，各阶估计由指数衰减，分布极限与 (1) 相符。各角域由唯一性衔接。

最后对固定 $g_0\in\mathcal S$、$g_0(0)=1$，任意 $0<a<b$ 有
$$
 \left|P_X\big(g_0(x/b)-g_0(x/a)\big)\right|\le C_{g_0},\qquad
 \int\left|P_X\big(g_0(x/b)-g_0(x/a)\big)\right|dm(X)\le C_{m,g_0}.    \tag{3}
$$
确实两份 Fourier 权各自的一次范数不随端点变。取 $g_0$ 为近零平台，可改用 $\mathbf1_{a<|x|<b}$，只付两端固定倍率环的总变差。此式给任意长的有号尺度和上盖，未给同区间总变差的统一上盖。
## 同一密度的质量读数

不要求逆质量迹在小质量带有下界。对 $x>0$ 有逐切线式
$$
           \boxed{\quad P_X(x)=\tfrac14 c_X\!\left(
                          \Lambda^2 J_t[M^3 e^{-Mx}]\right).\quad}    \tag{4}
$$
特别右侧是有定义的长度配对。对每个 $x>0$，在 $m$ 上属于 $L^1$，且积分为零。

确实由 $e_X(q)=1+q^2 c_X(\Lambda^2 Z_q)/2$，对支在 $x>0$ 的光滑紧窗 $g$ 先写
$$
       P_X(g)=-\tfrac12 c_X\left(
                  \Lambda^2 \int \widehat g(q)\,q^2 Z_q\,dq\right).
$$
按长度二幂片，积分前 $|q|^2\Lambda^2Z_q$ 的各片普通范数乘 $\sqrt l$ 后之和至多常数，故可逐片运算。$Z$ 常项消失，因为 $g''(0)=0$。$J_w$ 行由反射消失，可先对取样前的波投正字符。$J_t$ 行作 Fourier 反演，用
$$
             \frac{q^2 M^2}{M^2+q^2}
                       =M^2-\frac{M^4}{M^2+q^2} .
$$
常项离零消失，余下的核为 $-M^3 e^{-M|x|}/2$。可先对直接可积的 $q^2 v_q$ 用普通质量演算，逐 $M$ 作此代数，再读长度。

令 $g$ 为趋于 $x$ 的光滑近似单位。上式右端质量波在 $M$ 的普通二次范数中收敛。在 $l\ge1$ 上，该族波 $J_t[M^3 e^{-Mx'}]$ 的 $\Lambda>l$ 衰减为 $C_x l^{-7/2}$，$x'$ 取 $x$ 的紧邻域。具体余弦变换的核是常数乘 $\Re(x'-i\lambda)^{-4}$，在正半轴积分为零。按 08 [三半阶核 (5)](../../20261211-ising-c4-08-even-spectrum/tail.md) 换原像，其在 $\lambda\ge l$ 上的 $L^1$ 范数至多 $C_x l^{-3}$、总变差及端值至多 $C_x l^{-4}$。仿[回归稿 (4)](balance.md)，三半阶支撑比较给质量侧 $C_x l^{-3}\min(1,(lM)^{-1})$ 的尾输入变换上盖，故得所述衰减。乘 $\Lambda^2$ 再配 $c$ 之后对数带费用 $C_x/l$ 可和，小端直接用普通向量。由此可送近似单位到点上，得 (4)。

最后 $P_{\sigma_{\log a}X}(x)=a P_X(ax)$，由 (1) 的 Fourier 式。故 $\int |P_X(x)|dm(X)$ 等于 $x^{-1}$ 乘一常数，该常数有限由 (1) 第一行。带号积分也有此形且在任一正紧段上为零，遂处处为零。

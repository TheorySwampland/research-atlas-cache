# 用单份原格的正窗得到严格凸性

在[题定临界模型](../../../problem.md)上，用一个稳定半群给[平均绝对磁化](absolute.md)选窗。下文的斜率和曲率直接作用于原始平均绝对磁化，不取对数，不取副本。方差仅用于证明估计。与[热窗](curvature.md)一样，用一个相对宽度固定的尺度块读取曲率。

## 原格量与结论

记 $L=\sum_{i=1}^3(2I-\tau_{e_i}-\tau_{-e_i})$ 为非负格 Laplace 算子，$\tau_x$ 表示格平移。取半群及尺度
$$
 P_s=e^{-sL},\qquad R=t^2,\qquad
 U_t=(e^{-tL^{1/4}}\sigma)_0,\qquad V_t=M_{t^{-2}}(f),
 \qquad f\in\mathcal P=C_c^\infty(\mathbb R^3)_+\setminus\{0\}.
$$
$U_t$ 是总权一的非负格窗。记
$$
 F_f(t,b)=E|U_t+bV_t|,
 \qquad H_f(t,\lambda)=\int_0^\infty e^{-z} F_f(t,\lambda z)\,dz,
 \qquad A(t)=E|U_t|.                                               \tag{1}
$$
每次只用同一个自旋样本。$(1)$ 的积分也可以直接算。写 $u=U_t,v=\lambda V_t$，当 $uv\ge0$ 时取 $|u|+|v|$，当 $uv<0$ 时取 $|u|-|v|+2|v|e^{-|u/v|}$，再作期望。

**全尺度估计**　存在 $c,C>0$，对每个 $f$ 存在 $\epsilon_f>0$，在 $t\ge2$ 及 $0\le b,\lambda\le\epsilon_f$ 上，$H=F_f(\cdot,b)$ 与 $H=H_f(\cdot,\lambda)$ 都满足
$$
 A(t)\le H(t)\le C A(t),\qquad
 cH(t)\le -t H'_+(t)\le -t H'_-(t)\le C H(t),\qquad
 H''(dt)\ge c H(t)\frac{dt}{t^2}.                                  \tag{2}
$$
最后一式为分布下界，允许有奇异曲率。减小 $c$ 后可从任意大 $t$ 向两侧取单边斜率。

**整块判据**　设 $N_{2j}=6^j,N_{2j+1}=2\cdot 6^j$，用充分晚的 $i$，读
$$
 K_n(H)=H(n-1)-2H(n)+H(n+1),\qquad
 Q_i(H)=\sum_{N_i<n\le N_{i+1}} n K_n(H).
$$
在 (2) 的范围内
$$
 K_n(H)\ge c' H(n)/n^2,\qquad Q_i(H)\asymp H(N_i).                 \tag{3}
$$
每个 $f$ 任选在 $(0,\epsilon_f)$ 内有聚点的子集 $\Lambda_f\subset(0,\epsilon_f)$。则
$$
 \boxed{\quad \mathrm C\quad\Longleftrightarrow\quad
 \lim_{i\to\infty}Q_i(H_f(\cdot,\lambda))/Q_i(A)
 \text{ 对每个 }f\in\mathcal P,\ \lambda\in\Lambda_f\text{ 存在}.\quad}    \tag{4}
$$
这又等价于对每组 $f,\lambda$，除至多一个 $d>0$ 外，$Q_i(H_f)-dQ_i(A)$ 的严格符号最终固定。等价地可把 $Q_i$ 改成其从 $i$ 开始的尾和。只需上、下极限比较，无需估计收敛速度。后文给一个更直接的只含单侧误差的充分条件。

## 稳定半群与可用输入

用 [Aizenman 与 Duminil-Copin 定理 5.6 式 (5.24)](https://arxiv.org/pdf/1912.07973#page=28) 的滑动红外界。记 $p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$，$q(R)=\|M_{1/R}(p)\|_2$。由[高斯求和 (5)](curvature.md#严格下界的格点证明)，在这里改用长度而非热时间，得到
$$
 q(R)^2\asymp R^{-3}\sum_{\|x\|_\infty\le R}E\sigma_0\sigma_x,
 \qquad cD^{-3/2}\le q(DR)/q(R)\le CD^{-1/2}\qquad(R,D\ge1).       \tag{5}
$$
令 $\omega(\xi)=4\sum_i\sin^2(\xi_i/2)$，$\xi\in[-\pi,\pi]^3$。因 $4|\xi|^2/\pi^2\le\omega(\xi)\le|\xi|^2$，且高斯格窗乘子 $\sum_k e^{-R^2|\xi+2\pi k|^2}$ 与 $e^{-R^2|\xi|^2}$ 可比，正的协方差谱给 $\|(P_{R^2}\sigma)_0\|_2\asymp q(R)$。这里用 (5) 吸收固定倍率。

直接作高斯积分，密度 $e^{-1/(4s)}/(2\sqrt\pi s^{3/2})$ 在正轴上的 Laplace 变换为 $e^{-\sqrt x}$。取两个独立且服从此密度的正变量 $a,b$，$a^2 b$ 的律 $\nu$ 有 Laplace 变换 $e^{-x^{1/4}}$，有所有负矩。因此
$$
 U_t=\int (P_{sR^2}\sigma)_0\,\nu(ds),\qquad
 U_t''=L^{1/2}U_t,                                                 \tag{6}
$$
右式把 $U_t$ 当作以所有格平移为坐标的随机函数。$P_s$ 是概率核，第一式证明 $U_t$ 有非负总权一的系数。第二式在平移表示的 $L^2$ 上由谱定理成立。

由 (5) 得 $\|(P_{sR^2}\sigma)_0\|_2\le C(1+s^{-3/4})q(R)$，小于一的热时间可用 $q(R)\gtrsim R^{-3/2}$。下界用 $e^{-x^{1/4}}\ge c e^{-x}$ 比较 Fourier 乘子。由此 $\|U_t\|_2\asymp q(R)$，再由[Wick 上盖及绝对矩比较 (3)](absolute.md#格点输入与紧性) 得 $A(t)\asymp q(R)$，无限正窗按截断取极限。类似地，
$$
 \sum_{k=0}^2 t^k\big(\|U_t^{(k)}\|_2+\|V_t^{(k)}\|_2\big)
   +R\|L^{1/2}V_t\|_2 \le C_f q(R).                               \tag{7}
$$
对 $U_t$ 用 $x^ke^{-x}\le C_k e^{-x/2}$。对 $V_t$ 用铺盒估计，因为求尺度导数后仍是 Schwartz 窗，且 $\|L^{1/2}V_t\|_2^2=\sum_i\|\tau_{e_i}V_t-V_t\|_2^2$，每个窗差的半范数损失 $O_f(R^{-1})$。

## 符号配对给出的严格余量

令 $Y=U_t+bV_t$，$b\ge0$。由 FKG，$E|Y|\ge A(t)$。符号在零点取零。由 $\sqrt{x}=(2\sqrt\pi)^{-1}\int_0^\infty(1-e^{-sx})s^{-3/2}\,ds$，
$$
 E[(\operatorname{sgn}Y)L^{1/2}Y]
 =\frac1{2\sqrt\pi}\int_0^\infty
 \left(E|Y|-E[(\operatorname{sgn}Y)P_sY]\right)\frac{ds}{s^{3/2}}.   \tag{8}
$$
$L$ 有界，零端可积。每一括号非负，因为 $E|P_sY|\le E|Y|$。取固定足够大 $K$，在 $K R^2\le s\le 2K R^2$，概率核收缩与 (5) 给
$$
 E|P_s U_t|\le \|(P_s\sigma)_0\|_2\le C K^{-1/4}q(R)\le A(t)/2.
$$
同段上 $E|P_s V_t|\le C_f q(R)$。只保留这一段，用 (6)、(7) 得
$$
 E[(\operatorname{sgn}Y)Y'']
 =
 E[(\operatorname{sgn}Y)L^{1/2}Y]
 + b E[(\operatorname{sgn}Y)(V_t''-L^{1/2}V_t)]
 \ge (c_1-C_f b)\,q(R)/t^2,\qquad c_1>0.                          \tag{9}
$$
这一步保留了扩散至更大固定倍率时绝对磁化的严格损失。

$\partial_t^2 E|Y|\ge E[(\operatorname{sgn}Y)Y'']$ 成立于分布意义。可先用 $\sqrt{Y^2+\delta^2}$，舍去带 $(Y')^2$ 的正项，再由 (7) 去正则化。也可用支撑直线直接对二阶差商取极限。(9) 对全部 $b\ge0$ 成立，故按 (1) 积分后右边只需把 $b$ 换成 $\lambda$。缩小 $\epsilon_f$ 后得到 (2) 的曲率下界及 $A\le H\le2A$。因 $H(t)\to0$，凸性给非正斜率，在 $[t,2t]$ 积分曲率下界得严格的斜率量级，反向用 (7)。可在 $t>1$ 先做这些估计以包含 $t=2$。把分布下界在 $[n-1,n+1]$ 以三角权积分即得 (3) 的第一式。

## 曲率尾与稀疏端点

对任意 $H$ 定义
$$
 G_N(H)=H(N)-N[H(N+1)-H(N)].
$$
有 $G_{n-1}-G_n=nK_n$。由 (2) 得 $G_N\asymp H(N)$，故
$$
 G_N(H)=\sum_{n>N} nK_n(H),\qquad
 Q_i(H)=G_{N_i}(H)-G_{N_{i+1}}(H).                                \tag{10}
$$
(3) 的第二式，上界来自 $G_{N_i}$，下界由第一式和 (5) 在 $[N_i,2N_i]$ 上求和。若 (4) 的块比有极限，由非负项加权平均，$G_{N_i}(H_f)/G_{N_i}(A)$ 有相同极限。

为将 $U_t$ 送入普通场切线，令 $p_s(x)=s^{-3/2}p(x/\sqrt s)$。有
$$
 \left\|U_t-\int M_{1/R}(p_s)\,\nu(ds)\right\|_2
       \le C R^{-2}=o(q(R)).                                     \tag{11}
$$
事实上 $a=sR^2\ge1$ 时 $e^{-a\omega(\xi)}$ 与 $\sum_k e^{-a|\xi+2\pi k|^2}$ 的一致误差为 $O(1/a)$，用 $|\omega-|\xi|^2|\le C|\xi|^4$ 及非主项指数上盖。$a<1$ 时误差为 $O(a^{-3/2})$。按 $\nu$ 积分并用原谱总质量一即得。$\|M_{1/R}(p_s)\|_2/q(R)\le C(1+s^{-3/2})$，由 (5) 及格窗绝对和。于是对任一以共同正窗作单位的子列极限 $X$，$U_t$ 在该单位下与全部固定正窗联合趋于 $U_X=\int X(p_s)\nu(ds)$。此处先截紧 $s$ 区间作有限和逼近，用 Schwartz 半范数一致控制，再由负矩去掉截断。

若 C 成立，(11) 与一致可积性给出 $H_f/A$ 的极限。共同场单位的倍率比为幂律，于是每个 $H=H_f,A$ 都满足 $H(Dt)/H(t)\to D^{-2\Delta}$，其中 $\Delta>0$ 见[绝对磁化稿](absolute.md#只用红外界得到稀疏副本)。用凸性夹在固定倍率的割线之间，令倍率趋一，得到 $G_N(H)/H(N)\to 1+2\Delta$。交替两倍率均严格大于一，故由 (10) 得块比也收敛到同一极限。

## 由端点恢复全部场律

反向设每个 $f$ 及 $\lambda\in\Lambda_f$ 的曲率尾比收敛。首先这一结论对所有 $\lambda>0$ 成立。用
$$
 H_f(t,\lambda)=\lambda^{-1}\int_0^\infty e^{-b/\lambda}F_f(t,b)\,db
$$
延拓到 $\Re\lambda>0$。$G_N(F_f(\cdot,b))$ 的绝对值由 (5)、(7) 上盖为 $C_f(1+b)q(N^2)$。因此 $G_N(H_f)/G_N(A)$ 是局部一致有界的全纯族，正则族抽取及恒等定理给出延拓。

令 $f_s(x)=e^{-6s} f(e^{-2s}x)$，$M_{N^{-2}}(f_s)=V_{Ne^s}$，写 $u_N=\log(1+1/N)$。在 $N=N_i$ 内沿任意两条子列取以固定 $g\in\mathcal P$ 的绝对一阶矩为单位的场极限 $X,Y$。按 (2)、(5) 的可比性，再抽取 $A_{N^{-2}}(g)/G_N(A)\to c_X,c_Y\in(0,\infty)$，记 $A_a(g)=E|M_a(g)|$。沿第一列令
$$
 v_N(s)=\frac{H_{f_s}(N,\lambda)}{\lambda G_N(A)},\qquad
 v_X(s)=c_X\int_0^\infty e^{-z}E|U_X/\lambda+zX(f_s)|\,dz.
$$
由 (11) 及 (7)，$v_N\to v_X$ 在任意紧 $s$ 区间上一致成立。另一方面
$$
 \frac{G_N(H_{f_s}(\cdot,\lambda))}{\lambda G_N(A)}
  =v_N(s)-N[v_N(s+u_N)-v_N(s)]+O(\lambda^{-1}).                    \tag{12}
$$
因为移动 $f$ 之后 $V$ 的两项完全相同，只需用 $N E|U_{N+1}-U_N|\le C q(N^2)$ 控制基窗误差。这里 (12) 在固定 $\lambda>0$ 时对紧 $s$ 区间一致有界，用 (7) 即可。

对 (12) 用光滑紧支 $s$ 测试积分。由假定和解析延拓，左边沿两列的极限相同。右边差商移到测试上，$N u_N\to1$。再令 $\lambda\to\infty$，由 $\int e^{-z}z\,dz=1$，得到
$$
 (1-\partial_s)\big[c_X E|X(f_s)|-c_Y E|Y(f_s)|\big]=0 .
$$
括号必须为常数倍 $e^s$，但 (5) 在 $s\ge0$ 给两项各为 $O_f(e^{-s})$。所以括号恒为零。取 $f=g,s=0$ 得 $c_X=c_Y$。这就对所有正窗恢复了相同的绝对一阶矩。

(5) 还给 $E|X(f_s)|^2+E|Y(f_s)|^2\le C_f e^{-2s}$，$s\ge0$。取 $s=(\log L)/2$，这正足够做[稀疏副本与 FKG 恢复](absolute.md#只用红外界得到稀疏副本)。所以 $N_i$ 列上所有子列场同律。任意固定倍率 $b>0$ 把格宽 $N$ 送到 $bN$，在极限上把 $X$ 送到 $f\mapsto X(f_{\log b})/E|X(g_{\log b})|$，连续成群。因相邻宽度之比交替为 $2,3$，两倍率都固定该律，稠密性迫使每个倍率都固定。又 $N_{i+1}/N_i\le3$，抽倍率极限即填满全部热时间，得到 C。

## 单侧的局部比较

还有一个充分条件，不需取稀疏端点。置 $H=H_f(\cdot,\lambda)$，$d_n=K_n(H)/H(n)-K_n(A)/A(n)$。对每组 $f,\lambda$，若能证
$$
 \sum_{n\ge3} n(d_n)_+<\infty\qquad\text{或}\qquad
 \sum_{n\ge3} n(-d_n)_+<\infty,                                   \tag{13}
$$
则有 C。证明用 $J_n=A(n)H(n+1)-H(n)A(n+1)$，它趋零，且
$$
 J_n-J_{n-1}=A(n)H(n)d_n,\qquad
 H(n+1)/A(n+1)-H(n)/A(n)=J_n/[A(n)A(n+1)] .
$$
因 $A$ 递减、$H\asymp A$，有
$$
 \sum_{n\ge3}\frac{(-J_n)_+}{A(n)A(n+1)}
 \le\sum_{k\ge4} A(k)H(k)(d_k)_+\sum_{3\le n<k}\frac1{A(n)A(n+1)}
 \le C\sum_{k\ge4} k(d_k)_+ .
$$
反号同理。有界序列 $H(n)/A(n)$ 的一侧变差有限即收敛。由 (2) 插值得全部实热时间的收敛。再由 (11) 和 $\lambda$ 的解析延拓，令 $\lambda\to\infty$ 得全部 $A_a(f)/A_a(g)$ 的极限，接[绝对磁化判据 (1)](absolute.md) 即得 C。

(2) 无条件给每个 $[N,2N]$ 的 $\sum n|d_n|\le C$，尚缺沿全部二倍块对某一侧的可和性。(9) 中的严格正项单独用于两窗时都存在，不能据此给 $d_n$ 定号。[镜面比较](curvature-mirror.md)进一步在坐标对称的正窗族中去掉了指数平均及小参数限制。

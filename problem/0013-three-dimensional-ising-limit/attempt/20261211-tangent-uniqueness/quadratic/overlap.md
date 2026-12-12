# 正源四阶累积量与双副本重叠的二次对偶

取三维最近邻精确临界零场自由态。使用[全尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)、[原格统一泡界](../higher/bootstrap.md)和[定端换源](../paper/pointwise.tex)。对 $x\in\mathbb Z^3$ 记 $|x|=\|x\|_\infty$，$Q_s(x)=x+[-s,s]^3$ 只取格点。写
$$
 G(x,y)=E\sigma_x\sigma_y,\quad q(s)=G(0,\lfloor s\rfloor e_1),\quad
 \chi_s=\sum_{Q_s(0)}G(0,x),\quad J_s=s^3q(s)^2,\quad
 B_s=\sum_{Q_s(0)} G(0,x)^2 .
$$
矩阵 $\mathcal B(x,y)=G(x,y)^2$ 与标量 $B_s$ 分开记。$\sigma,\tau$ 是两个独立的原格副本，$\sigma(f)=\sum_x f(x)\sigma_x$。对任意有限支撑非负权 $f$ 令 $p_f=(Gf)^2$，平方逐点进行。以 $\mathcal D_s$ 记按 $s\mathbb Z^3$ 平移 $[0,s)^3$ 得到的格点分块，$f(Q)=\sum_{x\in Q}f(x)$。

**结论。** 常数与权的支撑、尺度数、各尺度相对质量都无关，且
$$
 \boxed{
 -\kappa_4(\sigma(f))\asymp
 \langle p_f,\mathcal B^{-1}p_f\rangle
 \asymp T(f):=\sum_{s=2^j,\ j\ge0} q(s)^2
                             \sum_{Q\in\mathcal D_s}f(Q)^4 .}        \tag{1}
$$
这里 $\mathcal B^{-1}$ 取全格逆乘子。中项正好是 $\sigma(f)\tau(f)$ 在 $\{\sigma_x\tau_x\}$ 的闭线性张成上的正交投影的方差。因此[等温线稿](../field/crossover.md)的 (6) 沿充分大的自由盒成立，并有反向比较。此处已调用全尺度泡界，不能回头作为该界的证明。[有限图猜测](reduction.md)要求系数精确为 $2$ 的上界、允许任意带号二次型和任意图，仍然开放。

## 从四点几何到立方块和

由上述输入，对 $1\le s\le t$ 有某个 $\eta>0$ 使
$$
 \chi_s\asymp s^3 q(s),\quad B_s\asymp J_s,\qquad
 J_s/J_t\lesssim (s/t)^\eta,\quad J_t/J_s\lesssim t/s,\quad
 q(t)/q(s)\lesssim s/t .                                          \tag{2}
$$
一切格点对有 $G(x,y)\asymp q(1\vee |x-y|)$。取四个带标签的点，可有重合。令 $d$ 为四点直径与一的较大者，$a$ 为四个三点组中最小直径与一的较大者。记 $U=-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})$。有
$$
 U\asymp q(d)q(a)\asymp \min_{ij|kl}G(x_i,x_j)G(x_k,x_l).          \tag{3}
$$
为得上界，换源给 $U$ 至多是最小乘积的两倍。先取一对最远点，其余两点若相距至少 $a/4$，直接使用这组配对。否则，若 $a>1$，余下两点到两枚最远点的四条交叉距离都至少为 $3a/4$，因为每组三点的直径至少为 $a$。交叉配对中总有一条腿长至少 $3d/8$。若 $a=1$，最远点配对本身已足够。

若 $d\le 32a$，下界由[定端四点引理](../paper/pointwise.tex)直接得到。若 $d>32a$，以达到最小直径的三点之一 $o$ 为心，在该引理的共同访问式中取 $E=Q_{4a}(o)\setminus Q_{3a}(o)$。三条近腿均与 $q(a)$ 可比，远腿与 $q(d)$ 可比。于是用该稿的二访上界，
$$
 a^3q(a)^3q(d)\lesssim
       \sqrt{U}\big[a^3 q(a)^3 q(d) B_{8a}\big]^{1/2}.
$$
由 (2) 得到 (3)。只需在有限自由盒中应用换源与二访不等式，再对所剩有限个二点和四点取自由极限。

写 $T_s=q(s)^2\sum_{Q\in\mathcal D_s}f(Q)^4$。对每个四元组，$T$ 中它的系数至多 $\sum_{s\ge d}q(s)^2\lesssim q(d)^2$，这里及下文尺度求和均取二幂。由 (3) 得 $T\lesssim -\kappa_4$。

反向按 $a,d$ 向上取二幂 $s,t$。记 $Q^*$ 为 $Q$ 加上同级与它共面、共棱或共角的邻块，$P_t(Q)$ 是包含 $Q$ 的 $t$ 级块。三枚近点在某个 $Q^*$ 中，第四枚落在 $P_t(Q)^*$ 中。事实上可令 $Q$ 包含近点组中指定的一点。故按 (3) 求和，只需控制
$$
 q(s)q(t)\sum_{P\in\mathcal D_t} f(P^*)
                          \sum_{Q\in\mathcal D_s:\ Q\subset P} f(Q^*)^3 .
$$
有 $\sum_{Q\subset P} f(Q^*)\le 27 f(P^*)$。内和用 $\sum u_i^3\le(\sum u_i^4)^{2/3}(\sum u_i)^{1/3}$，外和再用 Hölder。因扩大块的四次和至多是原四次和的固定倍数，上式至多
$$
 C\big(q(t)/q(s)\big)^{1/3} T_s^{2/3}T_t^{1/3}.
$$
由 (2) 对 $s\le t$ 求和即得 $-\kappa_4\lesssim T$。此处用到了 $f\ge0$，尤其容许三枚标签形成远小于第四枚距离的紧团。

## 原格重叠的频谱和对偶

在 $\mathbb T^3=[-\pi,\pi]^3$ 用归一 Haar 测度，写 $g$ 为 $G$ 的谱密度，$b=g*g$ 为 $\mathcal B$ 的谱密度。对 $k\ne0$ 置 $r=1\vee|k|^{-1}$。有
$$
     g(k)\asymp\chi_r,\qquad b(k)\asymp J_r                     \tag{4}
$$
几乎处处成立。第一式见[全尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)。第二式下界在 $k$ 小时取 $|p|\asymp |k|$、$|p-k|\asymp |k|$ 的一块积分，体积 $\asymp r^{-3}$。上界在 $|p|\le |k|/2$ 用 $g(p)\lesssim \chi_r (|k|/|p|)^2$、$g(k-p)\lesssim\chi_r$；靠近 $k$ 的另一块同理。其余区域的二幂壳 $|p|\asymp|k-p|\asymp 1/s$ 贡献至多 $C J_s$，用 (2) 求和。远离零频用相同估计和 $g\gtrsim1$。这证明 (4)。

由 $q(t)\lesssim1/t$，有限源有 $p_f\in\ell^2$。重叠 $\sigma_x\tau_x$ 的协方差为 $\mathcal B$，与 $\sigma(f)\tau(f)$ 的互协方差为 $p_f(x)$。故投影方差为
$$
 \mathcal E(p_f)
  :=\sup_{u\ {\rm finite}}\big(2\langle p_f,u\rangle-\langle u,\mathcal B u\rangle\big)
  =\int_{\mathbb T^3}|\widehat{p_f}(k)|^2/b(k)\,dk .
$$
这里上确界取实有限支撑权，最后一步用三角多项式在 $L^2(b\,dk)$ 中稠密。由 (4)，$1/b$ 有界。若需[等温线稿 (6)](../field/crossover.md)的有限盒读法，固定 $f$ 后取自由耗尽，依该稿逆矩阵强收敛论证，中项与四阶累积量分别趋于 (1) 的两端。

对 $p\in\ell^2$，记 $A_s p$ 是以当前格点为心、半径 $s$ 的盒平均。由 (2)、(4) 和 Parseval，
$$
 \begin{aligned}
 \sum_s J_s^{-1}\|A_s p\|_2^2 &\lesssim \mathcal E(p),\\
 \mathcal E(p)&\lesssim
 \sum_s J_s^{-1}|Q_s(0)|^{-1}\sum_{h\in Q_s(0)}
                                \|p(\cdot+h)-p\|_2^2.                \tag{5}
 \end{aligned}
$$
确实盒平均乘子的模至多 $C\min(1,(s|k|)^{-1})$，在 $s\le r$ 用 $J_r/J_s\lesssim r/s$，在 $s\ge r$ 用 $J_r/J_s\lesssim(r/s)^\eta$。第二式只取 $s$ 为充分大固定倍 $r$ 附近的一层，平均差平方的乘子等于二减两倍盒平均乘子，因而有正下界。

若 $x\in Q\in\mathcal D_s$，则 $A_s p_f(x)\gtrsim q(s)^2 f(Q)^2$，因为所平均的盒包含整个 $Q$，且在 $Q$ 内 $Gf\gtrsim q(s)f(Q)$。由 (5) 首式，
$$
 \mathcal E(p_f)\gtrsim \sum_s \frac{s^3q(s)^4}{J_s}\sum_{Q\in\mathcal D_s} f(Q)^4
                     =T(f).
$$

## 乘积的差分上界

先说明用到的相对梯度界
$$
 |G(0,x+e)-G(0,x)|\lesssim q(|x|)/|x|\qquad (|x|\ge4)              \tag{6}
$$
对每个单位向量 $e$ 成立。取符号坐标使 $x_1=|x|$，$x_2,x_3\ge0$。对 $v=e_1,e_1+e_2,e_1+e_3$ 各取 $h_v(n)=G(0,nv)$。反射面 $v\cdot z=0,-|v|_2^2/2$ 的正性给 $h_v(i+j)$ 和移位一格的 Hankel 矩阵非负。对 $v=e_1$，第二张面是键面 $z_1=-1/2$，跨面 Boltzmann 权是翻号对称的正定二阶矩阵的张量积。对两个对角方向，反射 $jv$ 到 $-(j+1)v$ 用的是整点面 $v\cdot z=-1$。如[谱引理](../../20261211-critical-magnetic-path/paper/scale.tex)中的矩方法，由有界性 $h_v(n)=\int_{[0,1]}t^n\,d\mu_v(t)$。故
$$
 h_v(n+2)-2h_v(n+1)+h_v(n)\le C n^{-2} h_v(\lfloor n/2\rfloor).
$$
取整数 $p=\lfloor v\cdot x/2\rfloor$，在反射面 $v\cdot z=p$ 上对近侧原点的镜像、自旋差 $\sigma_{x+v}-\sigma_x$ 用反射 Cauchy–Schwarz。令 $d=2p/|v|_2^2$、$n=2(v\cdot x-p)/|v|_2^2$，得
$$
 |G(0,x+v)-G(0,x)|^2\le
 h_v(d)\big[h_v(n+2)-2h_v(n+1)+h_v(n)\big].
$$
$d,n$ 都是与 $|x|$ 可比的整数。因 $h_v$ 与 $q$ 同阶，得三个方向的差分界。横向正步拆成对角正步和轴向负步，负步由平移还原到正步。若移位后某个横坐标等于 $-1$，仍有 $v\cdot x\asymp |x|$，计算不变。故 (6) 成立。

在格上将 $G(0,\cdot)$ 作非负 Lipschitz 二幂分解 $G=\sum_s g_s$。具体可取非增光滑函数 $\phi$ 在 $[0,1]$ 上等于一、在 $[2,\infty)$ 等于零，首层用 $\phi(|x|)G(0,x)$，以后用 $(\phi(|x|/s)-\phi(2|x|/s))G(0,x)$。置 $F_s=g_s*f$、$M_s(x)=q(s)f(Q_{4s}(x))$。则
$$
 |F_s|\lesssim M_s,\qquad |F_s(x+h)-F_s(x)|\lesssim (|h|/s) M_s(x)
                                      \quad (|h|\le s)
$$
由 (6) 及截断函数的梯度得出。于是当 $s\le t$ 时，对任意 $h$ 有
$$
 \|(F_s F_t)(\cdot+h)-F_s F_t\|_2
          \lesssim \min(1,|h|/s)\|M_s M_t\|_2.                      \tag{7}
$$
短移位用乘积差分并把 $x+h$ 处的盒也包含于 $Q_{4s}(x),Q_{4t}(x)$，长移位直接用三角不等式。

用 $Q^\#$ 表示含固定批邻块的扩大，取足以包含上述半径 $4s$ 的盒。则
$$
 \begin{aligned}
 \|M_s M_t\|_2^2
 &\lesssim s^3 q(s)^2 q(t)^2
       \sum_{P\in\mathcal D_t} f(P^\#)^2
              \sum_{Q\in\mathcal D_s:\ Q\subset P} f(Q^\#)^2\\
 &\lesssim J_s \big(q(t)/q(s)\big)^{2/3} T_s^{1/3}T_t^{2/3}.        \tag{8}
 \end{aligned}
$$
第二步对内和用 $\sum u_i^2\le(\sum u_i^4)^{1/3}(\sum u_i)^{2/3}$，再对外和用 Hölder。扩大倍数固定，$\sum_{Q\subset P} f(Q^\#)\le C f(P^\#)$，四次和仍至多扩大固定倍。

将 $p_f=\sum_{s,t}F_s F_t$ 代入 (5) 第二式，对任一位移尺度 $\ell$，(7)–(8) 给
$$
 J_\ell^{-1/2}
 \sup_{|h|\le\ell}\|p_f(\cdot+h)-p_f\|_2
 \lesssim
 \sum_{s\le t}
 \min(1,\ell/s)\sqrt{J_s/J_\ell}\,(s/t)^{1/3}T_s^{1/6}T_t^{1/3}.
$$
由 (2)，$\min(1,\ell/s)\sqrt{J_s/J_\ell}\lesssim 2^{-c|\log_2(s/\ell)|}$。对右边用带此几何权和 $(s/t)^{1/3}$ 的 Cauchy–Schwarz，平方后再对 $\ell$ 求和，余下
$$
 \mathcal E(p_f)\lesssim\sum_{s\le t}(s/t)^{1/3}T_s^{1/3}T_t^{2/3}
                      \lesssim T(f).
$$
各步可先截断分解，最后由 $0\le\sum_{s\le S}F_s\le Gf\in\ell^4$ 取极限。至此证明 (1)。

## 任意粗格源的倍率比较

对二幂 $a\ge1$ 定义保总质量的格胞放大
$$
 D_a f(x)=a^{-3}f(\lfloor x/a\rfloor).
$$
取整逐坐标进行。每个 $s$ 级块放大后恰为一个 $as$ 级块，因而
$$
 T(D_a f)=
 \sum_{s\ge1}\frac{q(as)^2}{q(s)^2}\,T_s(f)
 +\sum_{u<a}(u/a)^9 q(u)^2\sum_x f(x)^4 .                         \tag{9}
$$
第二项来自单枚原格胞内部，按 (2) 至多是第一项 $s=1$ 部分的固定倍。记 $\mathcal U(f)=-\kappa_4(\sigma(f))$ 或 $\mathcal U(f)=\mathcal E(p_f)$。对 $a,b\ge1$ 为二幂，
$$
 \frac{\mathcal U(D_a f)}{\mathcal U(D_b f)}
 \asymp\frac{\sum_s q(as)^2\sum_{Q\in\mathcal D_s} f(Q)^4}
              {\sum_s q(bs)^2\sum_{Q\in\mathcal D_s} f(Q)^4}
                   \qquad (f\ne0).                               \tag{10}
$$
特别地，其在全部有限支撑非负源上的上、下确界分别与
$\sup_{s\ge1} (q(as)/q(bs))^2$、$\inf_{s\ge1}(q(as)/q(bs))^2$ 可比，比较常数对两倍率一致。的确，把 $f$ 取成边长 $s$ 的单个二幂格块上的均匀概率，在 (9) 中 $t\ge s$ 的 $t$ 级块四次和为一，$t\le s$ 时为 $(t/s)^9$。由 (2) 两端几何可和，故 $\mathcal U(D_a f)\asymp q(as)^2$，对 $b$ 亦然。固定倍径比较允许上、下确界中 $s$ 取全体实数。

式 (9) 给出了每一级的准确变换，(10) 仍有固定乘法误差。若要乘法误差趋零，可改用[分处两站的投影](projection.md)，其不同动量带有正且可加的共同首项。

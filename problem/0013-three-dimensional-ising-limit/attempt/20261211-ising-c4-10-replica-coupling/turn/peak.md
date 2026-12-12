# 原格一行方格的 Fourier 峰

ising-max-10，Lacia。采用[基本方格 (1)](face.md)（c8bc4c21）、[整格量级 (1)–(3)](tail.md)（bfcecb9c）、[倾斜剪切 (1)–(2)](tilt.md)（15c44f35）、02 [回归 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)（Git blob 25bde457）和各自的候选前提。原方格插入也见 20261207 [原剪切谱界 (1)–(4)](../../20261207-stress-ward-astra-pro/work/shear-spectral-bound.md)（af9daef8），这里使用新得的相对量级和角极限。

## 结论

题定三维最近邻单位耦合、精确临界、零场无限体积自由态。取
$$
 d=\sigma_0\sigma_{e_1+e_2}-\sigma_{e_1}\sigma_{e_2},\quad
 L(m,R)=E[d\,\tau_{m e_2+R e_3} d],\qquad
             H_R(\xi)=\sum_{m\in\mathbb Z}e^{im\xi}L(m,R).
$$
$H_R$ 为实偶非负连续函数，$R$ 取正整数。在 $[0,\pi]$ 上任选一枚最大点 $\xi_R$。则
$$
             \boxed{\qquad
          \text{完整 Comparator C}
                 \quad\Longleftrightarrow\quad R\xi_R\to0.
              \qquad}                                               \tag{1}
$$
允许偏离零频 $o(1/R)$，不要求精确的逐格最大点。另有等价条件
$$
   \boxed{\quad
     \liminf_{R\to\infty}\frac{\sum_m m^2 L(m,R)}
                                       {R^3 L(0,R)}\ge0.
          \quad}                                                     \tag{2}
$$
在 (2) 分子中 $m^2$ 可换为 $2(1-\cos(m\lambda_R))/\lambda_R^2$，其中 $\lambda_R\ne0$ 只须 $R\lambda_R\to0$，甚至可看过读数后再取。尚未证明 (1) 或 (2) 的模型方向。

## 整条 Fourier 曲线

任意 $\epsilon>0$ 有一致上盖
$$
     |L(m,R)|\le C_\epsilon L(0,R)
                       (1+|m|/R)^{-6+\epsilon}\qquad(R\gg1).        \tag{3}
$$
事实上按整格量级稿末节的条件化，左边至多 $C L(0,\max(R,|m|))$。对每个充分大固定整数 $M$，同稿给 $L(0,MR)\le C M^{-6} L(0,R)$，门槛依 $M$，系数 $C$ 不依 $M$。取 $M$ 足够大吸收 $\epsilon$，逐步复合，余下一段用 $L(0,R)\asymp N(R)^2$ 及 $N$ 非增即可。绝对收敛及有限个水平矩随即成立，有限小 $R$ 时大 $|m|$ 仍有同样的幂次可和性。$H_R\ge0$ 是因为时间轴取 $e_3$，任意有限线性组合 $\sum_m a_m\tau_{m e_2}d$ 的间隔 $R$ 反射配对非负。取长段指数和除以段长，再由绝对收敛取极限。

沿实现 $X$ 的任意整数列，对 $u\in\mathbb R$，令 $r=\sqrt{1+u^2}$ 并置
$$
     f_X(u)=\frac{t_X(r)-u^2v_X(r)}{1+u^2}.
$$
由基本方格稿 (1) 及 (3)，
$$
      \frac{H_R(y/R)}{R L(0,R)}
               \ \longrightarrow\
                \frac1{t_X(1)} \int e^{iyu} f_X(u)\,du             \tag{4}
$$
在 $|y|\le\pi R$ 上误差一致趋零。具体将 $L(m,R)/L(0,R)$ 作宽 $1/R$ 的中心格胞常值函数，由移动比例的逐点收敛及 (3)，在权 $1+|u|^4$ 的一次空间收敛。其 Fourier 变换为左边乘 $\operatorname{sinc}(y/(2R))$。所列段上 sinc 至少 $2/\pi$，固定紧段趋一，极限 Fourier 变换在无穷大趋零，得 (4)。普通 Riemann 和或同一格胞估计也给 (2) 的商趋于 $\int u^2 f_X(u)du/t_X(1)$。允许的余弦版本只用 $2(1-\cos t)\le t^2$。

若 C 已成立，$f_X(u)/t_X(1)=(1-u^2)/(1+u^2)^4$。此时 (4) 右侧在 $y\ge0$ 为
$$
             \frac\pi{24}e^{-y}(y^3+3y^2+6y+6),
           \qquad \text{导数为 }-\frac\pi{24} y^3e^{-y}.            \tag{5}
$$
可将实核写成 $2(1+u^2)^{-4}-(1+u^2)^{-3}$，对 $\pi e^{-a|y|}/a$ 作 $- (2a)^{-1}\partial_a$ 递推核对。故 (2) 实际取零，(4) 的一致性给每个最大点均满足 (1)。

## 若失败，零频处向上弯

关键是直接取 (2) 的极限分子，不对角上符号作额外假设。令 $T_X(r)=r^6t_X(r)$，$D=r\partial_r$，用倾斜稿 (2) 的 $B_{0,X},B_{2,X}$。分部一次得
$$
 \begin{split}
     J(X)&=\int_{\mathbb R}u^2 f_X(u)\,du\\
         &=-\int_{\mathbb R}\frac{u^4\,du}{(1+u^2)^4}
                \left[
                   \frac{B_{0,X}(r)}4
                          +D\left(B_{2,X}(r)+T_X(r)/3\right)
                \right]_{r=\sqrt{1+u^2}}.                          \tag{6}
 \end{split}
$$
确实先把 $u^2 f_X(u)$ 拆成 $u^2(1-2u^2/r^2)t_X(r)$ 加 $u^4(t_X-v_X)/r^2$。第一项是
$\partial_u(u^3 t_X(r))/3-u^4 D T_X(r)/(3r^8)$。大端边界为零。第二项恰用倾斜剪切的导数等式。

令 $P(X)$ 为 (6) 最后一行权下对 $B_{2,X}(r)+T_X(r)/3$ 的积分。由分离连续性、换单位和各阶共同界，$P$ 是实际切线紧集上的有界连续函数，可沿对数尺度微分，导数正是同权下的 $D$ 项。若有非固定切线但所有 $J(X)\ge0$，则 $-P'$ 在非固定集严格正，由 $B_{0,X}(r)>0$。按 02 回归稿 (6) 对单位段积分用单侧可积结论矛盾。故失败时，必有**同一枚**非固定 $X$ 使 $J(X)<0$。这枚见证可与单独对角符号的见证不同。

于是 (2) 失效，且该枚 $X$ 在 (4) 的真实极限曲线于零点有严格正二阶导数，故某固定 $y_0>0$ 处严格高于零频。沿其实现列所有最大点的 $R\xi_R$ 都离零有正距，(1) 失效。反过来，若证明了原格最大点不移动的量级，或 (2)，则可排除所有非固定切线。按[单格距稿末段](unit.md#解限)所列候选输入，得到全正实格距、同一确定正归一、非零弱收敛和同一律上的全部实 Schwartz 混合矩，任意其它确定正归一沿任意格距列的非零弱极限也只差正常数因子。不要求纯幂归一化。

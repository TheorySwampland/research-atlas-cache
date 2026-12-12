# 动量分裂的可加熵损失

本页只用[原格尺度与谱紧性](rigidity.md)的 (3)–(5)，不假设二点切线径向。$g$ 为原格二点谱密度，$b=g*g$，卷积用归一测度 $d_*k=(2\pi)^{-3}d^3k$。$|k|$ 取欧氏模。用 $\langle\cdot\rangle_\omega$ 表示 $\mathbb S^2$ 的均匀概率平均。定义原格读数
$$
 \begin{aligned}
 P(t)&=\big\langle\log g(e^{-t}\omega)\big\rangle_\omega,\\
 L(t)&=\left\langle\log\frac{e^{-3t}g(e^{-t}\omega)^2}{b(e^{-t}\omega)}
                                                  \right\rangle_\omega,\qquad t\ge0,\\
 \alpha_T&=\frac{P(T)-P(0)}{T}.
 \end{aligned}
$$
本页把 $t$ 看作格长的对数。对 $3/2<\alpha<3$ 和任一单位向量 $e$ 写
$$
 I_\alpha=\int_{\mathbb R^3}\frac{d^3p}{|p|^\alpha|e-p|^\alpha},
 \qquad \ell(\alpha)=\log\frac{(2\pi)^3}{I_\alpha}.
$$
原格尺度界给 $p_0-O(T^{-1})\le\alpha_T\le2+O(T^{-1})$，其中 $p_0>3/2$ 固定。以下只在 $\alpha_T$ 位于定义域时使用它。

**结论。** 存在一个只依赖二点谱的非负非减函数 $D_*(T)$，使
$$
     D_*(T)=T\ell(\alpha_T)-\int_0^T L(t)\,dt+O(1).                  \tag{1}
$$
若存在**一条** $T_j\to\infty$ 序列使右边的显式差有统一上界，则所有二点切线在方差归一后相同，谱为 $c|k|^{-\alpha}$。特别地，若二点唯一性失败，该显式差必沿全部 $T\to\infty$ 趋于正无穷。所给有界条件是充分条件。下文另有等价于二点唯一且径向的增量条件。

## 正核与相对熵

取紧区间 $J\Subset(3/2,3)$，内部包含 $[p_0,2]$。在 $\mathbb R^3$ 上将 $g$ 延拓为 $\tilde g$，于 $0<|k|\le 3$ 保留原值，于 $|k|>3$ 用 $|k|^{-p_0}$。令 $\tilde b=\tilde g*\tilde g$ 用全空间卷积。$\tilde P$ 以 $\tilde g$ 代入 $P$ 得到，定义在全部实数。$\tilde L$ 用 $\tilde g,\tilde b$ 代入 $L$。有
$$
 \tilde P(t)=P(t)\quad(t\ge0),\qquad
 |\tilde L(t)-L(t)|\lesssim e^{-(2p_0-3)t},\qquad
 |\tilde P(t)-\tilde P(u)|\lesssim1+|t-u| .                          \tag{2}
$$
事实上对 $|k|\le1$，两种卷积在 $|p|\le3/2$ 的部分完全相同。其余区域两个因子都远离奇点，尾部用 $2p_0>3$ 可积，差为 $O(1)$。同时 $b(e^{-t}\omega)\asymp\chi_{e^t}^2 e^{-3t}\gtrsim e^{(2p_0-3)t}$，由[重叠谱界](overlap.md)。最后一式由原格滑动幂界和延拓直接得到。

对 $\omega\in\mathbb S^2$，记 $K_{\alpha,\omega}$ 为密度
$$
              |p|^{-\alpha}|\omega-p|^{-\alpha}/I_\alpha
$$
相对 $d^3p$ 的概率测度。$Q_{t,\omega}$ 为密度正比于
$$
                  \tilde g(e^{-t}p)\tilde g(e^{-t}(\omega-p))
$$
的概率测度。两种律描述一个动量 $\omega$ 分为两条腿 $p,\omega-p$。定义
$$
  D_\alpha(t)=
       \left\langle D_{\rm KL}(K_{\alpha,\omega}\Vert Q_{t,\omega})\right\rangle_\omega .
$$
这里 $D_{\rm KL}(K\Vert Q)=\int\log(dK/dQ)\,dK$。$K_{\alpha,\omega}$ 下 $X=\log|p|$ 的律不依赖 $\omega$，记期望为 $E_\alpha$。$X$ 的二阶矩在 $\alpha\in J$ 上一致有界，来自两端的严格可积幂。求导得
$$
 \ell'(\alpha)=2E_\alpha X,\qquad
 \ell''(\alpha)=-\operatorname{Var}_{K_{\alpha,e}}
                      \big(\log|p|+\log|e-p|\big)<0.               \tag{3}
$$

写 $H_\alpha(t)=\tilde P(t)-\alpha t$。则有准确等式
$$
 D_\alpha(t)=\ell(\alpha)-\tilde L(t)
             +2H_\alpha(t)-2E_\alpha H_\alpha(t-X).                 \tag{4}
$$
直接展开相对熵即可。第二个核的普通 Lebesgue 归一因子为 $(2\pi)^3 e^{3t}\tilde b(e^{-t}\omega)$。在第一个核中两条腿可交换。先均匀抽 $\omega$ 再抽 $p$ 时，条件于 $|p|$，方向 $p/|p|$ 均匀。这只用了参考核的旋转对称性，允许 $\tilde g$ 沿各角度不同。全程各对数积分由 (2) 和 $X$ 的矩控制。

## 单调量

固定 $\alpha$，定义
$$
 \begin{aligned}
 D_\alpha[0,T]&=\int_0^T D_\alpha(t)\,dt,\qquad
 D_*(T)=\min_{\alpha\in J}D_\alpha[0,T],\\
 F_\alpha(T)&=T\ell(\alpha)-\int_0^T\tilde L(t)\,dt
             +2E_\alpha\int_{T-X}^T H_\alpha(t)\,dt .
 \end{aligned}
$$
由 (4) 有 $D_\alpha[0,T]=F_\alpha(T)-F_\alpha(0)$。这一步对固定 $\alpha$ 是逐段精确可加的非负量。取最小值后 $D_*(T)$ 仍非减。最小值存在，因为 (2) 和参考分布的统一幂尾给出对 $\alpha$ 的连续性。

根据 (2)，随机长度的积分与 $X H_\alpha(T)$ 的期望差至多 $C E_\alpha[|X|+X^2]$。因此对所有 $\alpha\in J$ 一致有
$$
 D_\alpha[0,T]=
 T\big[\ell(\alpha)+\ell'(\alpha)(\alpha_T-\alpha)\big]
                         -\int_0^T L(t)\,dt+O(1).                  \tag{5}
$$
严格凹函数的切线在原函数上方，取 $\alpha=\alpha_T$ 时精确相等。由此得 (1)。这一比较也适用于区间 $[a,b]$，以 $(P(b)-P(a))/(b-a)$ 替代 $\alpha_T$，当 $0\le a<b$ 时误差独立于两端。

## 零损失的刚性

若 (1) 的显式差在发散序列上有上界，取极小点 $\alpha_j$ 抽至 $\alpha\in J$。由非负性和 Fatou 得
$$
                          \int_0^\infty D_\alpha(t)\,dt<\infty .    \tag{6}
$$
事实上下面只需 $D_\alpha[T,T+1]\to0$。任取一条产生谱切线 $s$ 的发散序列 $e^{T_n}$。对 $0\le a\le1$，在 $Q_{T_n+a,\omega}$ 中将 $\tilde g(e^{-T_n-a}p)$ 除以 $\chi_{e^{T_n}}$，即几乎处处趋于 $s(e^{-a}p)$。这一比值在 $|p|\le1$ 时介于 $c |p|^{-p_0}$ 与 $C |p|^{-2}$ 之间，$|p|\ge1$ 时介于 $c |p|^{-2}$ 与 $C |p|^{-p_0}$ 之间。这里外侧下界若只使用 $\chi_R\lesssim R^2$，在延拓区也成立，因为 $|p|\gtrsim e^{T_n}$。故两个核的归一因子及对数项均可支配收敛，积分上盖只用 $J$ 上的幂尾与对数矩。

由 $D_\alpha[T_n,T_n+1]\to0$，对几乎每个 $a,\omega$，以 $s(e^{-a}\cdot)$ 生成的动量分裂律恰是 $K_{\alpha,\omega}$。固定一个这样的 $a$，置
$$
               f(p)=\log s(e^{-a}p)+\alpha\log |p| .
$$
则对球面几乎每个 $\omega$，存在常数 $c_\omega$ 使 $f(p)+f(\omega-p)=c_\omega$ 对几乎每个 $p$ 成立。对两个这样的方向作差，得到
$$
          f(y+\omega-\omega')-f(y)=c_\omega-c_{\omega'} .
$$
迭代此恒等式，而 $f$ 在无穷远至多按对数增长，故右边为零。所有这些差向量在半径二的球中稠密。由局部 $L^1$ 平移连续性，$f$ 对一切平移都不变，即几乎处处为常数。于是 $s$ 正比于 $|p|^{-\alpha}$。这对每条切线都成立，参考窗规范固定唯一的比例。

反向，若二点谱切线全部正比于同一个 $|p|^{-\alpha}$，上述支配收敛直接给 $D_\alpha(t)\to0$。所以
$$
 \boxed{\quad
 \text{二点唯一且径向}\quad\Longleftrightarrow\quad
 \exists\alpha\in J,\quad F_\alpha(T+1)-F_\alpha(T)\to0 .
 \quad}                                                            \tag{7}
$$
此处用了二点唯一蕴含齐次性，由归一后的伸缩仍是实际切线立即得到。(7) 右侧只须在正整数 $T$ 上成立。事实上对任意 $T_n\to\infty$，先选 $\lfloor T_n\rfloor$，在这列格长对数上抽至谱收敛，再抽至小数部分收敛。前一极限为同一纯幂，后一次固定倍率伸缩不改变归一结果。没有证明 (6) 或 (7) 右侧在原格上成立。

## 有限损失控制的谱形偏差

固定环带 $A=\{3<|p|<5\}$，记 $f_t(p)=\log\tilde g(e^{-t}p)+\alpha\log|p|$。则
$$
 \min_{c\in\mathbb R}\int_A |f_t(p)-c|^2\,d^3p\le C_J D_\alpha(t).    \tag{8}
$$
事实上在 $1\le |p|,|\omega-p|\le7$ 时两个核的密度都介于一致正的上下界之间。$z-1-\log z$ 在这段比值范围下盖 $(\log z)^2$ 的正倍数。将 $z=dQ/dK$ 代入并利用 $E_K z=1$，可知上述区域上
$$
    e_\omega(p)=f_t(p)+f_t(\omega-p)-c_\omega(t)
$$
的平方积分经球面平均后至多为 $C_JD_\alpha(t)$，常数 $c_\omega(t)$ 来自归一因子。取两个独立均匀方向 $\omega,\omega'$，$v=(\omega-\omega')/2$、$p_\pm=(\omega+\omega')/2\pm x$，其中 $2<|x|<6$。由 $f_t$ 为偶函数，
$$
 [e_\omega(p_-)-e_{\omega'}(p_-)]-[e_\omega(p_+)-e_{\omega'}(p_+)]
              =2[f_t(x+v)-f_t(x-v)] .
$$
所有参数都落在刚才的区域，且 $v$ 在单位球内的密度为 $1/(2\pi |v|)$。故对 $x,v$ 积分，得到
$$
 \int_{\substack{y,z\in A\\ |y-z|<1}}|f_t(y)-f_t(z)|^2\,d^3y\,d^3z
                         \lesssim_J D_\alpha(t).
$$
最后以固定有限个直径小于一的小球覆盖闭环带，取其与 $A$ 的交，重叠图连通。每片内部方差由最后一式控制，相邻两片均值差在两片的正测重叠部上用 Cauchy–Schwarz 控制。有限步连接各片即得 (8)。特别地 (6) 给出环带上偏离同一纯幂的平方误差在对数尺度上可积。

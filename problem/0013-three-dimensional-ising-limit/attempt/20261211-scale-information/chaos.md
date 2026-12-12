# 三次统计量临界强度下的独立白噪声

沿用 [有色报告](color.md) 的原格、$\psi,A_R,\chi_R,C$ 和输入。对 $C=G+sI$ 另用红外谱上界 $0<\widehat C(k)\le c|k|^{-2}$ 几乎处处，见 [二点谱与尺度比较](../20261211-critical-magnetic-path/paper/scale.tex)。记
$$
  \ell_R=A_R^2/R^3\asymp\chi_R,\qquad
  X_R(f)=A_R^{-1}\sum_x f(x/R)\sigma_x,\qquad
  Z_R(f)=A_R^{-1}\sum_x f(x/R)T_{\tau_R,x}(Y).
$$
以下均指全正实半径。$C=G+sI$ 时取原位三次式，无质量格 Green 时取 [两站式 (6)](color.md)。

## 极限

若 $\tau_R^3/\ell_R\to u\in[0,\infty)$，$X_R$ 在选定列上收敛到 $X$，则同列上
$$
        (X_R,Z_R)\ \Longrightarrow\
              (X, X+\sqrt{u\,v_C}\,W),\qquad
        v_C=\sum_{x\in\mathbb Z^3} E H_3(0)H_3(x)>0,                \tag{1}
$$
$W$ 是独立标准白噪声。原位情形 $H_3(x)=-:\eta_x^3:/2$，两站情形取有色稿 (7)。收敛在 $\mathcal S'\times\mathcal S'$ 的场律意义下成立。以下无需假设 $X$ 自相似，也无需两点选择。没有断言 $Z_R$ 包含 $Y$ 对 $X_R$ 提供的全部信息。

由 [误差 (5)、(7)–(8)](color.md)，一、二次项在任一 Schwartz 窗的均方至多 $C_f(\tau_R+\tau_R^2)/\ell_R=o(1)$。三次项与 $X_R$ 已独立，只须证明
$$
        R^{-3/2}\sum_x f(x/R) H_3(x)
                    \ \Longrightarrow\ N(0,v_C\|f\|_2^2).           \tag{2}
$$
每种次数的二阶矩都可用某个共同 Schwartz 半范数平方上盖，因 $R^{-3}\sum_x |f(x/R)|^2$ 有相应上界。结合 $X_R$ 的紧性，这些二阶上盖给场律紧性。具体可用高阶 Hermite 负范数，先以 Hermite 函数的加权 Sobolev 界将半范数换成指标的某个固定幂，再取更高阶的负权使期望平方范数可和，最后在再低一档空间中取紧嵌入。故逐窗 (2) 即够。

## 频谱逼近

用 $d_* k=(2\pi)^{-3}d^3k$，$w=\widehat C$，$a=-1/(2(1-G(e)))$。将 $\eta$ 通过乘子 $\sqrt w$ 作用于格白噪声得到。相对于同一白噪声，$H_3(x)$ 的对称三阶 Wiener 核为
$$
  e^{ix\cdot(k_1+k_2+k_3)}\,B(k_1,k_2,k_3)
                       \prod_{j=1}^3\sqrt{w(k_j)},
 \quad
 B=\begin{cases}
     -1/2,& C=G+sI,\\
     \tfrac a3\sum_j(1-e^{ik_j\cdot e}), & w=1/\lambda .
    \end{cases}                                                     \tag{3}
$$
可在格实 Hilbert 空间中定义该核，再作 Fourier 变换，Wick 正交因子为 $3!$。下面用实偶三角多项式 $p_n$ 替换 $\sqrt w$，并按替换后的实际协方差作 Wick 定心，得到 $H_{3,n}$。要求误差满足
$$
       \operatorname{Var}\sum_x b_x(H_3(x)-H_{3,n}(x))
                       \le\epsilon_n\sum_x |b_x|^2,\quad
                          \epsilon_n\to0                            \tag{4}
$$
对任意有限实权成立。

* 对 $C=G+sI$，用谱的严格幂上盖 $w(k)\lesssim |k|^{-2+\epsilon'}$，由 [尺度谱界](../20261211-critical-magnetic-path/paper/scale.tex) 的 $w(k)\lesssim\chi_{1\vee |k|^{-1}}+s$ 与 [滑动幂界](../20261211-tangent-uniqueness/rigidity/upper.md) 得到。因此 $w\in L^{3/2}$，$\sqrt w\in L^3$。取任意 $L^3$ 逼近。将 (3) 中的乘积差按三个位置逐个换因子，再将和的平方用三倍平方和上盖。每项在固定总动量 $p$ 处对 $k_1,k_2$ 积分，$k_3=p-k_1-k_2$，由 Young 三重卷积 $L^{3/2}*L^{3/2}*L^{3/2}\subset L^\infty$ 一致趋零，因为其中有一个因子为 $|\sqrt w-p_n|^2$。乘 $3!|\widehat b(p)|^2$ 积分即得 (4)。
* 对无质量格 Green，先在 $|k|\le 2\delta$ 处用 $[0,1]$ 之间的光滑乘子截掉原点，乘子在 $|k|\le\delta$ 为零，$|k|\ge 2\delta$ 为一。由
  $$
        |B|^2\le c\sum_j |k_j|^2,\qquad
                           |k|^2 w(k)\le c
  $$
    及 (3)，固定总动量下的误差平方积分只须控制三腿中的一腿被限制到小球，一腿有 $|k|^2$ 因子。若两腿不同，用带因子的腿作依赖变量，则上盖为 $c\|w\|_1\int_{|k|\le2\delta}w(k)d_*k$。若两腿相同，上盖为 $c\int_{|p-l|\le2\delta}(w*w)(l)d_*l$，由 $w*w\in L^1$ 对 $p$ 一致趋零。截掉原点后取一致三角多项式逼近，随后对角选取即得 (4)。

固定 $n$ 后统计量只读有限距离的格白噪声，彼此支撑分离就独立。令 $V_n$ 为其协方差的总和。对紧支光滑 $f$，(2) 在 $H_{3,n}$ 下的方差趋于 $V_n\|f\|_2^2$。任意 $m\ge3$ 阶累积量只来自位置组按固定邻距可连通的项，对固定 $m,n,f$ 至多有 $O(R^3)$ 个，每项 $O(R^{-3m/2})$。故按矩法得高斯极限。再由 (4) 及真 $H_3$ 的协方差绝对可和得 $V_n\to v_C$。用二阶逼近传回 (2)，Schwartz 窗用截断即可。

最后，(3) 在总动量 $p$ 上的平方积分乘 $3!$ 是协方差谱。两种逼近的论证都给出该公式在每个 $p$ 上连续的版本，故在零点为 $v_C$。第一种 $B$ 是非零常数，第二种 $\operatorname{Re}(B/a)$ 在 $k_1+k_2+k_3=0$ 的几乎处处严格正，故 $0<v_C<\infty$。

## 信息损失的方向

取 $u\in(0,\infty)$，固定一组紧支窗。由 (1)，用 $Z_R$ 的这些读数对 $X_R(g)$ 所能达到的渐近均方误差，至多为以 $X+\sqrt{uv_C}\,W$ 的相应读数预测 $X(g)$ 的最小均方误差。确实可用有界连续函数逼近后者的条件均值，再用联合收敛和 $X_R(g)$ 的一致四阶矩。增加有限读数并取下确界得到相应开集内的整个白噪声报告版本。若观察 $Y$ 的区域比该开集略大，格上各个所需统计量都可在区域内读取。本页给单侧上界；全有色观测的后验可能利用其它统计量。

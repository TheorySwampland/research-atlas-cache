# 两热波在长距留下不可消去的有号项，临界衰减有单边修正

## 1　结论

沿用[一次相遇](wavebalance.md)的记号和候选输入。特别用 02 [单波判据 (2)–(3)][eigen]、[热传递 (1)][trans]、[圆盘等号 (1)][disk]。在题定实际完整切线上工作，无需在两端取到相遇。记
$$
 h_T=h(1/(2\sqrt T)),\qquad f_T=e^{-Q/(4T)},\qquad
 \epsilon(T)=\sqrt{N(T)\|W_T\|^2-1}.
$$
$\epsilon$ 是两单位波夹角的正切。$h_T^2\asymp n(T)\asymp1/N(T)$。以下为纸面候选。

**定理一。** 对每条非固定切线，都存在一枚固定有限长度、在所有 $H$ 幂域中的实波 $v$，使
$$
 \boxed{\qquad
       \lim_{T\to\infty} T\,\langle H^2v,N(T)U(T)-f_T Z\rangle
                 =\tfrac14 c(QH^2v)>0 .
       \qquad}                                                     \tag{1}
$$
其中 $c(w)=\langle Z,w\rangle$。特别地，某个 $c_X>0$ 使
$$
                    \epsilon(T)\ge c_X h_T/T                       \tag{2}
$$
在全部充分大 $T$ 成立。故只要沿长距某子列有 $\epsilon(T_j)=o(h_{T_j}/T_j)$，已经整场固定。这里固定测试波只在 $X$ 的内部空间选一次，不随远处测量时间改变。

**定理二。** 若一条实际切线在整个长距尾部有
$$
                       \epsilon(T)=O(h_T/T),                       \tag{3}
$$
则存在 $\delta\in[\delta_-,\delta_+]$、$C>0$ 和 $\beta\le0$，使
$$
 \boxed{\begin{aligned}
     n(T)&=C T^{-\delta}(1+O(h_T/T)),\\
     N(T)&=C^{-1}T^\delta(1+\beta/T+O(h_T/T)),\\
     d(T)&=\delta-\beta/T+O(h_T/T).
 \end{aligned}}                                                    \tag{4}
$$
所有长距积点均为磁维数 $1/2+\delta$ 的整场固定点。这里分开了磁二点和真实内部长度。在磁二点热变换中，可能的 $1/T$ 相对项彻底消去。在长度侧，这一项的系数只许非正。它由一份正的质量能量读出。

## 2　方向测试与长距下盖

令 $P_T=T(N(T)U(T)-f_TZ)$。由热传递配对，
$$
      \|e^{q_T/2}P_T\|=T\sqrt{N(T)}\,\epsilon(T).
                                                                    \tag{5}
$$
固定 02 单波稿中的 $v\in\mathscr W$。因 $H^2 v$ 仍为有限长度且 $c(H^2v)=0$，在其支撑上直接 Taylor 展开 $f_T$ 即给
$$
   -T\langle H^2 v,f_TZ\rangle
          =\tfrac14\overline{c(QH^2v)}+O_v(T^{-1}).
$$
另 $T N(T)\|H^2U(T)\|\lesssim1/(T h_T)\to0$，由质量谱和滑动界。02 单波判据保证非固定时右侧首项对某 $v$ 非零。按实结构取实部或虚部及符号即有 (1)。用 (5) 得 (2)。这也给出[相遇次数稿](wavebalancecount.md)中长距分支的直接证明。

还可以区分 (2) 的下盖能否任意加大。若 $\liminf T\epsilon(T)/h_T<\infty$，则沿实现有界值的任一列，$P_T$ 都弱收敛到**同一枚**普通向量 $P$，满足
$$
       \langle H^2v,P\rangle=\tfrac14\overline{c(QH^2v)}
                      \qquad(v\in\mathscr W).                      \tag{6}
$$
确实 (5) 给弱预紧，$\mathscr W$ 是 $H^2$ 的算子核。后者可先乘偶 Schwartz 质量窗 $\chi(\tau M)$，其中 $\chi(0)=1$、时间支撑紧，再把输入在长度上截断。因 $H^2\chi(\tau M)$ 有界，固定 $\tau$ 可撤截断，余弦支撑保证近似波有限长度，再送 $\tau\downarrow0$ 即得图逼近。正质量空间无零核，故 $H^2\mathscr W$ 稠密，(6) 确定唯一极限。特别若右侧泛函在 $\|H^2v\|$ 范数下无界，则必有 $T\epsilon(T)/h_T\to\infty$。

## 3　只由一条有界列恢复全轴交叉矩

先只设上节的一条有界列。取其子列使
$$
   \delta_T=-T N(T)n'(T)\longrightarrow\delta,\qquad
   \beta_T=T(N(T)n(T)-1)\longrightarrow\beta .
$$
前者由谱与滑动界有界。后者的有界性来自下式，固定 $a>0$，
$$
 \begin{aligned}
     \langle P_T,U(a)\rangle
        &= T N(T)n(T+a)-T\langle f_T Z,U(a)\rangle\\
        &=\beta_T-a\delta_T+a b_1(a)+O_a(1/T),\\
      b_1(a)&=\langle Z,q_a U(a)\rangle .
 \end{aligned}
$$
第一槽 Taylor 余项用 $T^2N(T)n''(T)\lesssim1$，第二槽用[一次相遇 (4)](wavebalance.md)的总变差界，该界无条件成立。故得到对**全部** $a>0$ 的精确关系
$$
        a(b_1(a)-\delta)=\langle P,U(a)\rangle-\beta .              \tag{7}
$$
取 $a\to\infty$，依次读出 $\delta$ 和 $\beta$，故它们独立于有界列。特别有 $b_1(a)=\delta-\beta/a+O(h_a/a)$，此时尚未假设整个尾部都满足 (3)。

## 4　由全尾恢复两端幅度

现在用 (3)。由 Cauchy 和 (5) 有
$$
      |d(a)-b_1(a)|\le\|q_a V_a\|\,\|W_a-V_a/N(a)\|
                     \lesssim\epsilon(a)\lesssim h_a/a.
$$
得 (4) 第三式。向无穷积分，$\int_T^\infty h_a\,da/a^2\lesssim h_T/T$，故得第二式，$T^{-2}=O(h_T/T)$ 由滑动界保证。而 (5) 给
$$
    \|N(T)U(T)-f_T Z\|\lesssim1/T,
    \qquad N(T)^2 n(2T)=N(T/2)(1+O(h_T/T)).
$$
代入第二式，分子 $N(T/2)$ 的修正为 $2\beta/T$，分母 $N(T)^2$ 的修正也为 $2\beta/T$。这证明第一式，滑动界给 $\delta$ 的范围。

## 5　剩余系数有方向

记 $m_1(t)=-tn'(t)/n(t)$，取真正质量型上的量
$$
      E_T=\frac{2T}{N(T/2)}
                  \|M(f_T Z-N(T)U(T))\|^2 \ge0 .
$$
由 02 零质量方程 (3)，$\|M f_TZ\|^2=N(T/2)d(T/2)/(2T)$。又 $\|MU(T)\|^2=-n'(2T)$。展开平方时把交叉项对 $N(T)U(T)$ 主项展开，剩下只需
$$
   \frac{T}{N(T/2)}\, N(T)\|HU(T)\|
                       \|f_T Z-N(T)U(T)\|\lesssim h_T/T .
$$
于是
$$
       E_T=d(T/2)-m_1(2T)+O(h_T/T).
$$
对 $T\in[R,2R]$ 按 $dT/T$ 积分，无需微分渐近余项。由 (4) 已证部分，
$$
 \boxed{\qquad
      R\int_R^{2R} E_T\,\frac{dT}T=-\beta+O(h_R).
      \qquad}                                                      \tag{8}
$$
故 $\beta\le0$。若 $\beta<0$，则补偿波 $P_T$ 的普通范数有界，质量能量却在各大档平均至少按 $N(R)$ 发散。特别若另有 $\sup_{T\gg1}\|MP_T\|<\infty$ 则 $\beta=0$。不能由普通范数有界断言此图上界。

## 6　整场的长距积点

由 (3)–(4) 得 $\|W_T\|^2/n(T)\to1$。在 02 圆盘损失里，
$$
 D_X(T)=
       \left\langle\log\frac{n(T|1-e^{i\theta}|^2)}{n(T)}
                        \right\rangle_\theta
                -\log\frac{\|W_T\|^2}{n(T)} .
$$
滑动界给第一项被积函数一致的可积对数支配，极限平均为零。因此 $D_X(T)\to0$。由圆盘连续性和换单位，每个长距积点的整场固定，维数从第一式恢复。此处靠近 $\theta=0$ 的短距弧可贡献大于 $1/T$ 的误差，不能用圆盘符号直接比较 $\beta/T$。

(1) 给出持续的方向，但归一化代价正是 $T/h_T$，没有给出无代价累积的带符号漂移。即使满足 (3)，尚未排除沿非固定轨道进入固定集，也未得到所有实际切线的 (3)。

[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
[trans]: ../../20261211-ising-c4-02-entropy/glancing/evolution.md
[disk]: ../../20261211-ising-c4-02-entropy/glancing/disk.md

# 线性质量相位的完整位置极限

Lacia，ising-c4-07。采用[形状支撑 (1)](shape.md)、[质量余弦有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)、[整锥与实轴速度 (1)–(4)](../../20261211-ising-c4-02-entropy/ray/speed.md)的候选条件。仍只在正质量偶扇区，允许非标准部分。记 $\sigma$ 和 $\tau$ 为[形状稿](shape.md#结论)的源位置与天球谱点，以 $\sigma/T$ 简记 $(x\mapsto x/T)_*\sigma$。$\mathcal P_2$ 取实轴上二阶矩有限的概率，距离为 $W_2$。对 Borel 集 $A$，令 $A^d=\{\tau:\operatorname{dist}(\tau,A)<d\}$。

## 结论

设 $v=Ev$ 为任意标准内部波，$T>0$。在几何质量标架内定义
$$
        \mathcal F_+v(t)=\frac1{\sqrt{2\pi}}
                   \int_0^\infty e^{-itM}M^{iL}v(M)\,dM .
$$
积分先在普通二次空间用 Fourier 变换定义。对 $1\le R\le T$ 和任意 Borel 集 $A\subset\mathcal P_2$ 有
$$
  \boxed{\begin{aligned}
  \|\mathbf1_{\sigma/T\in A}e^{-iTM}v\|
     \ \le\ &\|\mathbf1_{\tau\in A^{\sqrt{5R/T}}}v\|
         +\|\mathbf1_{\Lambda>T+R}e^{-iTM}v\|\\
          &+\sqrt2\,\|\mathbf1_{t\ge R}\mathcal F_+v\| .
  \end{aligned}}                                                    \tag{1}
$$
从而每个有界 $W_2$ 连续函数 $F$ 都有
$$
 \boxed{\qquad
       e^{iTM} F(\sigma/T)e^{-iTM}E
               \ \longrightarrow\ F(\tau)E
                         \qquad\text{强收敛}. \qquad}              \tag{2}
$$
可用有限多个一次位置测量的乘积，亦可用谱点的非线性函数。例如 $F$ 可为到两原子概率族的截断距离。未对 $E^\perp$ 声称同样的极限。

若再设 $K_*<\infty$，$v=J_\ell f$，$f\in C_c^\infty(0,\infty)$，则 (1) 后两项之和关于 $T\ge R$ 的上确界为 $o(R^{-1/2})$，平方在 $R\ge1$ 可积。若另有[三迹反交换形状](../nulljump/reverse.md#结论)，可换成任意 $0<s<1$ 下的 $o(R^{-s})$，平方乘 $R^{2s-1}$ 仍可积。

## 由交叉谱片支撑估计向量

令 $d=\sqrt{5R/T}$，把 $v$ 按 $\tau\in A^d$ 及其补集分成 $v_0,v_1$。$\tau$ 与 $E$ 部分的 $M$、$L$ 强交换。记源片为 $\sigma/T\in A$ 且 $\Lambda\le T+R$。对该源片以及 $v_1$ 的天球片，由[分位式](shape.md#结论)
$$
     2T c(\sigma,\tau)=\Lambda^2+T^2-W_2(\sigma,T\tau)^2
              \le (T+R)^2+T^2-5RT\le 2T(T-R).
$$
所以对支在该源片的任意单位波 $w$，$(Uw)(t)$ 的 $v_1$ 天球片支在 $t\ge -T+R$。这里只将形状稿 (1) 用于 $w$，不要求 $w=Ew$。由 $U$ 正频部分的定义和 Plancherel，
$$
   |\langle e^{-iTM}v_1,w\rangle|
       =\sqrt2\,|\langle(\mathcal F_+v_1)(\,\cdot+T),Uw\rangle|
       \le\sqrt2\,\|\mathbf1_{t\ge R}\mathcal F_+v\| .
$$
内积只用正频一侧，负频与第一槽正交。$\eta$ 在整锥质量坐标也与质量无关，故其窗能在变换后直接取出。对 $v_0$ 用普通范数，另对高长度尾用原波 $v$ 的上盖即得 (1)。


## 高长度尾与强收敛

对任意固定内部波 $v$ 有
$$
         \lim_{R\to\infty}\ \sup_{T>0}
                     \|\mathbf1_{\Lambda>T+R}e^{-iTM}v\|=0 .        \tag{3}
$$
先取 $v=\chi(M)w$，$\chi$ 偶光滑紧支，支离零，$w$ 支在 $\Lambda\le R_0$。偶函数 $\chi(m)e^{-iT|m|}$ 在 $|s|>T+R-R_0$ 的 Fourier 时间尾一次积分是 $O_{\chi,n}((R-R_0)^{-n})$，把正负半轴分别看作两个固定光滑窗的频移即可。剩余余弦传播由有限速度只到 $T+R$。先截质量再对其输入用长度紧截断逼近，得此类波的稠密性，故 (3) 成立。证明未需 $\Lambda$ 与 $E$ 对易。

在 (1) 取 $R\to\infty,\ R/T\to0$。对于任意闭集 $A$，左边平方的上极限至多为 $\|\mathbf1_{\tau\in A}v\|^2$。两边总质量相等，因此位置谱概率在 $W_2$ 度量空间上弱收敛。对有界连续 $F$ 和 $|F|^2$ 应用，前者用极化得到与标准部分任意向量的配对收敛，后者给整空间范数收敛。因极限向量 $F(\tau)v$ 仍在标准部分，即得整个 Hilbert 空间中的 (2)。

## 单迹波的误差

在给定的 $v=J_\ell f$ 上，(3) 的上盖是任意 $R$ 逆幂。具体用[三半阶参考核和谱支撑](../../20261211-ising-c4-08-even-spectrum/parabola.md#投影比较)将左边上盖为参考长度 $>T+R$ 的尾。参考核是常数乘 $\sin(rM)/(rM)-\cos(rM)$，在 $r>T+R$ 对 $f(M)e^{-iTM}$ 两项分别分部，用 $f$ 支离零即得一致上盖。

再设 $v_\ell$ 为单迹质量标签，$Ev_\ell=v_\ell$。若 $v_\ell$ 在 $|L|^s$ 的算子域，$0<s\le1$，则
$$
              \int_\mathbb R (1+|t|^{2s})
                          \|(\mathcal F_+v)(t)\|^2 dt<\infty .      \tag{4}
$$
确实在 $L$ 取值 $a$ 的谱片，$M^{ia} f(M)$ 零延拓到负半轴，一阶 Sobolev 范数至多 $C_f(1+|a|)$，普通二次范数不变。Fourier 侧用 Hölder 再对标签谱积分。由 (4) 的尾积分及 Tonelli 得结论中的速度与加权可积性。有限损失用[剩余谱律](../orbit/entropy.md#一条有界向量条带)的 $s=1/2$，三迹形状下用[对数二阶截尾 (2)](../nulljump/reverse.md#结论)。

## 与其它传播的区别

[天球稿 (1)](../metric/celestial.md)在推近平面上取得按 $M^2$ 相位的伸缩极限。[正时刻间强比较](../conecenter/tube.md)允许没有标准投影的最速子列。本页针对 $M$ 的线性相位，结论 (2) 给一份固定的极限测量，但只在 $E$ 上使用。它不把 $F(\sigma/T)$ 在每个有限 $T$ 的谱子空间视为天球的谱子空间。特别不能以单独的点态无原子性排除随 $T$ 变化的窄谱窗内的向量。

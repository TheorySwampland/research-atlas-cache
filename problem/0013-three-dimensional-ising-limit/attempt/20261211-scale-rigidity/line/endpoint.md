# 端点函数的原格读法

对读 t16v [原格硬线段 (1)–(6)][hard] 与本端[闭曲线与端点 (1)](loop.md)。采用两稿及上游的候选输入。给定实际切线 $X$，令
$$
       f_n=\log\Pr(\sigma_{e_1}=\cdots=\sigma_{ne_1}=+1),\qquad
       \tau=\lim_n -\Delta f_n,\qquad d_n=-f_n-n\tau .
$$
$\Delta$ 为前向差分。记 $k_X(t)$ 为 t16v 的直段二阶差分核。沿任意原格宽度列 $R\to X$ 有
$$
 \boxed{\begin{aligned}
    k_X(t)&=- A_X''(t),&
    A_X'(t)&=\int_t^\infty k_X(s)\,ds,\\
    A_X(t)&=\lim_R[d_{\lfloor tR\rfloor}-d_{\lfloor R\rfloor}],&
    R\Delta d_{\lfloor tR\rfloor}&\longrightarrow A_X'(t) .
 \end{aligned}}                                                     \tag{1}
$$
最后两项在 $t$ 的正紧集上一致。特别，$A_X$ 是格上**先硬化**后取宽度极限与切线上**先取宽度**后硬化的同一份端点函数。这里对长度的仿射项先作了固定处理。

## 四份端费的共同极限

固定 $t,s,r>0$。取相邻三个区间 $P,I,Q$，中间长 $t$，左右分别长 $s,r$。同为有限强度 $b$ 时，给出中段的共同实背景，另外两端的相互作用为
$$
       -B_b(t+s+r)+B_b(t+s)+B_b(t+r)-B_b(t),
$$
因为总直线压强项相消。由[端点 (1)](loop.md)送 $b\to\infty$，得到 $B_b$ 换为 $A_X$ 的同一组合。

也可先在 $P,Q$ 紧靠 $I$ 的位置各去掉长 $\eta$ 的短段。由[实背景分块比较][mix]，交叉差变化至多 $C_{t,s,r}\eta^\alpha$，对 $b$ 一致。确实每次一侧短段的加入只需与对侧整段比较，原来的同侧部分和中段留在背景。直段接触的交叉项按[配平稿 (2)](balance.md)传递。分开后，三份权的联合概率比在 $b\to\infty$ 时就是原格硬段之比的极限，用 t16x [软硬 (4)][pair]或 t16v [有上下质量的强场传递][measure]。此时 t16v [硬段 (6)][hard]也按同一位置去掉短段，其误差有相同上盖。故 $\eta\downarrow0$ 后两种次序一致，给出
$$
      -A_X(t+s+r)+A_X(t+s)+A_X(t+r)-A_X(t)
                          =\int_0^s\int_0^r k_X(t+u+v)\,du\,dv .
$$
除以 $sr$ 后送 $s,r$ 至零，得第一式。由[端点 (1)](loop.md)的 $A_X'(t)=O(1/t)$ 积至无穷给第二式。

## 原格尾求和

原格上
$$
                 \Delta d_n=\sum_{j\ge n}\Delta^2 f_j .
$$
由[硬段 (1)、(3)][hard]，$\Delta^2 f_j\lesssim j^{-2}$，$R^2\Delta^2 f_{\lfloor tR\rfloor}\to k_X(t)$ 正紧集上一致。因此乘 $R$ 后 Riemann 和与尾部估计给 $\int_t^\infty k_X$，再按长度求和得余下两式。尤其 $-A_X''(t)\asymp t^{-2}$。本页并未声称 $t^2 k_X(t)$ 恒为常数。

[hard]: ../../20261211-tangent-uniqueness/field/cube/line.md
[measure]: ../../20261211-tangent-uniqueness/field/cube/measure.md
[mix]: ../../20261211-tangent-uniqueness/box/posterior.md
[pair]: ../../20261211-ising-kac-fold/filament/pair.md

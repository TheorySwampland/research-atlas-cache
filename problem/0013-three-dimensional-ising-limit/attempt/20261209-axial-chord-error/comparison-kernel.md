# 固定纯幂振幅下仍能发生的负弦差

以下对照给出同一立方格上的正谱两点和一个取值 $\pm1$ 的自旋场。它的轴向主项有确定幂次与正有限振幅，仍能在 $n,2n,3n$ 上产生发散的 $P(N)$。构造用高斯场的符号，原题指定的最近邻 Ising Gibbs 律还含有额外约束。该例说明证明时必须控制哪种次领先项。

固定 $0<a<1/2$、$0<\varepsilon<1$。取 $w(t)\equiv1$ 或 $w(t)=1/\log(e+t)$。在 $0<m<1$ 上置正质量测度

$$
d\rho(m)=m^{a-1}\left[1+\varepsilon\,\frac{w(\log(1/m))}{(1+\log(1/m))^2}\cos(\log m)\right]\,dm .
$$

在 $\mathbb Z^3$ 上令 $\mathcal L$ 为正最近邻格 Laplacian，$G_m=(\mathcal L+m^2)^{-1}$，令中心高斯场 $X$ 的协方差为 $C(x)=\int G_m(0,x)\,d\rho(m)$。它在原点有限，对平移和立方群不变。各质量均有正轴转移表示，混合亦然。令 $\tau_x=\operatorname{sign}X_x$，则 $q_0(n)=E\tau_0\tau_{ne_1}=(2/\pi)\arcsin[C(ne_1)/C(0)]$，最后一式由二维标准高斯的均匀极角得到。其轴矩也有正测度表示，因为 $\arcsin z$ 的幂级数系数非负，归一化矩序列的乘积仍为矩序列。

## 在格轴上的次领先项

两横向频率记为 $k$，写 $\omega(k)=2\sum_{i=1}^2(1-\cos k_i)$ 及 $E=\operatorname{arcosh}(1+(m^2+\omega(k))/2)$。求解轴向的一维 Green 差分方程得到

$$
G_m(0,ne_1)=\int_{[-\pi,\pi]^2}\frac{e^{-nE}}{2\sinh E}\frac{d^2 k}{(2\pi)^2}
             =\frac{e^{-mn}}{4\pi n}+O(n^{-3})
$$

对 $0<m<1$ 一致。事实上设 $s=(m^2+|k|_2^2)^{1/2}$。小 $s$ 时 $E=s+O(s^3)$、$(2\sinh E)^{-1}=(2s)^{-1}+O(s)$，两被积函数之差至多 $C e^{-cns}(s+ns^2)$。用 $|k|\,d|k|=s\,ds$ 积分得到 $O(n^{-3})$。其余频率及连续积分的外尾指数小。将 $e^{-ns}/(2s)$ 在整个平面按极坐标积分给出显示的首项。

令 $t=\log n$，$A=\varepsilon\Gamma(a+i)/\Gamma(a)$。换元 $u=nm$ 给

$$
\log q_0(n)=C_0-(1+a)t+
  \frac{w(t)}{(1+t)^2}\operatorname{Re}(A e^{-it})+O((1+t)^{-3}). \tag{1}
$$

具体地，主质量积分趋于 $n^{-a}\Gamma(a)$，截断误差指数小。振荡积分中 $\cos(\log m)=\operatorname{Re}(u^i e^{-it})$，将缓变因子 $w(t-\log u)/(1+t-\log u)^2$ 换为 $w(t)/(1+t)^2$。在 $|\log u|\le t/2$ 上两者之差至多 $C|\log u|/(1+t)^3$，其余部分用 $e^{-u}u^{a-1}$ 的两端可积性得到 $O(e^{-ct})$。主振幅非零，格 Green 误差和 $\arcsin$ 中的三次项对 (1) 的误差均为 $O(n^{-c'})$。于是 $n^{1+a}q_0(n)$ 趋于正常数。

## 同一加权部分和的增长

写 $b=\log 2$、$d=\log3$，令 $A_1=A[(1-\theta)+\theta e^{-id}-e^{-ib}]$。有 $A_1\ne0$，因为 $\Gamma$ 无零点且 $(1-\theta)+\theta e^{-id}$ 的模严格小于一。代入原弦差，常数与线性项都消去，得到

$$
c_n^{(0)}=\frac{w(t)}{(1+t)^2}\operatorname{Re}(A_1 e^{-it})
              +O((1+t)^{-3}) .
$$

取负部后的余项对目标权绝对可和。余弦负部的周期均值为 $|A_1|/\pi$，去掉均值后的原函数有界。分部积分，以及按 $[\log n,\log(n+1)]$ 的黎曼和比较，遂给

$$
\sum_{2\le n\le N}\frac{\log n}{n}(-c_n^{(0)})_+
 =\frac{|A_1|}{\pi}\int_2^{\log N}\frac{w(t)}{t}\,dt+O(1). \tag{2}
$$

两种选择分别按 $\log\log N$ 和 $\log\log\log N$ 发散。二者不乘 $\log n$ 的绝对和 $\sum |c_n^{(0)}|/n$ 却均有限，带 $\log n$ 的有符号和也都收敛。第二种还满足 $P(N)=o(\sqrt{\log\log N\,\log\log\log N})$。旧的对数周期谱能使领先振幅持续振荡，这里的振荡在归一化后趋于零，却仍被所问负部检出。[旧三距离的对数周期谱比较](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/signed-three-radius.md) · [端点部分和判据](endpoint-cost.md)

# 一份与场无关的平方范数及零或一的极限重叠

使用[相位公式](phase.md)、[正窗曲线](spectrum.md)和其前置输入。对任意非零非负 Schwartz 窗 $f$，记 $I_f=\int f$，$J_{X,f}(z)=H_X(zf)/M_X(zf)$。给定 $\delta>0$，定义
$$
      U_{\delta,X,f}(t)=
       \frac{1}{\sqrt{4\pi\delta I_f}\,t}
        \left[\frac{1+i\delta J_{X,f}(t)}{1-i\delta J_{X,f}(t)}-1\right],
                       \qquad t\in\mathbb R .                     \tag{1}
$$
用连续延拓处理零及各极点。由[相位稿 (7)](phase.md)，换 $H$ 为 $\delta H$ 即有
$$
                      \int_{\mathbb R}|U_{\delta,X,f}(t)|^2dt=1 .
                                                                    \tag{2}
$$
对 Schwartz 尾部的严格性见下。$J$ 的极点若可消也可先直接消去，(2) 只需 $J'(0)=I_f$ 及开上半平面内的 Pick 性。

**结论。** 取[谱稿](spectrum.md)的同一窗曲线 $f_u$，固定 $0<a<b<1$。记
$$
       B_\delta(X,Y)=\frac{1}{b-a}\int_a^b\int_{\mathbb R}
           |U_{\delta,X,f_u}(t)|\ |U_{\delta,Y,f_u}(t)|\,dt\,du .
$$
对任意两枚实际切线，
$$
          \boxed{\qquad
               \lim_{\delta\downarrow0} B_\delta(X,Y)
                           ={\bf1}_{\{\mathcal L(X)=\mathcal L(Y)\}} .
                 \qquad}                                          \tag{3}
$$
此处 $\mathcal L(X)$ 表概率律，与磁荷泛函 $\mathcal L_X$ 区分。$B_\delta$ 在固定 $\delta>0$ 上连续，取值 $[0,1]$。两场相同时它恒为一。两场不同时 (3) 中的收敛对固定场对成立，更强的一致结论见下文。

## 非紧支窗及极点质量

[远端稿](remote.md)中支撑限制可换成 Schwartz 有界族。按[磁端截断][remote]的逐壳证明，$H$ 及固定阶导数均可用紧支截断近似。要保留下盖，在统一上包络中先固定够大截断 $w$，使截去部分的全格二阶范数至多 $1/4$，对足够大的全部宽度统一。按 GKS，这个上界在任一自由删图中仍成立。要求带标删除使所留 $w$ 在删图上的二阶范数至多 $1/2$，这只需把[远端稿](remote.md)中的方差门槛换为 $1/4$。于是对整体仍有二阶范数至多 $3/4$。所有有限截断的 (1) 下盖可用同一常数，先对有限截断调用，再取极限。不必用不紧的标记分布估计含有遥远端点的 Wick 和。对实紧支方向 $g$ 得严格不等式，足以使 $M,H$ 无公共实零。沿 $f$ 的方向则用一个固定的紧支正小窗给下盖及非负余项。

由[正实部的离散表示][odd]，或直接对 $J$ 作上半平面 Herglotz 表示并用奇性，各实极点 $a_j$ 的系数 $p_j$ 满足
$$
 J(t)=p_j/(a_j-t)+O(1),\quad p_j>0,\qquad
              J'(0)=c_\infty+\sum_j p_j/a_j^2=I_f .
$$
这里正负根都计。$c_\infty=\lim_{s\to\infty}Q_X(sf)/s=0$。对紧支窗由[磁泛函的局部上盖][mag]直接得到 $Q_X(sf)$ 有界；对 Schwartz 窗截到固定盒后，非负源下 $0\le D Q_X[g]\le\int g$ 给剩余商至多截去的积分。这一导数界见[磁响应稿 (4)][mag]的格上 FKG 与 DSS 上盖，不使用其中只对弱场成立的正下界。

于是有概率的弱极限
$$
            |U_{\delta,X,f}(t)|^2\,dt
                 \Longrightarrow
                      \frac{1}{I_f}\sum_j\frac{p_j}{a_j^2}\delta_{a_j}.
                                                                    \tag{4}
$$
确实实轴密度为 $\delta J(t)^2/[\pi I_f t^2(1+\delta^2 J(t)^2)]$。在 $t=a_j+\delta p_j s$ 处缩放，在每个固定有界 $s$ 区间上得到权重 $p_j/(I_f a_j^2)$ 乘标准柯西密度。各极点权之和恰为一，故没有剩余质量。除权重常数以外，位置、正负及宽度都由实际场决定。

## 紧性和全尾下盖

固定 $\delta$ 时，各实点除离散集外，(1) 随 $X,f$ 变化连续。两端质量都为一，故概率密度按 $L^1$ 收敛，从而模在 $L^2$ 收敛。对 (4) 也允许 $X,f$ 随 $\delta$ 变化并收敛，只须 $f$ 限于非负非零 Schwartz 窗的紧族。对极限的前有限个极点，单纯性、严格远端和复紧集收敛保证对应的 $a_j,p_j$ 收敛，极点主部之外在共同小邻域一致有界，移动中心后的同一证明适用，再用极限权重和为一。这一步无需统一控制任意高排名的误差。

若 $X,Y$ 不同，对除可数集以外的 $u$，(4) 两个极限互奇异，由[谱稿 (1)](spectrum.md)。对弱收敛到互奇异极限的两列概率，其 Hellinger 亲和趋零。可先用连续的 $0\le g\le1$ 使两极限对 $g,1-g$ 的积分分别任意小，再对两部分各用 Cauchy。沿 $u$ 作支配收敛得 (3)。这也证明若 $X_\delta\to X\ne Y\leftarrow Y_\delta$，结论仍成立，故离开对角线任意固定邻域后趋零一致。

**原格形式。** 可用[相位稿](phase.md)中的 $M_s,H_s$ 代入 (1)，按格上 $I_{s,f}=\frac{d}{dt}H_s(tf)|_{t=0}$ 定标。对格胞平均这个数就是 $I_f$，对直接采样取黎曼和。实极点可消时按消去后定义。原格 $J$ 的 Pick 性由有限图及耗尽得到，(2) 仍成立。对离散极点整体逼近只需其连续极限为单根且远端非零。因此固定 $\delta$ 沿取得 $X,Y$ 的两列，原格 $B_\delta(s,t)$ 趋向同名的切线量。这里紧支外的格泛函按同一逐壳法延拓，假设 $s,t$ 充分大。

对任意度量化的方差一紧切线族，遂有
$$
 \lim_{\delta\downarrow0}
       \liminf_{s,t\to\infty}B_\delta(s,t)
             =
     \begin{cases}1,&\text{C 成立},\\0,&\text{C 失败}.\end{cases}   \tag{5}
$$
(5) 左侧的极限次序有意义。若 C 成立，固定 $\delta$ 就有内极限一；若失败，选两枚不同切线夹住内下极限即可。本页没有证明左侧有正下界。

[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[remote]: ../../20261211-ising-kac-fold/extremal/remote.md

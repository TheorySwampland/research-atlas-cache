# 共同速度向后传递到对数倍时间

取[中间尺度](../clock/window.md)的 $J(T)=J_{R,k}(T)$。只改变证明所用的两端辅助耦合，不改变该记录律、$F$ 或 $J$。本页先固定 $k$，使用[同步创新](innovation.md)、[速度标记](bias.md)、[两段漂移](local.md)及[局部报告](envelope.md)的候选前件。各处三维输入见相应原稿。下面的改进不需要[早期磁首项](projection.md)，可与[原增益稿](gain.md)分开读。

## 结论

固定 $k$，有 $c>0$ 与充分大的 $T_0$，对 $T_0\le T\le c R^3/u_R^2$，
$$
 \boxed{\begin{aligned}
     T J(T)&\ge c\int_0^{T/\log(2+T)}J(s)\,ds,\\
     T J(T)&\ge c\exp\left(c\frac{\log T\ \log\log\log T}
                                      {\log\log T}\right).
 \end{aligned}}                                                     \tag{1}
$$
这将[早先的 $T^\theta$ 区间](gain.md)延长至 $T/\log(2+T)$。沿固定倍率得到的两场极限亦对所有大 $T$ 成立，按[时钟传递 (9)](../limit/transport.md)即可。第二式的增益比任何固定的 $T^\delta$，$\delta>0$，都慢，尚未排除[历史上盖 (1)](../clock/window.md)的分离。

## 一对位置的完整后验

用[两份单位稿](unit.md)的 $L_h=L_{*,h}$，$\lambda_h=h^3L_h^2$。在 $h=m/R\le1/64$ 的二幂整数 $m$ 中选 $T\lambda_h\le\epsilon$ 的最后一档，$\epsilon$ 稍后选小。由[块选择 (4)](gain.md)，$c\epsilon\le T\lambda_h\le\epsilon$，$h\to0$。按[位置与层别 (1)](bias.md)抽取 $i,e$，再在 $D$ 内距 $i$ 为 $4h$ 至 $6h$ 的细胞中心中均匀抽 $z$。可选中心的胞体积和至少为 $c h^3$。两层相应原站的距离都与 $h$ 可比。各完整报告在粗层先把同站的质量相加。

固定 $s\le T/\log(2+T)$，在 $Q_s$ 下使用[两段噪声](local.md) $N$ 与 $N^{\rm late}$。写 $K^e_{iz}(y)$ 为本层完整报告末值的物理密度后验协方差。只保留以 $i$ 为心、半径 $L h$ 的局部报告时记为 $K^{e,o}_{iz}(y)$。下证对某个 $c_*>0$，
$$
 \Pr_{Q_s}\!\left(
        \inf_{0\le t\le1}\min_{e'=X,Y}
           K^{e'}_{iz}\big((1-t)\mathcal R_T^{e',-}
                                     +t\mathcal R_T^{e',+}\big)
                        \ge c_* L_h^2\right)\ge \tfrac12 .            \tag{2}
$$
此式是在给出的标签概率下再对 $i,e,z$ 平均，不断言固定标签改变概率后仍有同一下界。

零场 $K^e_{iz}(0)\ge c_0 L_h^2$。由[外界比较 (4)](envelope.md)，选大 $L$ 固定，使 $K^e$ 与 $K^{e,o}$ 的差至多 $c_0L_h^2/8$，任意完整报告均成立。后文 $\epsilon$ 可以依赖 $L$。由同稿 (6) 的任意实场三阶界，沿任一真实两端的插值，局部协方差与 $K^{e,o}_{iz}(N^e)$ 的差除以 $L_h^2$ 后，一致上盖于
$$
        C\sum_{j\in B(i)} (l_{ij}+l_{zj})
           \big(|\mathcal R^+_{T,j}-N_j|+|\mathcal R^-_{T,j}-N_j|\big).
$$
这里按细胞质量加总，$B(i)$ 可扩大一固定倍纳入两层所有母胞。按[局部漂移 (1)](local.md)，该上盖在 $Q_s$ 下的均值至多 $C\epsilon$。

## 纯高斯的基准

固定上述位置、层别与局部区。先取无漂移的独立白报告 $W_T$，各细胞质量方差为 $Tv$。有
$$
 E\left|K^{e,o}_{iz}(W_T)-K^e_{iz}(0)\right|
                           \le C L_h^2\sqrt\epsilon .                \tag{3}
$$
报告自身的法律是纯高斯，仍用原来的普通后验函数 $K^{e,o}$。沿该高斯运动插入局部实场，记局部受测各点均值为 $m_j(t)$。按有限指数表协方差微分，均值鞅项的括号至多 $C T h^3 L_h^4$，漂移为 $-\sum_r v K^{e,o}_{jr}m_r$，$r$ 只跑受测区。零场支配给行和 $C h^3 L_h^2$，故 Grönwall 给
$$
           \sup_{j,\,0\le t\le T} E|m_j(t)|
                          \le C L_h\sqrt\epsilon .
$$
同站重复在这些和中按细胞体积计算。协方差的鞅项括号至多 $C T h^3 L_h^6$，二点乘积所给漂移在整段上至多 $C\epsilon L_h^2$，均由[包络 (6)](envelope.md)给出。还多出纯噪声参考下的漂移
$$
                    -\sum_r v\,\kappa(i,z,r) m_r .
$$
其整段绝对值积分的期望至多 $C T h^3 L_h^4\sqrt\epsilon$，由三阶上盖与上面的均值界。得 (3)。

## 早期噪声的熵损失

令 $G=K^{e,o}_{iz}(N^e)$，取
$$
             G_0=E_{Q_s^0}[G\mid i,e_{\rm mark},z,N^{\rm late}] .
$$
这里 $e_{\rm mark}$ 是位置标记所选的层，$e$ 则为当前检验的任一层。给定这些量后，在 $Q_s^0$ 下，$N-N^{\rm late}$ 是与晚段噪声独立的白报告，精度时间为 $s$。按[三阶 (6)](envelope.md)，$G$ 关于这批噪声的标准正交坐标的梯度平方和至多
$$
                       C s h^3 L_h^6 .
$$
故 $G-G_0$ 的正负指数矩有以上方差参数的高斯上盖。可对终值函数用普通高斯热半群鞅表示，鞅系数为条件梯度，其范数不超过该梯度上盖，直接用指数鞅即可。由[全熵 (2)–(3)](bias.md)，
$$
     E_{Q_s}|G-G_0|\le C L_h^2\sqrt{s\lambda_h\log(2+T)}
                                \le C L_h^2\sqrt\epsilon .
$$
给定标签和目标，$N^{\rm late}$ 在 $Q_s$ 下的律与在 $Q_s^0$ 下相同。故由条件 Jensen 和固定几何下的 (3)，$E_{Q_s}|G_0-K^e_{iz}(0)|\le C L_h^2\sqrt\epsilon$。这里允许标签的边际改变。合并前两节，对两层取并，用 Markov，选 $\epsilon$ 足够小得到 (2)。

## 通过共同速度回收

对给定的两条完整报告路径，写
$$
 k_{iz}^e=\int_0^1 K^e_{iz}((1-t)\mathcal R_T^{e,-}
                                     +t\mathcal R_T^{e,+})\,dt .
$$
$k^e\ge0$。用[同步创新 (3)、(5)](innovation.md)，后验均值沿整条线段积分给
$$
          d_T^e(z)\ge\sum_i v\, k_{iz}^e\int_0^T D_s(i)\,ds .
$$
粗层的同站导数相同，细胞总质量的差合并后仍给该式。两层取小，舍去不在上述环带中的位置，按[同步创新 (7)](innovation.md)，
$$
   A J(T)\ge H_0\int_0^T\!ds\,
       E_*\sum_i vD_s(i)\!
            \sum_{z:\,4h\le |x_i-x_z|_\infty\le6h}
                            v\min(k_{iz}^X,k_{iz}^Y).
$$
由 (1) 所引标记密度的定义，固定 $s$ 时外层 $H_0 E_*\sum_i v D_s(i)$ 正是 $A J(s)$ 乘 $Q_s$ 下的积分。对 $s\le T/\log(2+T)$ 用 (2) 与环带体积下界，得到
$$
               A J(T)\ge c h^3 L_h^2
                            \int_0^{T/\log(2+T)} A J(s)\,ds ,
$$
即 (1) 第一式。

## 对数时间上的迭代

令 $V(x)=\int_0^{e^x}J(s)\,ds$。在有效区间中且 $x$ 足够大时有
$$
                      V'(x)\ge c V(x-2\log x).
$$
在 $[x-2\log x,x]$ 上用单调性，得 $V(x)\ge 2c\log x\,V(x-4\log x)$。迭代 $\lfloor x/(8\log x)\rfloor$ 步，所有入参仍不少于 $x/2$，每步因子至少 $c\log x$。于是 $V(x)\ge c'\exp(c'x\log\log x/\log x)$，已用 $V(0)$ 的一致正下界。对 $x=\log T$ 用一次 $V'$ 的下盖即得 (1) 第二式。

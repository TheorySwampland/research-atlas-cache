# 同形伸缩在一串交换对称二值观测上的放大

ising-10 内部 stochastic。模型固定为三维单位最近邻、精确临界、零场、无限体积自由态。此处用的是同一条实际磁切线的三份独立样本，只有前两份作同形的反向伸缩，第三份固定。观察者看不到所选的位置。只有一对既定光滑体窗和同一种局部二值观测。以下按所引候选输入，未证明 C。

## 试验

取按固定高斯体窗 $\psi$ 标准差归一的任一实际切线 $U$，令
$$
       T_s X=X(e^s\,\cdot)/\|U(e^s\,\cdot)(\psi)\|_2,\qquad
              X_s=T_sX,\quad Y_{-s}=T_{-s}Y,
$$
其中 $X,Y,Z$ 独立同律于 $U$。固定光滑紧支非负体概率窗 $\varphi,w$。$f$ 为任一固定实光滑紧支体窗。令
$$
  A(X)=\sin(\epsilon X(\varphi)),\qquad P(X)=\cos X(f),\qquad
     M(s)=E P(X_s),\qquad l=\mathcal L_U A .
$$
$\mathcal L_U$ 用 t16v [远端磁荷 (3)](../../20261211-tangent-uniqueness/transport/charge.md)，故 $l=\epsilon+O(\epsilon^3)>0$，取固定小 $\epsilon$ 即可。上盖由该稿及 Wick，允许先把 $\epsilon$ 选得对整族切线一致。

取固定 $0<\kappa\le1/8$，定义局部读数
$$
 \begin{aligned}
 H_s={}&\kappa A(X_s)\big[P(Y_{-s})-P(Z)\big]
                   +\kappa A(Y_{-s})\big[P(X_s)-P(Z)\big],\\
  C_R(s)&=\int w(u)\,H_s(Ru)\,du,\qquad
                      b(R)=\|U(R\,\cdot)(w)\|_2 .                  \tag{1}
 \end{aligned}
$$
$H_s(z)$ 表把三份**已经换好单位**的场上各读数窗口统一平移 $z$。$|H_s|\le1/2$，$C_R(s)$ 的律关于 $s$ 为偶且自身对称。$b(R)$ 在此指一条切线上的宏观标准差，和原格的 $b_R$ 分开。

只抽一次三份场。给定这三份场后，独立重复 $m$ 次。每次另抽 $u\sim w(u)\,du$，输出均值为 $H_s(Ru)$ 的一个 $\pm1$ 符号。积分掉各次位置，这些符号条件独立同分布，均值为 $C_R(s)$。记整串无条件律为 $Q_{R,m;s}$，公平独立律为 $\Pi_m$。每个单独符号都恰为公平，整串中只有符号和是充分统计量。换成每次重抽场会抹去本文的效应。

## 选取稀疏度

用 t16v [全尺度输入 (1)](../../20261211-tangent-uniqueness/transport/local.md)，取 $1/2<\alpha\le\beta<3/4$ 使
$$
        c(r/R)^\beta\le b(R)/b(r)\le C(r/R)^\alpha
                          \quad(1\le r\le R).
$$
正窗的真实单位由二点方向比较等价。取
$$
        m=\lfloor R^\theta\rfloor,\qquad 4\beta<\theta<3,\qquad
               s_R=\frac{\tau}{\sqrt m\,b(R)} .                     \tag{2}
$$
$\tau$ 为固定非零实数。于是 $m/R^3\to0$，$m b(R)^4\to\infty$，$s_R\to0$ 且 $m s_R^4\to0$。两项严格磁幂用处不同。上幂使这个区间非空，[局部矩](coin-moment.md)中下幂使中心化后的联合乘积有可积的二点尾。

## 结论

写 $\mathcal N$ 为独立标准正态。沿任一 $R\to\infty$ 子列使得 $U(R\,\cdot)(w)/b(R)\Rightarrow W$，取 $W_1,W_2$ 为 $W$ 的独立同律副本。$\operatorname{Var} W=1$，由 Wick 与一致可积。置
$$
            D=\tau\kappa l M'(0)(W_2-W_1),\qquad
                   \Gamma=2\kappa^2 l^2 M'(0)^2 .
$$
有
$$
 \boxed{\begin{aligned}
    \|Q_{R,m;0}-\Pi_m\|_{\rm TV}&\longrightarrow0,\\
    \|Q_{R,m;s_R}-Q_{R,m;0}\|_{\rm TV}
        &\longrightarrow
          \|\mathcal L(\mathcal N+D)-\mathcal L(\mathcal N)\|_{\rm TV}.
 \end{aligned}}                                                     \tag{3}
$$
$\mathcal L$ 在这里表示概率律，总变差取事件差上确界。若 $M'(0)\ne0$，右端沿所有这些子列有共同严格正下盖，因方差多出 $\tau^2\Gamma$ 且四阶矩一致有界。因而相对熵两个方向也均有正下盖。另有[二阶得分 (1)](coin-score.md)，无需选取 $W$ 的子列，
$$
 \boxed{\quad
  \frac1{m^2 b(R)^4}
    \sum_{v\in\{\pm1\}^m}
       \frac{(\partial_s^2 Q_{R,m;s}(v)|_{s=0})^2}{Q_{R,m;0}(v)}
                          \ \longrightarrow\ 2\Gamma^2 .
 \quad}                                                             \tag{4}
$$
一阶导数都为零。若 $M'(0)\ne0$，(4) 的分子超过 $m$ 的固定正幂倍，主项在公平独立律上只用二次多项式。

## 证明位移极限

将 (1) 的每个 $P$ 减去自己的期望，得到中心化后的局部量 $\widetilde H_s$ 与平均 $\widetilde C_R(s)$。置 $A_R(X)=\int w(u)A(X)(Ru)\,du$。则
$$
 \begin{aligned}
 C_R(s)&=\widetilde C_R(s)
       +\kappa[M(-s)-M(0)] A_R(X_s)
       +\kappa[M(s)-M(0)] A_R(Y_{-s}),\\
       \|\widetilde C_R(s)\|_2&\le C R^{-3/2}
                    \qquad (|s|\le1).                              \tag{5}
 \end{aligned}
$$
第二式用[局部矩 (1)](coin-moment.md)，仅取二次即可。$Z$ 的作用是用同一枚固定读数完成中心化，门本身不需知道 $M(0)$。由 t16v [双缓冲平滑 (3)](../../20261211-tangent-uniqueness/transport/tree.md)，
$$
         A_R(X_s)=l_s X_s(R\,\cdot)(w)+O_{L^2}(R^{-\eta} b(R)).
$$
$l_s=\mathcal L_{T_s U} A\to l$，因远端逼近一致。固定物理窗的光滑换元、二点比较和 $\psi$ 的单位光滑性给
$$
       \|X_s(R\,\cdot)(w)-X(R\,\cdot)(w)\|_2
                                       \le C |s| b(R).
$$
另一层相同。于是 $\sqrt m C_R(0)\to0$ 于二次空间，$\sqrt m C_R(s_R)\Rightarrow D$。这里 $s_R$ 与 $R$ 同时变化，不用先把小量送到零后再放大。

设 $\mathcal B_m(c)$ 为均值 $c$ 的独立同分布符号串。对 $\sqrt m\,c$ 在任意固定紧区间，中点格宽 $2/\sqrt m$ 上的符号和除 $\sqrt m$ 的分布，加一个格宽的独立均匀抖动后，在总变差下与 $\mathcal N+\sqrt m c$ 一致相近。确实在任意固定紧区间，以 Stirling 展开二项质量，除格宽后为平移正态密度加 $o(1)$，两尾由二阶矩上盖。两个交换对称串的总变差等于符号和的总变差，加抖动不变，因为各格内部不交。对随机 $c$ 先限至 $\sqrt m c$ 有界，再用紧性去尾。平移正态密度混合在位移弱收敛时逐点收敛，密度积分为一，故亦在一次范数收敛。这证明 (3)。

## 与完整 C 的关系

对一条给定 $U$，若所有 $f$ 均有 $M'(0)=0$，则 $U$ 有尺度律。写 $a(s)=\|U(e^s\,\cdot)(\psi)\|_2$。取 $\Delta=-a'(0)$。上述条件是对每个 $f$，
$$
           \partial_s|_0 E\cos\big(e^{\Delta s}
                                     U(e^s\,\cdot)(f)\big)=0 .
$$
把任意固定伸缩且乘了相应常数的实窗用作新的 $f$，即得此导数在所有实数上为零。由翻号对称和特征泛函唯一性，$e^{\Delta s}U(e^s\,\cdot)$ 与 $U$ 同律。反向若该律有尺度律，则整个试验关于 $s$ 不变。

因此在 [07 的固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其上游成立的范围内，下列两项**各自**足以推出 C，且 C 成立时两项成立。

* 在每条实际切线上，对每个固定 $f$，(3) 第二行左侧在某条无穷子列趋零。可预选 $\tau=1$。
* 同样量词，(4) 求和的量在某条无穷子列至多为 $m^{1+o(1)}$。

这里的 $f$ 是特征泛函的任意测试，不需要按参数作表。该试验利用同形伸缩加各自重新定标。对整格拉伸的异形对照，已知尺度律也不会保证 $M'(0)=0$。本页只计算必要的二次放大量，尚无排除这种放大的原格上盖。

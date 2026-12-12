# 半轴二次剖面的角尾矩阵

ising-c4-02，Lacia。取伸缩不变概率的候选前提，特别用 [总动量平移](spin.md)、[质量联合](review/joint.md) 及 07 [有号上盖 (1)–(9)](../20261211-ising-c4-07-radial-comparison/wave/signed.md)。本页说明按位置分开的抛物线为何不自动只落在自旋的一侧。先对真实标量组合陈述。

## 角向极限

记 $L=-2MS/(1+M^2)$，$E(u)=\|u\|^2+\|Mu\|^2$，位置坐标 $x$，单份读数 $\rho$ 中 $w=\rho(\{x\})$。以 $\iota$ 为 [位置膨胀](high.md) 的等距嵌入，$W$ 为膨胀中的 $w$ 乘法。为免和剖面自变量混用，剖面写作
$$
 g_\pm(y)=y^2\mathbf1_{\{\pm y>0\}},\quad
 V_\pm=G(g_\pm)Z_1,\qquad
 U=a_+ V_++a_- V_- .
$$
令 $f\in C_c^\infty(\mathbb R\setminus\{0\})$，$\psi\in C([0,1])$，$a_\pm$ 实。定义位置向量
$$
      K(x)=\left[\iota\big(J_t-i\operatorname{sgn}(x)J_w\big)
                                      e^{-|x|M}\right](x)
$$
（指数只在源端乘，取值含义见下节）。下式中的 $Z$ 表 $\iota Z$。有
$$
 \boxed{\begin{aligned}
  \lim_{R\to\infty} R E\big(f(L/R)\psi((1+M^2)^{-1})U\big)
         &=\big\| f(X)\psi(W)\mathcal T\big\|^2,\\
  \mathcal T(x)&=(a_++a_-)Z(x)
            +(a_+-a_-)\operatorname{sgn}(x)(K(x)-Z(x)).
 \end{aligned}}                                                      \tag{1}
$$
这里 $X$ 是位置乘法，不是切线。两端都可按实系数取交叉项。取 $\psi=1$ 时存在 $\gamma\ge0$，对任一 $0<l<r\le\infty$ 有
$$
 \boxed{\quad \lim_{R\to\infty} R E(\mathbf1_{lR<\pm L\le rR}U)
        =\big((a_++a_-)^2 B/\pi+(a_+-a_-)^2\gamma\big)
                                          (l^{-1}-r^{-1}).\quad}    \tag{2}
$$
两个符号右侧相同。因而对有 $B>0$ 的假想反例，只测 $g_+$ 或 $g_-$ 时两个方向均须有正首项，且还可能含有 $\gamma$。

## 放开剖面的两个端点

先对 $0<\epsilon<1<T$，用实光滑截断
$$
      g_{\pm,\epsilon,T}(y)=g_\pm(y)(\chi(y/T)-\chi(y/\epsilon))
$$
代入 [质量联合稿 (7)](review/joint.md)，$\chi$ 为 [有号上盖](../20261211-ising-c4-07-radial-comparison/wave/signed.md) 的偶截断。用其末段给的实窗无平均版，或对 $\pm R$ 取长度 $R^{1/3}$ 的短平均再用 [移动慢的输入](spin.md#移动慢的输入) 撤掉平均。设 $v=R$，把输入作伸缩换元到 $Z_1$，则 $v^2G(g_{\pm,\epsilon,T})Z_v$ 对应于
$$
            \sqrt R\,G\big(g_\pm(\chi(\cdot/(RT))
                       -\chi(\cdot/(R\epsilon)))\big)Z_1 .
$$
$E_v,L_v,r_v$ 同时换为 $E,L/R,(1+M^2)^{-1}$。

大位置端 $|y|\ge RT$ 的补入在 $\sqrt R\,E^{1/2}$ 范数下花费 $O(T^{-1/2})$，由有号上盖 (2)–(3)。小位置端 $g_\pm\chi(\cdot/(R\epsilon))$ 再在 $|y|\le R^{-3}$ 截去，费用 $O(R^{-1})$。余下的二幂片 $s$ 上，有号上盖 (8) 的证明给
$$
 E\left(L G(g_{\pm,s})Z_1\right)^{1/2}
   \le C\begin{cases} \sqrt s,&s\ge1,\\ 1,&s\le1.\end{cases}
$$
这里 $g_{\pm,s}$ 指 $s$ 尺度的光滑环片，缩放后有统一半范数界。$f(L/R)$ 只看 $|L|\ge c_f R$。故除前述小费用外，小位置端的总费用至多
$$
        C_{f,\psi}R^{-1/2}\big(\sqrt{R\epsilon}+1+\log R\big).
$$
先令 $R\to\infty$，再令 $\epsilon\to0,T\to\infty$ 即可。此处内截深取 $R^{-3}$ 是为了不把 $O(\epsilon^{-1/2})$ 留到最后。

## 位置侧

对 $x>0$ 与 $g$ 支在正半轴，按 [接触 (1)](contact.md) 有
$$
       A(g)(x)=-\tfrac12\left[
        \iota (J_t-iJ_w)\left(M^3 e^{-xM}
                   \int_0^\infty e^{-My}g(y)\,dy\right)\right](x).
                                                                    \tag{3}
$$
确实 $A(g)$ 的 $Z$ 项为 $-g''(-x)Z(x)$，此处为零。按 $e^{-iq(x+y)}dq/(2\pi)$ 逆变换 $q^2 v_q$，$t$ 行的 $q^4/(q^2+M^2)$ 在正半轴给 $M^3e^{-M(x+y)}/2$，$w$ 行的 $-M q^3/(q^2+M^2)$ 给 $-i$ 倍同核。先限质量紧带可用普通分布的 Fourier 公式，再去带。膨胀后对 $x$ 取值的操作可按下法核验。在离零区间 $I$ 上对独立参数 $s$ 作波 $\iota F(s)$，只要 $F\in H^1(I;L^2(dM))$，对位置谱点在 $s=x$ 的取值由一维 Sobolev 估计在膨胀空间的 $I$ 段有界。即先在每个谱点用 $s$ 上的上确界，再对谱点积分。式 (3) 上述质量截断的右侧就在此图范数收敛，左侧可直接对 $\varphi(q)q^2 v_q$ 作支配收敛。

在 (3) 取 $g=g_{+,\epsilon,T}$ 后放开两端，括号里质量函数的额外系数 $M^3\int e^{-My}g(y)dy/2$ 趋于一且被常数控制，故极限为 $-K(x)$。负侧用反射。两个剖面的和对应全抛物线，在离零位置窗上的像为 $-2Z(x)$。核验最后一句时，把 $g(y)=y^2\chi(y/T)$ 代入 $A(g)$。$Z$ 的系数为 $-g''(-x)\to-2$，其余部分的范数按 $\int|\varphi(q)q^2|\|v_q\|dq=O(T^{-1/2})$。小端拿掉 $y^2\chi(y/\epsilon)$ 时，$Z$ 的系数在固定离零环上为零。其余部分在该环上也趋零，理由如下。

对 $\lambda=\epsilon$，$H(y)=y^2\chi(y/\lambda)$。$q^2v_q$ 的逆变换在 $x+y\ne0$ 取 (3) 的同一公式，但指数含 $|x+y|$，$w$ 项的符号用 $\operatorname{sgn}(x+y)$。在固定环 $|x|\ge a>0$ 上，$|y|\le2\lambda$ 且 $\lambda<a/4$ 时，质量函数与 $x$ 方向一次导数有 $C(M^3+M^4)e^{-aM/2}\int |H|$ 上盖。于是由同一取值论证，误差 $O_a(\lambda^3)$。这就证明两侧极限之和。注意 $T_v$ 的负号，得到 (1)。

## 带号首项

在任一侧，$Z,K$ 各自的局部平方范数测度和交叉项均为常数乘 $dx/x^2$，由 $M$ 在质量一侧、$X$ 在膨胀一侧的相反伸缩直接换元。反射将正负侧互换。设
$$
       \langle Z,Z\rangle(dx)=\frac B\pi\frac{dx}{x^2},\quad
       \Re\langle Z,K-Z\rangle(dx)=c_*\frac{dx}{x^2},\quad
        \langle K-Z,K-Z\rangle(dx)=\gamma\frac{dx}{x^2},
$$
各有效读数限定在离零紧集。由 (1) 得每个符号的模糊极限，常数分别为
$$
     (a_++a_-)^2 B/\pi+(a_+-a_-)^2\gamma
                         \ \pm 2(a_++a_-)(a_+-a_-)c_* .
$$
以光滑窗夹逼可读固定环，亦可在环上乘回有号变量。若 $c_*\ne0$，只取 $a_+=1,a_-=0$，则第 $n$ 和第 $n+1$ 个二幂阈值间的有号角矩趋于非零的 $4c_*\log 2$。这与 [07 有号上盖 (1)](../20261211-ising-c4-07-radial-comparison/wave/signed.md) 的所有阈值上盖矛盾，故 $c_*=0$。固定环的质量有统一的 $C/R$ 上界，去上端截断用二幂求和即可，得 (2)。

**限制。** 本页没有证明 $\gamma=0$，也未证明 $B=0$。其作用是把两侧角尾的实矩阵系数分开。若希望利用某单侧二次剖面的频率方向排除 $B>0$，必须控制两边共同的贡献，不能只用有号矩有界。

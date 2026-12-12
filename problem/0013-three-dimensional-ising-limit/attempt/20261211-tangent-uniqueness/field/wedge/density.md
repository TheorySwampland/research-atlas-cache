# 光锥附近的逆质量迹与正质量自由反测

用[质量比 (1)](ratio.md)和[实时间偶部](optical.md)的约定，写
$$
      L(f)=2A\ell(f),\qquad S(f)=N(f)-L(f).
$$
对这两项承认单独只有负能量图。下面先作一条实际回归平均下的计算，再作一条独立的正质量自由场反测。

## 实际轨道下已知的一项

在[质量比 (1)](ratio.md)中以 $L,S$ 替换 $N$，限定 $G$ 紧支，仍得到局部有限测度 $\nu_L,\nu_S$，并有
$$
 \boxed{\quad
    d\nu_L(u)=\frac\pi3\sqrt{1+u^2}\,du,\qquad
    \left|\nu_L(E)^{1/2}-\nu_S(E)^{1/2}\right|
            \le \nu(E)^{1/2}\le \nu_L(E)^{1/2}+\nu_S(E)^{1/2}.
 \quad}                                                            \tag{1}
$$
$E$ 是任意有界 Borel 集。确实 [$m$ 平均](../../../20261211-ising-c4-05/average.md)下迹二点为 $r^{-6}$。用质量为 $t$ 的基本解 $e^{-tr}/(4\pi r)$，Laplace 唯一性给出迹的平均质量谱 $(\pi/6)t^4dt$，逆质量平方波的平均谱便是 $(\pi/6)dt$。平面动量 $p$ 处 $L$ 的谱是将其乘上 $4A^2/(2A)$，$A=\sqrt{|p|^2+t^2}$，置 $u=t/|p|$ 即得 (1) 的首式，动量测度用 $d^2p/(2\pi)^2$。这也说明限制在任何质量比有界集后 $L,S$ 都可用普通二次向量。$S$ 的测度按同一伸缩、旋转证明，余式是三角不等式。

所以若直接寻求 $\nu([0,u])=O(u^q)$ 且 $q>1$，必须先有
$\nu_S([0,u])\sim (\pi/3)u$，且两项扣除主阶时几乎完全抵消。若相反 $\nu_S([0,u])=o(u)$，就必有 $\nu([0,u])\sim(\pi/3)u$，与[必要下盖 (2)](ratio.md)相容。

## 独立自由反测

取[高角频反测](gaussian.md)的正质量 $m$、场 $\xi$、应力和轨道平均 $64\pi^2\,dm/(3m)$。将 05 单点向量 $Q$ 取为零动量逆波的真面梯度，定义
$$
             S(f)=-2\nabla^*(fQ),\qquad N(f)=L(f)+S(f).
$$
按二阶 Wiener 混沌读，以下也给出质量比谱的可积性。此自由例满足
$$
 \boxed{\quad
 \begin{aligned}
       \nu_S([0,u])&=\tfrac{4\pi}9 u^2+o(u^2),\\
       \nu([0,u])&=\tfrac\pi3u+\tfrac{4\pi}9 u^2+o(u^2).
 \end{aligned}
 \quad}                                                            \tag{2}
$$
这里 $\nu$ 是该模型按[质量比 (1)](ratio.md)读出的测度。模型缺少严格的滑动幂和 Ising 无额外接触，差异见 05 [二次权接触差](../../../20261211-ising-c4-05/evolution/gaussian.md#二次权的接触差)。此处只检验普适线性主项可能出现的机制。

按伸缩只算 $p=(1,0)$。写 $q=(r,k)$、$E=\sqrt{|q|^2+m^2}$、$F=\sqrt{|p-q|^2+m^2}$，令 $Z=E+F$，$t=\sqrt{Z^2-1}$。在两腿 $q,p-q$ 的 Wick 乘积上，$L,S$ 的对称系数分别为
$$
        -\frac{2Zm^2}{t^2},\qquad
               \frac{m^2}2\left(\frac F{E^2}+\frac E{F^2}\right).
                                                                    \tag{3}
$$
第一项由 $\Theta=-m^2{:}\phi^2{:}$ 直接得到。第二项中，在零动量取梯度留下 $-\sqrt2 m^2/(4E^2)$ 乘未微分的场。伴随梯度造出一腿时再乘 $\sqrt2 F$，这是 $(2F)^{-1}$ 协方差的 Gaussian 分部积分。乘 $-2$ 并对称化即得。可先加正高度及紧动量截断，以下对每个有界 $t$ 区间的积分控制两个分量的二次极限。

置
$$
       x=\frac{E+r}{Z+1},\qquad z=x(1-x),\qquad
       m=t\sqrt z\sin\varphi,\quad k=t\sqrt z\cos\varphi.
$$
$0<x<1$，$0<\varphi<\pi$。由两腿质量壳可得
$$
       E=x+(Z-1)/2,\quad F=1-x+(Z-1)/2,\quad
       r=(1+(2x-1)Z)/2,\quad m^2+k^2=zt^2 .
$$
固定 $m,k$ 时 $dr/(EF)=dx/(zZ)$，随后固定 $x$ 用极坐标给
$dk\,dm/m=\sqrt z\,dt\,d\varphi/\sin\varphi$ 作为正测度。将 (3) 分别写成 $\sin^2\varphi$ 乘以
$$
          n_L=-2Zz,\qquad
          n_S=\frac{t^2 z}2\left(\frac F{E^2}+\frac E{F^2}\right).
$$
混沌二次范数给 $2/(4EF)$，动量积分有 $(2\pi)^{-2}$，再用
$\int_0^\pi\sin^3\varphi\,d\varphi=4/3$，所以对 $W=L,S,N$，
$$
        \frac{d\nu_W}{dt}
               =\frac{32}{9Z}\int_0^1 n_W^2\,\frac{dx}{\sqrt z},
               \qquad n_N=n_L+n_S,\quad\nu_N=\nu .
                                                                    \tag{4}
$$
例如 $\int_0^1 z^{3/2}dx=3\pi/128$ 给 (1) 的首式。$t\ge2$ 时 $E,F=Z/2+O(1)$，对称和的奇次项抵消，$n_S=2Zz+O(z/Z)$。故 $\nu$ 在无穷远可积。

最后令 $0<t<1$。$x\le1/2$ 时有 $n_S\le C t^2 x/(x+t^2)^2$，故 $|n_L n_S|\le C t^2$，对另一半对称。取 $x=t^2 y$，
$$
                 n_S\longrightarrow\frac{y}{2(y+1/4)^2}.
$$
由上述上盖，$t^{-1}\int_0^1 n_S^2 dx/\sqrt z$ 的极限是
$$
           2\int_0^\infty\frac{y^{3/2}}{4(y+1/4)^4}\,dy
                         =\frac\pi4 .
$$
将此式与交叉项上盖代回 (4) 即得 (2)。这里 $S$ 在二次阶的质量全来自 $x$ 或 $1-x$ 为 $t^2$ 量级的两端，$L$ 在一次阶的质量则可由固定内段穷尽。

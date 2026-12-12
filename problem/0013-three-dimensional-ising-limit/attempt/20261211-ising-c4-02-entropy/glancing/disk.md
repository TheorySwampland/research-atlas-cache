# 复热时间圆盘上的整场固定判据

Lacia，ising-max-02。每条实际切线上单独计算，题定临界模型，增广网。用[热传递 (1)](evolution.md)（Git blob d50611164e50）、[磁点支撑][mass]、[固定点识别](jet.md#唯一性只用算子核上的递推)（9cc0e3f154b8）、[固定时的长度表示](test.md#伸缩固定时可达)及各自候选前提。与 t16w [过去尺度上盖 (3)–(5)][upper]和 03 [整锥外函数 (1)][outer]的思路有关。以下只取一枚内部热磁波的正长度指数矩，不用整锥标准假设。

## 单值判据

省去 $X$ 下标，$H=M^2,\ Q=\Lambda^2,\ U(t)=J_X[e^{-t m^2}],\ n(t)=\langle\Phi,U(t)\rangle$。固定 $t>0$，$s=1/(2\sqrt t)$，$W_s=e^{Q/(8t)}U(t)$。用 $\langle\cdot\rangle_\theta$ 表归一化角平均。则
$$
 \boxed{\begin{aligned}
   D_X(t)&=\left\langle\log n(t|1-e^{i\theta}|^2)\right\rangle_\theta
                       -\log\|W_s\|^2\ \ge0 ,\\
   D_X(t)&=0\qquad\Longleftrightarrow\qquad
                           X\text{ 的磁场全律伸缩协变}.
 \end{aligned}}                                                       \tag{1}
$$
故只要在所有实际切线各取一个可不同的正时间达到等号，即得[整格距的 C](family.md#全格距混合矩及正归一化)。有幂界和连续性，$D_X(t)$ 在实际紧族上共同有界且随 $(X,t)$ 连续，换单位按 $t$ 的平方根。判据中正号积分只测二点，负号积分用磁波的**一次**长度谱分布。未证明取等。

## 解析列

对 $|w|<1$，令
$$
       F_t(w)=\exp\left(\frac{1+w}{1-w}\frac{Q}{8t}\right)
                                         U(t(1-w)).
$$
这是通常 Hilbert 空间值全纯函数，连续至除 $1$ 以外的闭盘。其边界上
$$
      \|F_t(e^{i\theta})\|^2=n(t|1-e^{i\theta}|^2)
                                      \qquad(\theta\ne0\bmod 2\pi).  \tag{2}
$$
因为长度乘子在该处为相位。要用外函数必须控制盘内的增长。写 $z=(1-w)^{-1},\ a=\Re z\ge1/2$。对热波用实时间核
$$
       (z/(4\pi t))^{1/2}e^{-z l^2/(4t)}
$$
的余弦积分。把时间轴按宽 $\epsilon=(1+a)^{-1}$ 作光滑偶分片，中心 $l=k\epsilon,\ k\ge0$，支于 $||l|-k\epsilon|\le\epsilon$。每片变换为偶 Schwartz 质量窗，长度上端 $(k+1)\epsilon$。两次分部及质量两端幂给普通范数上盖
$$
    C_t(1+|z|)^N(1+k\epsilon)^N
                 \exp\big(-a(k-1)_+^2\epsilon^2/(4t)\big)
$$
其中 $N$ 可固定。乘正权后指数加上 $(a-1/2)(k+1)^2\epsilon^2/(4t)$，总和至多 $C_t-c_t(k\epsilon)^2$，因为 $a\epsilon\le1$。于是 $\|F_t(w)\|\lesssim_t (1+|z|)^{N+1}$。也可先在每个紧 $z$ 片用共同的小分片，逐片全纯并在紧集一致收敛，或在长度紧测试上确认全纯再用局部有界。$(1-w)^L F_t(w)$ 在 $L$ 充分大时连续至闭盘且在一点为零。

令 $g_t$ 为以下标量外函数，$g_t(0)>0$，
$$
        \log g_t(w)=\tfrac12\left\langle
              \frac{e^{i\theta}+w}{e^{i\theta}-w}
                      \log n(t|1-e^{i\theta}|^2)
                              \right\rangle_\theta .
$$
积分可取，因为 $\log n$ 在该圆上至多一个对数奇点。$I_t=F_t/g_t$ 在开盘是解析收缩，边界几乎处处模一。确实任取单位测试，对 $(1-w)^L F_t$ 的标量配对应用对数的次调和上盖，右端的 $L\log|1-e^{i\theta}|$ 项按 Poisson 正好还原 $L\log|1-w|$。不需假设原来未加窗的解析列已在 Hardy 空间。因 (2) 可积，$g_t$ 及 $F_t$ 也都在二次 Hardy 空间。特别
$$
          D_X(t)=-\log\|I_t(0)\|^2,\qquad
           \sum_{j\ge1}\|[w^j]I_t\|^2=1-e^{-D_X(t)} .               \tag{3}
$$

## 一个内点的取等

若 $D_X(t)=0$，以 $I_t(0)$ 作测试，最大值原理迫使 $I_t(w)$ 恒为同一个单位向量 $v$。于是对所有 $0<a<2t$ 有
$$
          U(a)=p(a)e^{-(1/(4a)-1/(8t))Q}v,
             \qquad p(a)=g_t(1-a/t)>0 .
$$
令 $L(x)=\langle v,e^{-(x-1/(4t))Q}v\rangle$，$x>1/(4t)$。对 $a,b\in(0,2t)$ 有
$$
      n(a+b)=p(a)p(b)L(1/(4a)+1/(4b)).
$$
取对数再交叉求导，$y=a+b,\ x=1/(4a)+1/(4b)$，得
$$
       y^2(\log n)''(y)=x^2(\log L)''(x).
$$
在 $a\ne b$ 时 $x,y$ 独立变化，故两端解析延拓后各为常数 $\delta$。于是 $n(y)=C e^{c y}y^{-\delta}$，由滑动幂得 $c=0,\ \delta_-\le\delta\le\delta_+$。$d\rho_X(m)=m^{2\delta-1}dm/(2\pi\Gamma(2\delta))$ 由 Laplace 唯一性及 $K_X(1)=1$。

令 $a\uparrow2t$，由强连续及范数可知 $p(2t)=\|U(2t)\|,\ v=U(2t)/p(2t)$。固定 $0<a<2t$，对
$U(a)=(p(a)/p(2t)) e^{-(1/(4a)-1/(8t))Q}U(2t)$
用磁点 $\Phi$ 取值。磁点在质量一阶图对偶，光滑长度乘子在零处的值可直接取出，由[点源消去](jet.md#点源图和方程)或用短余弦窗趋近。故 $p(a)/p(2t)=n(a)/n(2t)$。对 $a$ 求导得
$$
                 Q U(a)=4a(\delta-aH)U(a).
$$
此式对全部 $a>0$ 由解析性成立，可先用 $Q$ 的紧带测试。于是按[磁预解方程 (5) 后](jet.md#唯一性只用算子核上的递推)得到真实长度对单磁的参考 Hankel 表示及整场固定。也可用[普通共线 (1)](ordinary.md)，因所有磁热波落在 $v$ 的长度标量闭包中，两个预解波共线且第一个在 $v$ 的支撑内几乎处处不为零。后一断言用延拓到全正时间的热公式和正积分。

反向在固定时，真实长度上 $U(a)$ 为固定参考方向乘常数倍 $a^{-\delta}e^{-Q/(4a)}$。由此 $F_t(w)=(1-w)^{-\delta}W_s$，且 $\|W_s\|^2=n(t)$。$\langle\log|1-e^{i\theta}|\rangle_\theta=0$ 即给取等。连续性用实际紧族上共同的热波分片及 $\log n$ 的两端幂支配，一致有界由换单位。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[upper]: ../../20261211-conformal-locality/escape/length/upper.md
[outer]: ../../20261211-ising-c4-03-even-channel/support/outer.md

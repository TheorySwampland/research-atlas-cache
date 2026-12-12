# 两根光向动量上的输运方程

沿用[穿过带边 (1)](crossing.md)及[低质量带 (1)](narrow.md)的记号。新输入为 05 [单光坐标 (1)][half]及其[纵向改进 (2)][axis]，包括它们对全体实际切线的半范数上盖。只用上盖，不用该稿的极限等式。另用 t16v [推进配对 (2)][boost]及[水平指数矩 (1)–(3)](tube.md)。以下均按候选前提。

$A$ 为物理能量，$P$ 为一根水平动量，$k$ 为另一根水平动量。令
$$
       N=(A+P)/2,\qquad B_-=A-P,\qquad
       2NB_-=M^2+k^2 ,
$$
其中 $M$ 为物理质量。仍以 $v$ 表半径一的单位首态，$(A+Q)v=\lambda v$，$Q=D^*|y|^2D$，$a=\lambda/2$。两个小参数取 $0<s\le t\le1$，$\ell=\sqrt{st}$，$\theta=1-s$，以下只须 $s<1/2$。$f$ 为支在正半轴紧段的光滑实窗，$g_0$ 为实光滑紧支横窗，在原点附近等于一。

## 质量窗

固定非负非零 $w\in C_c^\infty((1,2))$，定义
$$
       d(z)=c_w\int_1^2 w(b)\exp[-(z+b)^{1/4}]\,db,\qquad d(0)=1 .
$$
取主值分支，按 05 [全纯窗][hol]，上下半面各自到边界光滑及快降，近非负半轴两边相同。这里各阶导数可移给 $w$。允许取 $D_0(z)$ 为 $d(z)$ 乘任一固定实多项式。后文的微分中只需再乘 $z$。对 $z\ge0$ 有
$$
            D_0(z)=\int_0^\infty \chi(u)e^{-uz}\,du,\qquad
             \int_0^\infty\chi(u)\,du=D_0(0),                      \tag{1}
$$
其中 $\chi$ 在零处无限阶消失，在无穷远指数快降。确实在虚轴作 Fourier 反演，将
$\int_{\Re y=c}D_0(y)e^{uy}\,dy/(2\pi i)$
在 $c\ge0$ 间移动。任意固定次幂乘子后仍在竖线上以 $\exp(-c'|y|^{1/4})$ 上盖，故 $u<0$ 时向右送到无穷给零，反演密度光滑。再把积分线移到 $c=-1/2$ 给正端上盖。由反演或移线后在竖线反演得 (1)。

## 两侧表示和位置权

令 $x=sN,\ z=tB_-,\ y=\ell k$ 为三个对易乘子，
$$
    \psi_{s,t}= f(x)D_0(z)g_0(y)\xi(0),\qquad
    Z_s=e^{\theta P}v .
$$
$\xi(0)$ 为单磁点分布波。关键的一致估计是
$$
 \boxed{\qquad
        \|\psi_{s,t}\|\le C g_X(\ell),\qquad
        \|Q^{1/2}\psi_{s,t}\|\le C\sqrt t\,g_X(\ell).
      \qquad}                                                       \tag{2}
$$
第一式可在壳上直接积分。以 $\ell$ 作长度单位，提出 $g_X(\ell)$，在新单位中用 05 的光动量 $a'=(A-P)/\sqrt2,\ b'=(A+P)/\sqrt2$。于是波是
$$
        f(\epsilon b'/\sqrt2)D_0(\sqrt2 a'/\epsilon)g_0(k),
                          \qquad \epsilon=\sqrt{s/t}.
$$
这恰为固定测试波 $f(b'/\sqrt2)D_0(\sqrt2 a')g_0(k)$ 向正 $P$ 的推进，真空点本身为 Lorentz 标量。固定波沿 $a'$ 采用上下两种边界值，得到两份实时间 Schwartz 测试，在 $u$ 一正一负的半空间分别支撑，且在正能量谱上完全相同。这里 $f,g_0$ 紧支保证其它两变量的快降，$a'$ 的支撑对应由半面解析及移线给出，如 05 [单侧表示][hol]。使用 05 [单光坐标 (1)][half]的横向和[纵向改进 (2)][axis]，把两种表示作两槽，得在新单位下 $Q$ 的期望至多 $C/\epsilon$。换回长度单位另乘 $\ell$，故是 $C t$，证 (2)。无需把普通磁点波假定为双楔局域。

## 精确的微分

写
$$
       W(s,t;f,D_0)=s^a\langle\psi_{s,t},Z_s\rangle,\qquad
       L(s)=s^a g_X(\sqrt s)\|Z_s\|.
$$
$g_X$ 始终为单磁二点的平方根，不与横窗 $g_0$ 混用。以 $\mathcal D=t\partial_t-s\partial_s$ 保持 $st$ 不动，略去相同的 $s,t$，有
$$
 \boxed{\begin{aligned}
  2\theta\,\mathcal D W(f,D_0)
      ={}&\lambda s W(f,D_0)-s W(x f,D_0)
          -\frac{2s-3s^2/2}{t}W(f,zD_0)\\
        &-s^a\langle Q^{1/2}\psi_{s,t}, Q^{1/2} Z_s\rangle .
 \end{aligned}}                                                     \tag{3}
$$
末项有上盖
$$
             C s^a\sqrt t\,g_X(\ell)\|Z_s\|
                  \le C t^{(1-\beta)/2}L(s),\qquad
             L(s)\le C s^{-(\beta-1/2)/2}.                         \tag{4}
$$
确实按本征式实部，$(1-\theta^2)\|A^{1/2}Z_s\|^2+\|Q^{1/2}Z_s\|^2=\lambda\|Z_s\|^2$，用 (2) 即得。最后的粗界用[指数矩 (3)](tube.md)和滑动幂。

核对微分。$J$ 为相应的自伴推进，按 $J u_\tau=i\tau P u_\tau$ 的符号，
$$
     J\psi_{s,t}=i[-x f'(x)D_0(z)+f(x)zD_0'(z)]g_0(y)\xi(0).
$$
这是对磁点施加实 Lorentz 推进后分别按相反权变化 $N,B_-$，而 $k$ 固定。导数可在磁波二次空间按 (2) 的第一项取，因 $x$ 在固定正紧段，$D_0$ 快降。与 $( (1-\theta^2)A+Q+2i\theta J-\lambda)Z_s=0$ 配对。$J$ 移到第一槽后复共轭，产生 $2\theta[-x f'D_0+f zD_0']$。在 $\mathcal D W$ 中另有 $-a W$ 和 $sP$，所以要换入的剩余能量乘子为
$$
        (1-\theta^2) A-2\theta sP
                   =s^2 P+(2s-s^2) B_-
                   =s x+(2s-3s^2/2)z/t .
$$
这给 (3)。所有等式对固定 $s,t$ 在型域或通常的二次空间中计算。测试波在 $J$ 的算子域且有位置二次矩，可用[推进配对][boost]在共同核上的证明，或按 [05 真面单磁能量][spin]的磁角表示对平滑波计算。具体地，$Z_s$ 在最大型域，在 $B$ 算子域中取逼近。该域上 $J$ 的位置型一致，由刚体预测核定出。对每份逼近把 $J$ 移给 $\psi_{s,t}$ 的真 Lorentz 生成元，再用型连续性即可。

式 (3) 右侧的 $s/t$ 项不能只用 $W$ 的粗范数界支付。下一页[沿双曲线](hyperbola.md)以有限次代入解决。

[half]: ../../20261211-ising-c4-05/energy/half.md
[axis]: ../../20261211-ising-c4-05/energy/radial.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[hol]: ../../20261211-ising-c4-05/energy/holomorphic.md
[spin]: ../../20261211-ising-c4-05/boost/spin.md

# 低于等虚度的两岸差

本端 ising-c2-08，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，允许随列变化。本页与 t16x 同时考虑同号边值，补其[两岸差 (1)–(6)][gap]在 $0<d<1$ 的版本。使用其中的半阶保图、[异带任意转移 (7)][negative]和[磁探测器 (2)、(5)][energy]及其原候选前提。只证明两槽型差，不由此推断剖面共轭后还保留法向间隙。

## 输入与结论

沿用[调制 (1)、(5)][beat]的规范，$K=R=q$，相位 $a u+bv-ky$，$2ab=M^2+k^2$。令 $I\Subset(0,1)$，$\chi\in C_c^\infty(I)$ 实有号，
$$
  F(z)=\int\frac{\chi(d)}{d+z}\,dd,\qquad
  m^\sigma(\alpha,\gamma)
    =F\big(2(\alpha-i\sigma0)(\gamma-i\sigma0)/q^2-1\big).
$$
$\alpha,\gamma,\kappa$ 为磁场的有号转移。$T^\sigma$ 是用此乘子作用于横窗 $e^{-i\epsilon q y} f(y)$、纵窗 $\delta_0$、法窗 $\delta_0$ 的磁型，$\epsilon=\pm1$，$f$ 固定光滑紧支。$H=H_{\exp(i\epsilon q y)}$。两岸差 $\Delta T=T^+-T^-$ 只读
$$
        2\alpha\gamma/q^2\in 1-I
$$
且乘子等于 $2\pi i\,\operatorname{sgn}(\alpha)\chi(1-2\alpha\gamma/q^2)$。这是同号的乘积边值，因切口内 $\alpha,\gamma$ 同号。若另加未调制磁导数校准项，其乘子仍取[实核 (1)][real]的反号边值，沿用原估计即可。

任给 $0<\nu<1/20$，存在固定 $m,n$，使
$$
 \boxed{\quad
   \|P H\Delta T P\|+\|P\Delta T H P\|
     \le C_{I,\nu}(1+L)^m \|\chi\|_{C^n}\|f\|_\infty q^{-\nu},
   \quad P=\mathbf1_{\{a\le q^{3/2},\, b\le L\}},
   \quad 1\le L\le q^{1/4}.
 \quad}                                                            \tag{1}
$$
常数另依赖横支撑的直径。余弦、正弦和相应伴随均可用。若只需 $(1+a+b)^{-j}$ 两端夹取，充分大的固定 $j$ 也给 (1) 的余幂，无 $L$ 因子。可用实窗将 $d$ 限到宽 $q^{-\tau}$，$\tau$ 取足够小，常数的固定阶损失按 $q^{(n+1)\tau}$ 支付。

## 斜时间轴

对 $P H\Delta T P$ 只取与 $H^*P$ 配对的中间带，另一顺序取伴随。中间槽的 $b\le L$。原带 $|k|\le\sqrt{2Lq^{3/2}}$，而 $H^*$ 使 $k$ 平移 $\pm q$。所以中间到输入的横转移 $\kappa/q$ 距某个固定的 $\pm1$ 至多 $Cq^{-1/8}$。因 $\alpha\ge-q^{3/2}$ 且 $|\alpha|\ge c_I q^2/L$，只需 $\alpha>0,\gamma>0$。对 $\gamma\asymp G,\ 0<G\le 2L$ 光滑二幂分片，置 $Q=q^2/G$，则中间 $a\asymp Q$。所有这些限制都可用留余量的光滑转移窗，原两端和中间的谱投影仍在。

取
$$
      (\alpha',\gamma',\kappa')=(\alpha/Q,\gamma/G,\kappa/q).
$$
在这三变量上取固定的紧支转移窗，对 $\kappa'$ 只需在所用符号的单位点附近为一。选其支撑使
$$
         (\kappa')^2-2\alpha'\gamma'\ \ge\ c_I>0,
       \qquad \alpha',\gamma'\in[c_I,C_I].                          \tag{2}
$$
这用到虚度的正下界。每个这样的转移都存在严格正类时能量
$$
          D'=b'+c\,a'-t k',\qquad c>t^2/2
$$
使 $\gamma'+c\alpha'-t\kappa'<0$。确实先取 $t=\kappa'/\alpha'$，$c=t^2/2$，值为 $-((\kappa')^2-2\alpha'\gamma')/(2\alpha')$，再略增 $c$。紧性给固定有限分片和共同下降间隙。以下逐片用此能量，横平移仍沿**原**横轴，故探测器空间分离不变。原输入的 $a'\le Gq^{-1/2}=o(1)$，$b'\le L/G$，正谱给 $D'\le C(1+L/G)$。

## 各纵带费用

记 $\Delta T_G$ 已取所需中间带。原[两岸差 (2)–(3)][gap]的证明不读 $\gamma$ 符号，给
$$
 \begin{aligned}
   \|\mathbf1_{a\asymp Q} H^* P\|
       &\le C(1+L)^m\min(1,\sqrt G),\\
   \|\Delta T_G P\|
       &\le C(1+L)^m Q^{\delta/2},
                   \qquad \delta=\beta-\tfrac12<\tfrac14 .          \tag{3}
 \end{aligned}
$$
第二行略去了 $\|\chi\|_{C^n}\|f\|_\infty$，下同。具体先取一枚在 $|\gamma|\le L$ 为一的纵频窗，异带上盖只取已调制的横窗二次范数，剩余紧乘子在 (2) 的坐标上取逆 Fourier 的一次范数，按平移共轭作用，费用与 $G$ 无关。取 $G\le q^{-4/5}$ 时，乘积求和至多 $C(1+L)^m q^{\delta-(2/5)(1-\delta)}$。

在 $G>q^{-4/5}$ 用[两岸差 (5)][gap]的换元，长度单位 $1/q$ 加纵推，所得磁窗为
$$
       \frac{g_X(1/q)}{q}
           \int_{q\,\operatorname{supp} f}
                  f(x/q)e^{-i\epsilon x} B(x)\,dx .                 \tag{4}
$$
$B(x)$ 是相应转移片的共同 Schwartz 磁场的横平移。$B$ 按所选 $D'$ 降频，$B^*$ 在原输入上恰为零，因 $a'$ 会降过零。对任一原输入单位向量 $w$，由[磁探测器 (5)][energy]得
$$
          \int \|B(x)w\|^2\,dx \le C(1+L/G)^{1+2\beta/3}.
$$
将 (4) 范数平方按 $|x-x'|\le q^{2\varepsilon}$ 及其余处分开。近处由上式多付 $Cq^{2\varepsilon}$。远处交换后只有交换子，配对上盖为 $C_j(1+L/G)^{2\beta/3}(1+|x-x'|)^{-j}$，由同一探测器稿的空间截断证明。固定 $j>1+1/(2\varepsilon)$ 即可付积分长度 $O(q)$。涉及的 Schwartz 半范数均可由固定阶的 $\chi$ 导数控制。故
$$
    \|\Delta T_G P\|
        \le C_\varepsilon (1+L)^m q^{\beta-1+\varepsilon}
                           \max(1,G^{-1/2-\beta/3}).                \tag{5}
$$
再乘 (3) 首行，小于一的带只付 $q^{4\beta/15}$，更大的带数可用 $1+L$ 吸收。总指数 $\beta-1+4\beta/15+\varepsilon<-1/20+\varepsilon$。固定 $\varepsilon<1/20-\nu$ 得 (1)。

有界 $q$ 或外腿任一超过 $q^{1/4}$ 时，以[实核稿][real]的矩形分段同样处理同号两岸，因 $1-I$ 离零，光滑边值在实轴的每一固定阶上界只付 $\chi$ 的固定阶范数。用剖面半阶保图得到整型至多固定 $q$ 幂的粗界，再提高两端普通图阶吸收高带。原余幂可保留。此论证先在真实两槽之间，未在复角参数上主张精确对易。

[gap]: ../../20261211-ising-kac-fold/mirror/gap.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
[energy]: ../../20261211-ising-kac-fold/mirror/energy.md
[beat]: ../../20261211-conformal-locality/light/beat.md
[real]: ../../20261211-ising-kac-fold/mirror/real.md

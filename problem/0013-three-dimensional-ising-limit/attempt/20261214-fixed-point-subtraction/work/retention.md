# 一份实空间距离控制完整二阶差

仍对[同一枚薄窗](readout.md)工作。接 07 [预解变分 (3)、核 (5)][kernel]、11 [精确滞留指数][old]、12 [嵌套实空间的模轨道 (2)][orbit]。这里直接估算[相对熵的二阶差](positive.md)。不需要负模能量的高次矩，两个被测区都允许贴住条件区。代价是只估指定向量的响应，没有估完整条件互信息。

## 1　抽象估计

设 $V\subset M$ 是标准实子空间，$S$、$\Delta$ 表各自的 Tomita 算子、模算子，$R_L(p)=(1+p\Delta_L)^{-1}$。给 $\xi\in V$，令
$$
 \begin{aligned}
  d(s)&=\operatorname{dist}_{\mathbb R}
                    (\Delta_M^{-is/(2\pi)}\xi,V),\\
  \chi&=\int_0^\infty\langle\xi,(R_M(p)-R_V(p))\xi\rangle
                                               \frac{dp}{p(1+p)} .
 \end{aligned}
$$
对开域 $D\subset N$ 的外侧自伴输入，取 $M=K(D')$、$V=K(N')$，$K$ 是自伴元真空向量的实闭包，撇号表代数交换子。由 $\Delta_{D'}=\Delta_D^{-1}$，换元 $p\mapsto1/p$ 即得原来的 $\mathcal E$。本页的 $V,M$ 均在外侧。

有
$$
 \boxed{\quad
        0\le\chi\le \frac12\int_{\mathbb R}
                          \frac{d(s)^2}{\sinh^2(s/2)}\,ds .
       \quad}                                                       \tag{1}
$$
若 $d(s)=0$ 于 $|s|<b$，则 $\chi\le 4\|\xi\|^2/(e^b-1)$。特别，只需在单个向量上有实空间滞留。若滞留非精确，仍可在 $[-b,b]$ 之外用此尾上盖。零点附近 (1) 右端可能无穷，[有限时间稿](finite.md)会另外去除零点邻域。

## 2　证明

用内积右线性的 $\mathcal H\oplus\overline{\mathcal H}$，置
$$
    J_{L,p}w=(w,\sqrt p\,\overline{S_Lw}),\qquad
    P_{L,p}=\operatorname{proj}\operatorname{ran}J_{L,p}.
$$
这里 $J_{L,p}$ 是复线性图映射。由 $P_{L,p}(\xi,0)=J_{L,p}R_L(p)\xi$、图嵌套和勾股，预解差二次型恰为 $J_{M,p}R_M(p)\xi$ 到小图的距离平方。取 $p= e^l$，用无权小图中的最佳逼近再把次槽乘 $\sqrt p$，代价至多 $\max(1,p)$。除以 $1+p$ 积分即有
$$
  \chi\le \int_{\mathbb R}
            \|(1-P_{V,1})J_{M,1}R_M(e^l)\xi\|^2 dl .
$$
记 $G=(1-P_{V,1})J_{M,1}$。Fourier 核在大图范数下给
$$
     G R_M(e^l)\xi=
          \frac i2\operatorname{pv}\int_{\mathbb R}
          \frac{e^{itl}}{\sinh(\pi t)} G\Delta_M^{it}\xi\,dt.        \tag{2}
$$
常数项因 $G\xi=0$ 而消失。具体可对称截去零点并在无穷处截断，标量乘子一致有界，因正弦积分有共同上盖，谱定理在 $1+\Delta_M$ 权下给逐 $l$ 的图收敛。又对任意 $v\in M$，
$$
                  \|Gv\|^2=2\operatorname{dist}_{\mathbb R}(v,V)^2 .
$$
确实无权图在 $(u,\bar w)\mapsto(w,\bar u)$ 的反酉下不变，$(v,\bar v)$ 的小图投影仍被其固定，故投影的两槽由同一枚 $V$ 中向量给出。

若 (1) 右侧有限，则 (2) 的截断在 $L^2(dl)$ 有极限，由逐点极限识别。Plancherel 给
$$
       \int\|G R_M(e^l)\xi\|^2 dl
         =\frac{\pi}{2}\int
             \frac{2d(-2\pi t)^2}{\sinh^2(\pi t)}dt ,
$$
即 (1) 的常数。尾项用 $d\le\|\xi\|$ 并显式积分。这里小图先在无权图中投影，因而得到上界。没有把不同 $p$ 的最佳逼近当作同一个向量。

## 3　两端同时贴住平直楔

取 12 [横向楔][wedge]的 $W=\{x>|t|\}$，条件代数 $B=\mathcal M(W)'$。两端 $P,Q$ 在楔内，分别支在 $0<x\pm t<a$ 和 $0<x\pm t<c$ 的片内，横向距离至少 $L$，$\ell=L^2/(ac)>2$。设 $B\vee Q$ 标准。则对**所有** $\xi\in K(P)$，
$$
    \int_0^\infty \langle\xi,
             (R_{B\vee Q}(p)-R_B(p))\xi\rangle\frac{dp}{1+p}
                   \le \frac{4\|\xi\|^2}{e^{\operatorname{arcosh}(\ell/2)}-1}.
                                                                    \tag{3}
$$
事实上 $M=K(\mathcal M(W))$，$V=K((B\vee Q)')$。对快度 $|s|<\operatorname{arcosh}(\ell/2)$，推进后两片负间隔平方至少为 $L^2-2ac\cosh s>0$。由楔模作用及局域性，整份 $K(P)$ 在此时段内被送进 $V$。用 (1) 即得。无探针矩阵阶数和接触距离的因子。对原始量子条件互信息，12 的[缓冲结论 (1)][wedge]仍有其缓冲要求，本式不移除此条件。

## 4　固定的场上何时离开

回到[同一枚磁窗 (1)–(7)](readout.md)，$D=D_r,\ N=N_{\lambda,L}(r)$。取 $\epsilon\le c_0\lambda^2$。$\xi=\xi_{\lambda,\epsilon}(r)$ 属于 $K(N')$，因为[贴锥窗 (3)](mantle.md)的内逼近能把 $N$ 的紧含菱形放入中盘与第二窗生成的代数，第一窗与两者类空。也可对 $L$ 内穷尽。若实际场已有全律伸缩固定性，存在常数 $c_1>0$ 使
$$
          d(s)=0\qquad (|s|\le\log(c_1/\epsilon)).                 \tag{4}
$$
常数在足够小的 $\lambda$、正紧半径段及所有有限 $L$ 上一致。

只在这一支用[反演 (3)–(4)](inversion.md)及[移动极点 (7)](readout.md)。中盘变为 $W=\{u<0<v\}$，$N$ 变为 $W(f)$，$0\le f\le C\lambda^2$。第一窗在 $u>0>v$，$|v|\le C\epsilon/\lambda^2$，横坐标与 $\operatorname{supp}f$ 有共同正距 $c$。模推进保持横坐标，两光坐标各至多放大 $e^{|s|}$。故 $c_1$ 足够小时，推进后对每个 $z\in\operatorname{supp} f$ 有
$$
                  |v| f(z)<c^2\le (y-z)^2 .
$$
对支撑外用 $u>0$ 即可。由[平直剖面的类空补 (2)][profile]，这批点仍在 $W(f)$ 的类空补内。这里先在分母严格正的原窗作酉搬运，推进后只在新标架用局域性，无需再把外区跨极点搬回。此即 (4)。

于是 (1) 和[磁窗方差](packet.md)亦给 $E_X\le C\epsilon n_X(\epsilon)/\lambda$，独立于[平面二阶矩上盖](planar.md)的证明。原条件盘的真实模酉只在已固定端按几何计算。其它切线上的非零信号能否只出现在模时间趋于无穷或趋于零时，见[有限时间稿](finite.md)。

[kernel]: ../../20261211-ising-c4-07-radial-comparison/cone/modular.md
[old]: ../../20261212-ising-11-scale-rigidity/cone/retention.md
[orbit]: ../../20261212-ising-12-scale-flow/cone/orbit.md
[wedge]: ../../20261212-ising-12-scale-flow/cone/wedge.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md

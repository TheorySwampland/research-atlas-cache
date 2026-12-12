# 长热时点的另一端模谱与远荷恒等式

继续用[盘外点 (1)–(4)](outlet.md)和[长热时 (1)–(2)](thermal.md)所用的真实增广单位盘、真空和候选前提。$\Delta$ 为盘模算子，$L=\log\Delta$，$K(r)$ 为轴距一二点归一的磁核，$\psi_T=\Psi(iT)$ 为时间轴热磁波。以下对模谱的估计是 02 [中心谱尾 (2)][edge]的负端证明在变热时 $T$ 上保留一致常数。另用 t16w [单磁谱 (1)][spectral]、03 [局域磁荷 (3)、(5)][charge]。$\alpha,\beta$ 为共同的严格滑动幂，$1/2<\alpha\le\beta<3/4$。

## 临界角以内的上盖

$T\ge1$ 时，对任意 $u\ge0$，
$$
 \boxed{\qquad
      \|{\bf1}_{\{L\ge 2\pi u\}}\psi_T\|^2
        \le C K(T)(1+u/T)^{2\beta-1}e^{-4u\arctan(1/T)} .
              \qquad}                                               \tag{1}
$$
记 $p_T^*=\arctan(1/T)/\pi$。因而每个 $m\ge0$ 和 $0\le p<p_T^*$ 有
$$
    \|(1+L_+/T)^m\Delta^p\psi_T\|^2
            \le C_m K(T)\,(1-p/p_T^*)^{-2\beta-2m} .               \tag{2}
$$
这里 $L_+=\max(L,0)$。固定 $T<1$ 时仍有 $0<p<p_T^*$ 的入域，不要求 (1)–(2) 的常数在该段一致。本页称临界角只指这里使用的开端点，没有证明其外必不入域。

为证 (1)，仿[中心谱尾稿][edge]取
$$
       O(w)=\left(\frac{w-1}{w+1}\right)^{-iu},\qquad
       f(t)=\frac{T}{\pi(T^2+t^2)}
                     \left|\frac{t-1}{t+1}\right|^{-iu}.
$$
比值辐角取 $(0,\pi)$，$O(iT)=e^{2u\arctan(1/T)}$。将 $f$ 限到 $|t|<1$ 或 $|t|>1$ 记为 $f_I,f_O$。写 $\xi_h=\int h(t)\Psi(t)\,dt$，于时间轴谱空间即 $\int h(t)e^{itE}\,dt$。上半平面取留数得
$$
      e^{2u\arctan(1/T)}\psi_T
                       =e^{\pi u}\xi_{f_I}+\xi_{f_O}.              \tag{3}
$$

说明 (3) 右边所需的统一费用。时间轴谱权 $S(E)$ 满足
$$
   S(r)\asymp K(1/r)/r,\qquad
   S(E)\le C S(r)(1+E/r)^{2\beta-1}.
$$
因此一个时域窗若二次范数 $\le M$ 且一阶导数二次范数 $\le Mr$，则其时间轴波及共轭窗波的二次范数均至多 $C M\sqrt{S(r)}$，由 Fourier 二次等式。对 $f_I,f_O$ 分带。

* 距 $\pm1$ 为 $h\ll1$ 的光滑二幂带，取 $M=C\sqrt h/T$、$r=(1+u)/h$。每带的波范数平方除以 $K(T)$ 至多
$$
          C h^{2-2\beta}T^{4\beta-3}(1+u/T)^{2\beta-1}.
$$
在其余有界段直接取 $h=1$ 即可。
* $2\le b\le T$ 的 $|t|\asymp b$ 带取 $M=C\sqrt b/T,\ r=1/b+u/b^2$。同一比值至多
$$
          C(b/T)^{3-4\beta}(1+u/T)^{2\beta-1}.
$$
关键是相位导数在远处为 $O(u/b^2)$。平方根按二幂相加需要 $3-4\beta>0$。
* $b\ge\max(2,T)$ 的外带，取 $M=C T b^{-3/2}$ 和同一 $r$。比值至多 $C(T/b)^3(1+u/T)^{2\beta-1}$。

故所有这些波的范数至多 $C\sqrt{K(T)}(1+u/T)^{\beta-1/2}$。内段带的可和性还给 Tomita 图逼近，由[时间轴图 (2)][axis]使用实时间开区间上的磁窗，
$$
            \|\Delta^{1/2}\xi_{f_I}\|=\|\xi_{\overline{f_I}}\| .
$$
将 (3) 投到 $L\ge 2\pi u$，内段先付 $\Delta^{1/2}$ 获得 $e^{-\pi u}$，与 (3) 中系数抵消，得到 (1)。对谱尾分部积分，$T\arctan(1/T)$ 上下有正常数界，得 (2)。

## 用同一个远荷配对

令 $z$ 为盘外远荷四分之一模向量。则
$$
  \boxed{\qquad
     \left\langle\Delta^{1/4-p}z,\Delta^p\psi_T\right\rangle=1
                    \qquad (T>0,\ 0<p<p_T^*).
       \qquad}                                                      \tag{4}
$$
特别有共同 $c>0$ 使
$$
       \|\Delta^{1/4-p}z\|^2\ge \frac{c}{K(1/p)}
                                \qquad(0<p\le1/8).                 \tag{5}
$$
因此 $\Delta^{\pm1/4} z$ 均不在普通二次空间，配对 (4) 不能只靠端点闭图直接解释。

先给出实时间窗的等式。由[磁荷稿 (3)][charge]，对盘内有界 $A$，
$$
      l(A)=\langle z,\Delta^{1/4} A\Omega\rangle .
$$
$l$ 在仍位于盘内的实时间平移下不变。具体将该稿 (5) 中的 $\psi_R$ 改为实时间平移 $b$ 后的点波，差的范数除以 $K(R)$ 至多 $C|b|/(R g(R))=o(1)$，由时间谱及 $\beta<1$。在盘内零时磁窗乘法上 $l$ 就是窗积分，可先作自伴截断，靠[有号远荷上盖][signed]及实图上 $\|\Delta^{1/4}v\|\le\|v\|$ 去截断。故对任意 $\operatorname{supp} h\Subset(-1,1)$ 的光滑时间窗，
$$
             \langle z,\Delta^{1/4}\xi_h\rangle=\int h(t)\,dt .
$$
先取充分窄的空间概率窗再平移，按 $h$ 积分，最后用[时间轴图逼近][axis]去空间窗即可。实窗与虚部分开操作。由[磁荷稿 (3)][charge]，$z$ 在开模带内，上式等于 $\langle\Delta^{1/4-p}z,\Delta^p\xi_h\rangle$，$0<p<1/2$。

固定 $p$。对上半平面变量 $w$ 令
$$
        \omega(w)=\arg((w-1)/(w+1))/\pi .
$$
在开域 $\omega(w)>2p$，$\Delta^p\Psi(w)$ 是全纯向量。确实用 (3) 的证明将 $iT$ 换成 $w$，Poisson 权换成 $\Im w/(\pi |t-w|^2)$，$O(w)$ 的模为 $e^{\pi u\omega(w)}$。对各固定内紧集，上述分带至少给常数乘 $1+u$ 的固定次幂，乘 $e^{-\pi u\omega(w)}$ 后足以局部一致穷尽模谱。所需 $T<1$ 的入域也由此得到。

与 $\Delta^{1/4-p}z$ 配对后，在实开区间 $(-1,1)$ 上有分布边值一。为核对边值，先用支在更小实段的 $h$ 涂抹。$e^{ibH}\xi_h$ 在 $b$ 的上半平面有界全纯，$H$ 表物理能量。对 $|b|<\delta_h$ 的实边，平移后仍在盘内，投到 $L\ge 2\pi u$ 后的范数至多 $e^{-\pi u}\|\xi_{\bar h}\|$。由两常数定理，在 $b=i\epsilon$ 且 $\epsilon$ 充分小时指数中可保留任一小于一的固定比例，故 $\Delta^p e^{-\epsilon H}\xi_h\to\Delta^p\xi_h$ 强。这就是上述全纯函数的涂抹边值，在每个内紧实段都适用。由一变量边值唯一性得常函数一。可用分布拼接，因每个内紧实段旁上述分带只给 $\Im w$ 的固定逆幂损失。取 $w=iT$ 得 (4)。

在 (4) 取 $T=1/(2\pi p)$，则 $T\ge1$，$p/p_T^*$ 在所称范围内与一相隔正距。(2) 和 Cauchy 不等式给 (5)。$J z=z$ 还给两个端点的同一结论。

## 逆幂谱的下限

同一配对也排除过快的临界谱衰减。设 $d\mathfrak n$ 如[长热时 (2)](thermal.md)，则
$$
           \limsup_{U\to\infty}
             K(U)\int_{0\le s\le U} e^{s/2}\,d\mathfrak n(s)>0 .    \tag{6}
$$
否则记非负积分为 $F(U)$，有 $F(U)=o(1/K(U))$。用分部积分和滑动幂即得
$$
          K(1/p)\int_0^\infty e^{-2ps}\,d F(s)\longrightarrow0 .
$$
负半轴的贡献也趋零，违反 (5)。式 (6) 没有给出各个高频带的下盖，(5) 的锐常数亦待定。

[edge]: ../../20261211-ising-c4-02-entropy/glide/edgeweight.md
[spectral]: ../../20261211-conformal-locality/light/scalar.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[charge]: ../../20261211-ising-c4-03-even-channel/charge.md
[signed]: ../../20261211-tangent-uniqueness/transport/charge.md

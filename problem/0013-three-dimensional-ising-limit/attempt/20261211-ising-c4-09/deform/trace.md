# 标记响应的首根上界与质量代价

用[标记概率 (1)–(3)](ordered.md)、[磁荷正谱](../coefficient/kernel.md)、[首根次可加性][root]。$h,u$ 是非零有限非负原格站表，或同一实际切线的非负有界紧支窗。$m$ 是总质量，$F$ 是首根倒数，$b(h)[u]=DQ(h)[u]$。以下无需空间分离，且常数与场单位无关。

## 全域上界

记
$$
       H=F(h),\quad U=F(u),\qquad
       \ell=\log\left(1+\frac{m(h)U}{m(u)H}\right).
$$
有
$$
 \boxed{\qquad
    0\le -\log\frac{b(t h)[u]}{m(u)}
       \le t^2\frac{D M_1(h)[u]}{m(u)}
       \le t^2 H^2\big[\ell+2\log(2+\ell)+C\big]
                       \qquad(t\in\mathbb R).
 \qquad}                                                          \tag{1}
$$
更一般地，令 $T$ 的概率律为 $\rho_{h,u}/m(u)$，故 $E e^{-sT}=b(\sqrt s\,h)[u]/m(u)$。对任意 $x\ge0$，
$$
 \boxed{\qquad
          \Pr(T\ge x H^2)\le C(1+x)^2 e^{\ell-x}.
 \qquad}                                                          \tag{2}
$$
右边指数中 $\ell$ 和 $x$ 的系数均为一。没有主张这两个系数在真实三维格上均不可改进。

### 证明

对任意实 $\tau\ge0$ 且 $\tau H<1$，取虚磁荷 $J(h)=Q(\mathrm i h)/\mathrm i$。由磁荷谱和各阶导数的正性，
$$
 \frac{b(\mathrm i\tau h)[u]}{m(u)}
         =E e^{\tau^2 T}
         =\frac{\sum_{p\ge0}\tau^{2p}DM_p(h)[u]}{m(u)} .
$$
这是零点解析芽的逐项等式，指数矩由正项级数传至整个收敛段。按[标记谱 (1)、(3)](ordered.md)各 $DM_p$ 随基窗非减，$M_0=m$。故对 $a>0$ 且 $\tau(H+aU)<1$，
$$
        a b(\mathrm i\tau h)[u]
        \le\frac{J(\tau(h+a u))-J(\tau h)}{\tau}
        \le\frac{m(h)+a m(u)}{1-\tau^2(H+aU)^2}.
$$
零剂量以极限解释。取任意 $0<\delta\le1/2$，令 $\tau=(1-\delta)/H,\ a=\delta H/(2U)$，得到
$$
          E\exp((1-\delta)^2 T/H^2)\le C\delta^{-2}e^\ell.          \tag{3}
$$
取 $\delta=1/(2+\ell)$，由 Jensen 给 $E T$ 的 (1) 上盖。对 $E e^{-t^2T}$ 再用 Jensen 得 (1)。在 (3) 取 $\delta=1/(2+x)$，用 Markov 得 (2)。

同样的论证给出一个直接的任意阶上盖。对任意正整数 $p$，
$$
    \frac{DM_p(h)[u]}{m(u)H^{2p}}
        \le \inf_{a>0}\left(1+\frac{m(h)}{a m(u)}\right)
                                (1+aU/H)^{2p}
        \le e\left(1+2p\frac{m(h)U}{m(u)H}\right),                 \tag{4}
$$
末步取 $a=H/(2pU)$。若只需 $D M_1$，(1) 在质量比大时显著小于 (4)。

## 以源质量作参照

若归一探针 $\nu=u/m(u)$ 对 $\mu=h/m(h)$ 绝对连续，令 $I=D_{\rm KL}(\nu\Vert\mu)$。在 (1) 中还可用 $I$ 替换 $\ell$。事实上把 $R(x)=D_xM_1(h)$ 视作密度。按点态 Jensen 与正谱，
$$
  \int \exp((1-\delta)^2 R(x)/H^2)\,d\mu(x)
    \le \frac{b(\mathrm i(1-\delta) h/H)[h]}{m(h)}
    \le \sum_{p\ge0}(2p+1)(1-\delta)^{2p}\le C\delta^{-2}.
$$
点态可用正谱沿各非负测试分解得到。也可先对任意有限分区，在每片以 $h$ 的限制为探针使用 Jensen，再逐次细分传递，用 $M_p$ 的齐次性 $DM_p(h)[h]=(2p+1)M_p(h)$。将上式按 $\nu$ 使用对数 Jensen 并扣去密度对数，得到
$$
          (1-\delta)^2\int R\,d\nu/H^2
                                \le I+2\log(1/\delta)+C .
$$
取 $\delta=1/(2+I)$ 即可。$I=\infty$ 时不作约束。

## 对近极值试验的限制

若 $F(h)\to0$，且 $\ell=o(1/F(h)^2)$ 或 $I=o(1/F(h)^2)$，则在所有固定有界剂量段上一致有 $b(t h)[u]/m(u)\to1$。特别当 $m(h)$ 一致有界、探针质量一且 $F(u)$ 一致有界时成立。反向，若 $b(h)[u]/m(u)\le e^{-B}$，且 $B/H^2\to\infty$，则
$$
          \ell\ge(1-o(1)) B/H^2,\qquad I\ge(1-o(1)) B/H^2 .
$$
这解释了[两剂量试验](pulse.md)的探针为何要付指数规模的相对集中费用。对[植入稿 (2)](insert.md)的微观部分单独使用时，设 $H=O(\epsilon_N)$，$B\asymp N\epsilon_N^2$。因此上面两项都至少为 $cN$。只要求探针的经验概率弱收敛并不能控制这笔费用。若把整表 $w_n$ 的首根倒数调至一，则还须区别微观增量与原有外窗，不应直接对 $w_n$ 使用 $H\to0$ 的结论。

[root]: ../tube.md

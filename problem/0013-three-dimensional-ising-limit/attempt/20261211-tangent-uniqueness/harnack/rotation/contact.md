# 在随列缩小的推进位置读取磁点

Lacia，t16v。用本端[热源正幂 (1)][power]、[高斯比较 (5)][history]、[磁梯度 (1) 前][mark]、[固定中心 (1)][time]、[入口 (5)–(6)][entry]和 10 [无穷远源 (1)–(3)][source]及其候选输入。沿用[小推进稿](early.md)的 $X,Y,r,s,G,Z_s$ 和配对 $I_r$。这一步只测固定磁波 $\varphi_0$，不要求磁系数全一，也不使用一般重数的弱极限。

## 结论

置 $R=r^2$，$W(x)=m_X(r,r x)=J_Y(R)m_Y(Rx)$，令 $0\le\tau<1/2$ 固定，$N\ge1$ 可随列变化。假设
$$
      W(x)\le N^2 x^{-\tau}\qquad(3/R\le x\le1).
$$
写 $h=rv$。若 $v\downarrow0$，$\log(1/v)=o(\log r)$ 且
$N v^{1/4-\tau/2}\to0$，则[有理组合稿](rational.md)的磁点波满足
$$
    \boxed{\quad
        I_r(rv;\varphi_0)\ \longrightarrow\
                         \tfrac12\int_0^\infty f(x)\,\frac{dx}x>0 .
       \quad}                                                      \tag{1}
$$
常数取该稿的 $d(0)=g(0)=1$。允许切线随列变化，不要求 $W(1)$ 有界。有效的时间段正趋零。

## 限制第一轴动量

记第一轴动量为 $P$，第二轴为 $k$，均按 $X$ 单位；$P_Y=rP$。令 $\omega=1/64$。取光滑窗 $\chi_v(P/h)$ 支在
$v^\omega/2<P/h<2v^{-\omega}$，在 $v^\omega\le P/h\le v^{-\omega}$ 为一，导数至多 $C v^{-\omega}$，取值在 $[0,1]$。只保留该窗，(1) 的误差为 $o(1)$。

确实，先按 $|P|/h$ 的二幂 $\ell\gtrsim h^{-1}$ 分片，中心片 $|P|\le C$ 单列。由 [t16y 初值 (7)–(8)][initial] 及 $W$ 非增，非中心片的 $Z_s/G$ 范数至多
$$
             C N(v\ell)^{-1/4}\max(1,(v\ell)^{-\tau/2}).
                                                                    \tag{2}
$$
该处可先用 $p_Y\gtrsim rh\ell$ 的高通，此量至少固定倍 $r$。测试 $H_h\varphi_0$ 的普通范数逐片至多 $C_D\min(\ell^D,\ell^{-D})$，任意固定 $D$。小 $\ell$ 用
$H_h b=(\sqrt2 P/h)H_h+h^{-2}H_h a$ 及 $b^{-D}$ 图，大 $\ell$ 用 $A_X/h$ 的任意阶图。中心片测试范数为 $O_D(h^{-D})$，配 $C/G\le C r^\beta$。故两端取大 $D$ 可删。负的固定剩余带 $P\le-hv^\omega$ 只用 $e^{(1-s)rP}$ 的指数小量即可。

## 磁谱上的实积分

在所保留窗内，$sP_Y$ 的高通来源已无影响。由[入口稿 (5) 后][entry]，按物理等距
$U_Y/G=r U_r$。磁谱为 $dP\,dk\,d\rho_X(m)/E$，
$$
             E=(P^2+k^2+m^2)^{1/2},\qquad b=(E+P)/\sqrt2.
$$
所测波为 $f(b/h)d(m^2)g(k)$。可将测度中的 $E^{-1}$ 换成 $P^{-1}$，将 $f(b/h)$ 换成 $f(\sqrt2 P/h)$，代价 $o(1)$。具体在原内积中只需把测试的 $f(b/h)$ 换成
$(E/P) f(\sqrt2 P/h)$。两者的差在所保留的 $|k|\le1/4$ 段由
$C(1+m^2)(P^{-2}+(Ph)^{-1})$ 控制。乘 $d(m^2)$ 快降，按原谱算普通范数至多 $r^{-2+o(1)}$，与 $Z_s/G$ 的 $O(r^\beta)$ 足够。

记 $b_{r,t}(\mathbf p;d)$ 是[磁梯度稿][mark]用质量窗 $m\mapsto d(m^2)$ 的磁系数，其中 $\mathbf p=(P,k)$。由梯度等距和压缩位置的 Laplace 反演，
$$
 \begin{aligned}
 I_r(rv;\varphi_0)
     &= \int_0^\infty\!\!\int
           L_{r,v}(P,k)b_{r,t}(\mathbf p;d)\,dP\,dk\,dt+o(1),\\
 L_{r,v}(P,k)&=
      \chi_v(P/h)\frac rP f(\sqrt2 P/h)e^{-srP}g(k).
 \end{aligned}                                                       \tag{3}
$$
实窗 $d$ 已包含在 $b_{r,t}$ 内，且真面梯度的单磁读数消去了原谱的 $1/E$。具体使用 $D U_r=\int_0^\infty e^{-r^2 t}e^{-tT}\zeta\,dt$，$T$ 为闭梯度空间的压缩位置平方。先限动量窗再乘 $e^{(1-s)rP}$，得到 $e^{-srP}W_{r,t}$。该式亦见[高斯窗 (4)][window]。下文的绝对积分上盖使换序成立。

## 时间积分

把时间限于
$$
                    v^{1+2\omega}\le t\le v^{1-2\omega}.
$$
其余部分对 $b_{r,t}$ 及自由核 $G_t(\mathbf p-2rt e_1)$ 均为 $o(1)$。事实上 $|L_{r,v}|\le C/v$，而[高斯重权][history]给
$$
      \int_{|P-2rt|\ge l}|b_{r,t}|\,d^2\mathbf p
                  \le C\sqrt{tM^*(t,r)}\, e^{-c l^2/t} .
$$
$M^*=\|e^{|\mathbf P-2rt e_1|^2/(8t)}W_{r,t}\|^2$。由[固定中心 (1)][time]和[高斯重权积分式][history]，$M^*$ 至多为 $r+t+t^{-1}$ 的固定多项式。低时间有 $l\gtrsim r v^{1+\omega}$，高时间有 $l\gtrsim rt$，所以两头可积且付任意 $r$ 负幂。

在保留段，由[热源正幂 (1)][power]和[高斯比较 (5)][history]，有共同 $\eta,c>0$，
$$
      \|b_{r,t}-G_t(\cdot-2rt e_1)\|_1
            \le C\left(r^{-c}+N t^{1/2+\eta-\tau/2}\right).
$$
具体在 $4/r^2\le s'\le t$，先用高斯比较不等式的上侧，主项至多 $N(s')^{-1/2-\tau/2}$，另两项开方积分已是共同负幂。更小时间直接用同稿末段。该磁窗是 05 双楔磁波 (4) 的一个固定窗。故乘上 $C/v$ 并积分后，误差至多
$$
         C v^{-2\omega}
          \left(r^{-c}
                  +N v^{(1-2\omega)(1/2+\eta-\tau/2)}\right)=o(1).
$$
用到了 $(1-2\omega)(1/2+\eta-\tau/2)-2\omega>1/4-\tau/2$。

在自由积分中，$g(k)$ 可改为一，因其在零附近恒一，余项以时间小量指数下降。其余乘子横截到 $k=0$，$P$ 导数至多 $r^{-1}v^{-C}$，故可把 $P$ 换成 $2rt$，仍为 $o(1)$。得到的主项为
$$
      \int_{v^{1+2\omega}}^{v^{1-2\omega}}
          \chi_v(2t/v)\,\frac1{2t}
                   f(2\sqrt2 t/v)e^{-2sr^2 t}\,dt .
$$
换 $x=2\sqrt2 t/v$，$sr^2\to1$，由 $f(x)/x$ 可积得 (1)。没有将真面单点读数与归一化的整体弱极限混用。

[power]: ../../shell/stationary/power-source.md
[history]: ../../shell/stationary/source-history.md
[mark]: ../../shell/stationary/source-charge.md
[time]: ../../shell/stationary/source-time.md
[entry]: ../../shell/stationary/source-dini.md
[source]: ../../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[initial]: ../../../20261211-scale-rigidity/sphere/initial.md
[window]: ../../shell/stationary/source-window.md

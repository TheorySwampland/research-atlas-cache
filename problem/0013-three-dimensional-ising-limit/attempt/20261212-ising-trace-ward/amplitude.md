# 由弱场下的一份固定迹区分 C 和纯幂振幅

Lacia，`ising-trace`。用[实源 Ward (2)](background.md)、[压强 (6)–(7)](equation.md)及全部候选。令
$$
    A(h)=-\frac{E_h\Theta^\circ}{h m(h)},\qquad
    \Delta_p(h)=3-\frac{3p(h)}{h m(h)}\qquad(h>0).
$$
则 $A(h)=\Delta_p(h)+O((hm(h))^{\epsilon'})$。这里 $p$ 为相对零场压强，$m=p'$。充分小正端 $A,\Delta_p$ 都与零和三有固定正距。写 $V$ 为[接触常数](coefficient.md)的固定一站接触，$\Theta_\Delta=\Theta^\circ+\Delta V$。这相当于取磁增益 $\Delta$。

## 一个不丢失缓变因子的积分

即使尚无 C，也有每个固定 $h_0>0$ 充分小时、$\Delta\in(0,3)$ 下的等式
$$
   \int_h^{h_0}\frac{E_u\Theta_\Delta}{u p(u)}\,du
        =(3-\Delta)\log\frac{p(h)}{h^{3/(3-\Delta)}}
                                  +C_{\Delta,h_0}+O(h^\rho)
                                             \quad(h\downarrow0)     \tag{1}
$$
其中 $\rho>0$。确实给定零点外，记 $m_0$ 为无场条件均值，则
$$
       E_h[V\mid \sigma_{\{0\}^c}]
                    =m_0\tanh(h)/(1+m_0\tanh h).
$$
所以 $E_h V=h m(h)+O(h^2)$，因为 $E_h m_0=m(h)+O(h)$。由[压强稿](equation.md)，$p(h)\asymp h m(h)$，且 $h/m(h)$ 小于 $h$ 的一个严格正幂乘常数，由 $h\asymp R^{-3}/g_R$、$m(h)\asymp g_R$ 及 $\gamma<3/4$。于是被积项等于 $3/u-(3-\Delta)p'(u)/p(u)+O(u^{-1+\rho})$，积分得 (1)。这里 $d\log p$ 和 $d\log h$ 的系数不能混用。

特别地，若已有完整 C，磁维数 $\Delta_\sigma=\Delta$，则以下等价。
$$
 \boxed{\begin{aligned}
     &\lim_{R\to\infty}R^{2\Delta}q_{\lfloor R\rfloor}
                                      \in(0,\infty)\\
 \Longleftrightarrow\;&
     \lim_{h\downarrow0}\frac{p(h)}{h^{3/(3-\Delta)}}\in(0,\infty)\\
 \Longleftrightarrow\;&
      \int_0^{h_0}\frac{E_u\Theta_\Delta}{u p(u)}\,du
                      \ \text{作为有号反常积分收敛}.
 \end{aligned}}                                                     \tag{2}
$$
前两项用同一单位。按[压强 (7) 的证明](equation.md)，$R^3 p(t a_R)\to C_0 t^{3/(3-\Delta)}$，局部一致，$a_R=R^{-3}/g_R$ 且 $C_0>0$。所以若第一项极限为 $L$，则第二项极限为 $C_0 L^{3/(2(3-\Delta))}$，反过来只取 $t=1$ 即可。向全部 $h$ 扩充时取二幂上的首次下穿。由[答复](answer.md)，结合已采用的 OS、非高斯与共形输入，(2) 恰补足从 C 到 Atlas #13 的振幅。若仅有 $A(h)\to\Delta$，则 $d\log p/d\log h\to3/(3-\Delta)$，积分有界倍率即得正则变化；并不能省去 (2)。

## 用真实压强选磁单位

对充分大 $R$ 令 $u_R>0$ 满足 $p(u_R)=R^{-3}$，取 $W_R(f)=u_R\sum_i f(i/R)\sigma_i$。$u_R\asymp a_R$，可用[压强稿](equation.md)在两侧固定倍率比较和 $p$ 单调性。则
$$
          \frac d{d\log R}\log(R^3u_R)
                =\Delta_p(u_R)= A(u_R)+O(R^{-3\epsilon'}).          \tag{3}
$$
如果 C 成立，$W_R$ 也给全距极限和全部混合矩收敛。因为任意正实半径的比 $u_R/a_R$ 聚点均由同一归一磁切线的极限压强在一处取值一决定。反向若这个单位下有全距收敛，正上下界、矩紧性和单位比较给 C 的两个量词。不需使用某个未知的 $\Delta$ 来选 (3) 的单位。

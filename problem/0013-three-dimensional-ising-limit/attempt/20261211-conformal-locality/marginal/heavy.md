# 小距离的异点质量把普通输出逼向一个重原子

取[两团定位](capture.md)、[普通输出移槽 (4)](cluster.md#一次移槽)、[真实磁幂 (5)](compact.md#按真实磁幂计的临界域)及其候选输入。采用 06 [环带稿 (1)–(6)](../../20261211-c4-06-exterior-response/invariant/annulus.md)的同号小距离问题。本页**不要求极点系数与一分离**，也不用其存在。只读严格降频后的普通向量。

## 环带和重原子

固定一枚实际切线，假设线段内部缺陷不恒为零。记 $\delta=\beta-1/2$，$m(h)=\sqrt{hK_X(h)}$。给定开段 $L,U,I_0$ 如环带稿，$I_0\Subset(0,\infty)$ 包含某个 $\lambda\sqrt{(1-t)/t}$，其中 $\lambda\in L,\ t\in U$。取[方差稿](capture.md#一组固定的测试)的入射波 $\psi=i_0 S_e$ 和 $T$，写 $u_*=T\psi$。可将盒缩小到一切 $Y\in\operatorname{supp}_Y i_0$、$x\in\operatorname{supp}\theta$ 都有 $x-Y\in I_0$。沿用外磁窗 $j$，输出的 $b',Y'$ 在一对包含该窗支撑的固定紧盒内，再限 $\Lambda'\le h_0$，取 $h_0$ 充分小，记这些条件的交为 $Q$。如前以 $p,p'$ 记加回外部质心的两端位置概率。

令 $d\tau$ 是正长度上 $Z$ 给内部位置概率的正谱测度。记
$$
   k(s)=\frac{s^2}{(1+s^2)^2},\qquad
   A(d)=\int_{\Lambda\in L}\iint_{I_0^2}
                            k((x-z)/d)\,\mu(dx)\mu(dz)\,d\tau ,
$$
并写
$$
      P_d(p)=\iint \theta(x)\theta(z) k((x-z)/d)\,p(dx)p(dz).
$$
$P_d'$ 表其输出版本。对 $0<d,t\le1$，
$$
 \boxed{\quad
     \|\mathbf1_{Q,\ P_d'\ge t}u_*\|
                    \le C m(d\sqrt t)\sqrt{A(d)/t}.
 \quad}                                                             \tag{1}
$$

若 $A(d)\le C d^a$ 于某个 $a>4\delta$，则存在 $\zeta,\epsilon>0$，对所有充分小的 $h>0$，
$$
 \boxed{\quad
     \left\|\mathbf1_{\{Q,\ \Lambda'\le h,\
                  \sup_x p'(\{x\})\le1-h^\zeta\}}u_*\right\|
                                     \le C h^{\delta+\epsilon}.
 \quad}                                                             \tag{2}
$$
特别地 $a=1$ 足够。只须同号样本 $x,z\in I_0$ 的互异距离在零附近质量 $O(d)$ 即可，因为 $k$ 在无穷处有二次衰减，分二幂带即得 $A(d)=O(d)$。

对任意固定 $k_0\ge1$，令 $\xi_h=j J[(1+h^2N^2)^{-k_0}]$，$N$ 为磁质量。由 (2) 有
$$
 \boxed{\quad
    \lim_{h\downarrow0}
        \left\langle\xi_h,
          \mathbf1_{\{Q,\ \Lambda'\le B h|\log h|,\
               \sup_x p'(\{x\})>1-h^{\zeta_0}\}}u_*\right\rangle
                       =\langle j\Phi,u_*\rangle\ne0
 \quad}                                                             \tag{3}
$$
对固定充分大的 $B$ 和任意 $0<\zeta_0<\zeta$ 成立，$\Phi=J1$ 按负图解释。事实上[极点分段 (3)–(4)](probe.md#极点的余弦原像)给长度截断外普通范数趋零，$\|\xi_h\|\le C h^{-\delta}$，且未截断的极点配对趋于该非零值。将 (2) 用在 $Bh|\log h|$ 即得 (3)。此时上述重原子唯一，其与质心 $Y'$ 的距离至多 $C h^{1+\zeta_0/2}|\log h|$，由总质心关系及对其余质量的 Cauchy 即得。零长度排除使重原子不能恰有权重一。

## 窗的移槽和费用

$P_d$ 在位置速度型中有
$$
                         \mathcal G(P_d)\le C d^{-2}P_d .
                                                                    \tag{4}
$$
对 $x$ 一端求导后将结果乘二，得
$$
 \begin{aligned}
   d_P(x)={}&2\theta'(x)\int\theta(z) k((x-z)/d)\,p(dz)\\
      &+2d^{-1}\theta(x)\int\theta(z) k'((x-z)/d)\,p(dz) .
 \end{aligned}
$$
用 $|\theta'|^2\le C\theta$，$k$ 有界且 $|k'|^2\le Ck$，积分平方即证。还可将平滑紧支的两变量核用有限个分离变量和在 $C^1$ 逼近，保留两份 $\theta$，于是 (4) 和调和波上的位置型均可从光滑柱函数得到。

两端 $b^2P_d$ 作为函数的读数守恒。对分离变量核，这直接来自各个 $H_{\theta f}$ 固定插入点。固定 $d$ 后作光滑逼近可在一阶图中传过输入乘子。具体地，对核差及其一阶导数的上确界趋零，普通乘子范数及梯度平方根上确界都趋零，在平滑有界外函数下仍然成立。按[方差稿的输入型](capture.md#输入乘子)对固定调和输入乘上紧盒即可。输出只需普通范数。另由该稿最后的守恒读数，在 $Q$ 上可插入输入紧盒乘子 $\chi$，因为 $h_0$ 固定充分小。此处不需随 $d$ 缩窄两团。

取实光滑函数 $S$，在 $(-\infty,1/2]$ 为零，$[1,\infty)$ 为一。取固定 $c>0$ 低于输出盒内 $(b')^2$ 的下界。在输入写
$$
                       F=\chi\, S(b^2P_d/(ct)).
$$
由移槽有 $\mathbf1_{Q,\ P_d'\ge t}u_*=\mathbf1_{Q,\ P_d'\ge t} T F\psi$，仍在两个严格分离的纵频带上读。在 $F$ 或其梯度的支撑上有 $P_d\ge c' t$；$S'$ 非零处还有 $P_d\le C't$。由 (4)，
$$
              |F|^2+d^2t\,\mathcal G(F)
                       \le C\mathbf1_{\{\Lambda\in L,\ P_d\ge c't\}} .
$$
对所用 $Y$，$P_d\le \iint_{I_0^2}k((x-z)/d)\,d\mu(x)d\mu(z)$。应用调和波型估计，得到
$$
        \|F\psi\|+d\sqrt t\,\|D F\psi\|
                          \le C\sqrt{A(d)/t} .
$$
临界图上盖即给 (1)。

## 同时观察一列距离

取 $\varkappa>0$ 充分小，使
$$
       \omega=a/2-\delta-\varkappa(1+\delta)/2>\delta .
$$
再取 $0<\lambda<1$ 使 $\lambda\omega>\delta$。对二幂 $d\le 2 h^\lambda$，将 (1) 用于 $t=d^\varkappa$。由 $m(r)\le C r^{-\delta}$，全部事件的并在 $u_*$ 上的范数至多
$$
                C\sum_{d\le2h^\lambda} d^\omega
                            \le C' h^{\lambda\omega} .
$$
在其余谱点上，对 $0<|x-z|\le h^\lambda$ 的双样本，有一份上述 $d$ 使 $1/2\le |x-z|/d\le1$。在该段 $k$ 有严格正下界，故 $\theta p'$ 的两份独立互异样本在该距离范围内的质量至多 $C h^{\lambda\varkappa}$。若 $\Lambda'\le h$，至少一个位置未被 $\theta$ 保留的代价至多 $2p'(1-\theta)\le C h^2$；距离大于 $h^\lambda$ 的代价由二阶矩至多 $2 h^{2-2\lambda}$。因此
$$
              1-\sum_x p'(\{x\})^2
                    \le C\left(h^{\lambda\varkappa}+h^2+h^{2-2\lambda}\right).
$$
左边至少为 $1-\sup_xp'(\{x\})$。取任意 $0<\zeta<\min(\lambda\varkappa,2-2\lambda)$，便证 (2)。

**边界。** (3) 只排除所有原子权重均与一有固定间距的普通输出。例如若所用 $Q$ 上的磁列完全没有位置原子，或在该切线上所有位置概率的原子均有一个小于一的共同上限，则有上述异点上盖时不可能有非零缺陷。单纯知道每个概率都不是单点，还不能排除 (3)。

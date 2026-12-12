# 磁系数全一迫使过去历史至少按对数正幂增长

Lacia，t16v。采用[有理组合 (1)–(3)](rational.md)、[增长阶图 (1)–(2)](growing.md)、[小推进 (1)–(4)](early.md)、[缩小窗的磁接触 (1)–(3)](contact.md)及其所列候选输入。最后的输运方程按 07 [原历史读数 (4)–(6)][early]。模型始终为题定最近邻单位键、精确临界零场自由态的实际磁切线。仍是条件性排除。尤其不把下述磁系数假设当作题面。

## 结论

令 $\mathcal K$ 为非空紧双向伸缩不变的实际磁切线集，轴距一二点归一。假设
$$
               c_j(X)=1\qquad(j\ge2,\ X\in\mathcal K) .             \tag{H}
$$
这里用 07 [全虚度稿][sector] 的磁系数；正弦主项为零。写
$$
       J_Y(p)=K_Y(1/\sqrt p)/\sqrt p,\quad
       D_Y(p)=J_Y(p)m_Y(p),
$$
$m_Y$ 为 10 无穷远源的径向梯度密度比。任意固定 $0\le\tau<1/2$，有共同 $\epsilon_\tau>0$ 使
$$
    \boxed{\quad
        \lim_{R\to\infty}
          \inf_{Y\in\mathcal K}
           \frac{\sup_{3\le p\le R}(p/R)^\tau J_Y(R)m_Y(p)}
                                  {(\log R)^{\epsilon_\tau}}
                      =+\infty .
       \quad}                                                      \tag{1}
$$
因 $J_Y(R)/J_Y(p)\le C(R/p)^{\beta-1/2}$，$1/2<\beta<3/4$ 为共同磁上幂，所以对每个 $0\le\kappa<1-\beta$，存在 $\epsilon>0$ 使
$$
    \boxed{\quad
          \lim_{R\to\infty}\inf_{Y\in\mathcal K}
             \frac{\sup_{3\le p\le R}(p/R)^\kappa D_Y(p)}
                                     {(\log R)^\epsilon}
                       =+\infty .
       \quad}                                                      \tag{2}
$$
特别排除原始 $D_Y$ 具有逐点任意小对数幂上盖的全一轨道。反证只需要一列 $R\to\infty$ 上的历史上盖。这里的幂不要求有数值下界。

## 把读数传到大推进

用 $r=\sqrt R$，$X=Y_{[1/r]}$，令
$$
    W(x)=J_Y(R)m_Y(Rx),\qquad
    N=\max\left(1,\sup_{3/R\le x\le1} x^{\tau/2}\sqrt{W(x)}\right).
$$
预先固定 $0\le\tau<1/2$ 并写
$$
        d_-=1/4-\tau/2,\qquad d_+=1/4+\tau/2 .
$$
取[小推进稿](early.md)的 $\kappa_0>0$，此处特意与 (2) 的历史指数分开。以 $J\ge64$ 为组合阶数，$Q=J^{1/3}$，$Q\le q\le2Q$。先要求
$$
         E(J)r^{-c}\to0,\qquad E(J)=\exp(C(1+J)^B),
$$
其中 $c>0$ 取足够小、$C,B$ 取足够大，以覆盖下述固定有限组上盖。对 $r^{\kappa_0}\le h=rv\le r/2$ 有
$$
 \boxed{\begin{aligned}
   |I_r(rv;\phi_{q,J})|&\le E(J)r^{-c}+C_\tau N v^{d_-},\\
   |I_r(rv;\overline\varphi_J)|&\le E(J)r^{-c}
                           +C_\tau Q^{-\zeta}N v^{-d_+}.
 \end{aligned}}                                                     \tag{3}
$$
这里 $I_r=G^{-1}\langle H_h(\cdot),Z_s\rangle$，$\phi_{q,J}=\varphi_{q,J}-\varphi_0$，$\overline\varphi_J$ 是正横频平均，$\zeta>0$ 来自[单样本窄窗 (3)](rational.md)。

第一行的初端为[小推进 (1)](early.md)。对后续的 $h$，按 $|P_Y|/(rh)$ 的二幂 $\ell\gtrsim h^{-1}$ 分非中心片，中心片的 $\ell$ 取 $h^{-1}$。固定大整数 $D$，在测试槽 $F=\chi_\ell H_h\phi_{q,J}$ 上有
$$
   \|F\|+(rh)^{-1}\|A_Y F\|+
                  (r/h)^{1/2}Q_Y[F]^{1/2}\le C_D \min(1,\ell^D).
$$
确实使用 $b^D(b^{-D}\phi)$ 和
$H_h b=(\sqrt2 P_Y/(rh))H_h+h^{-2}H_h a$，乘子上一次位置微分只多付 $C/(h\ell)$。所需有限个固定光动量权的普通上盖见有理组合 (2)，真面位置图见[增长阶 (1)](growing.md)，其误差 $E(J)h^{-c_1}$ 在 $h\ge r^{\kappa_0}$ 可付。$D$ 先按照 $\kappa_0$ 取足够大，$\kappa_0$ 取决于中段估计，不用这些额外的 $b$ 负幂。然后才选择 $E,c$。

对非中心片，在第二槽按 $p_Y\gtrsim rh\ell$ 高通，切口与测试留余量。由 [t16y 初值 (7)][initial]，第二槽的普通范数及位置半图除以 $G$ 都至多
$$
          C_\tau N(v\ell)^{-1/4}\max(1,(v\ell)^{-\tau/2}) .
$$
代入 07 原历史读数 (4) 的中行，源项在此片消失，位置项多付 $\sqrt v$，能量项多付 $v$，另有测试的 $\min(1,\ell^D)$。求和至多 $C_\tau Nv^{d_-}$，按 $dh/h$ 积分仍是同一形式。中心片用[同稿 (6) 前][early]的 $O(h^{-D}/G)$，可取 $D$ 使积分为 $O(r^{-1})$。这给 (3) 首项。这里没有将只在固定 $j$ 证明的双楔常数换作一致常数，利用了整体组合的光面位置上盖及真面余项。

第二行直接在末端读数，测试槽只需普通范数。用[有理组合 (3)](rational.md)对相同有限个 $b$ 负幂和 $a$ 正幂，逐片多得 $Q^{-\zeta}$。同一高通上盖求和给 $C_\tau Q^{-\zeta} N v^{-d_+}$。这一步不将平均带来的小量放到真面位置型上。

## 选择阶数

现在令 $J=\lfloor(\log r)^\lambda\rfloor$，$0<\lambda$ 固定充分小，使 $\lambda B<1$。取 $v=Q^{-\zeta}$，故 $v\to0$ 且 $\log(1/v)=o(\log r)$。若沿任一列有
$$
                         N=o(Q^{\zeta d_-}),
$$
则 $N v^{d_-}\to0$，且
$Q^{-\zeta}Nv^{-d_+}=o(Q^{-\zeta/2})$，因 $d_-+d_+=1/2$。按 (3)，$\phi_{q,J}$ 的平均与 $\overline\varphi_J$ 的配对均趋零。二者之差正是固定的 $\varphi_0$，故 $I_r(rv;\varphi_0)\to0$。这与[磁接触 (1)](contact.md)矛盾。得到
$$
                 \liminf_{r\to\infty}\inf_X
                         N/(\log r)^{\lambda\zeta d_-/3}>0 ,
$$
这里 $X$ 取 $\mathcal K$。平方后可取 (1) 的 $\epsilon_\tau=\lambda\zeta d_-/3$。最后令 $\tau=\kappa+\beta-1/2$ 即得 (2)。

**边界。** (1)–(2) 与[较宽历史 (2)](weight.md)的作用不同。较宽历史允许更强的过去折扣，这里则给出一个增长速度。没有排除任意正幂增长或所有次幂增长，没有得到 Comparator C。重点待独立复核的上游为[多面体报告](belt.md)、[两次变轴的半空间检测](observe.md)、[高阶硬点](hard.md)和[增长阶逼近](growing.md)，尤其是两锥分裂仅需固定温和阶及有界局域误差阶数的量词。

[early]: ../../../20261211-ising-c4-07-radial-comparison/pole/initial.md
[sector]: ../../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[initial]: ../../../20261211-scale-rigidity/sphere/initial.md

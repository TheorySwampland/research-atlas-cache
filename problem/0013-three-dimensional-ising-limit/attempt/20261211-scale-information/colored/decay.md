# 揭示余下磁方差的指数衰减

ising-c4-04，Lacia。换账号前的候选末稿，尚未复审。沿[自适应揭示](../reveal.md)、[位置](marker.md)和[自身方差次高斯](moment.md)的全部前提。另用 t13s [任意实场交叉比](../../20261211-tangent-uniqueness/box/posterior.md)后的小盒至远处相对混合幂。所有时间计算均在有限表上进行。固定实际模型任意有限站集及正权 $f_i$，置 $m=\max f_i$。主张
$$
     \boxed{\qquad E_{\mathbb Q}\chi_t\le C(e^{-ct}\chi_0+m^2).\qquad} \tag{1}
$$
只对余下磁方差，不对移动标记的位置。未推出跨格距读数同一。

## 跳费

在任一未吸收状态，以 $l$ 表原揭示链各出边速率，$r=\chi'/\chi$ 表该边跳后比值。$0\le r\le C$ 由有限能量和全方差。记 $Z=(S-ES)/\sqrt\chi$，$E$ 在本节表当前原后验。置
$$
    B=\sum l(r-1)^2,\qquad
    Y_u=\sum_i u_i f_i(\sigma_i-E\sigma_i)/\sqrt\chi .
$$
则
$$
 B\le 2\sup_{\sum\pi_i u_i^2\le1}|E Z^2Y_u|^2
               +C\max_i a_i^2/\chi\le C .                         \tag{2}
$$
事实上读 $i$ 后 $r=E[Z^2\mid\sigma_i]-(E[Z\mid\sigma_i])^2$。第一项减一的跳费按二值回归恰是上确界项（去掉系数二）。第二项的速率加权均值为一，且逐项至多 $C a_i^2/\chi$。最后用 $E Y_u^2\le1$ 和[次高斯 (1)](moment.md)。当 $\chi/m^2$ 足够大时，第二项任意小。确实 $a_i$ 的固定格半径 $L$ 内部分至多 $C_L m$，其外由任意实场相对混合至多 $C L^{-a}\sqrt\chi$，先取大 $L$。

记 $D(u)=\langle u,P(I-P)u\rangle_\pi$。若有一张轴平行网格，每轴各薄片除单坐标值片外均有 $\pi$ 质量至多 $\delta$，且
$$
          \sup_{A\text{ 为格胞的并}}D(1_A)\le\delta,                \tag{3}
$$
则对充分小的固定 $\delta$ 和充分大的固定 $\chi/m^2$，有 $B\le1/4$。分步核对如下。

* 任一轴平行立方可用格胞并逼近，差集至多六片质量。$D^{1/2}$ 对二次范数为一 Lipschitz，故任一立方及其外部的 $D$ 均为 $O(\delta)$。对一枚内盒及距离至少其边长固定正比例的完整外部，[位置 (2)](marker.md) 原证逐字适用，因为 (3) 式所需乘积下界来自同一相对混合。因此两者间 $\pi_iP_{ij}$ 的总量为 $O(\sqrt\delta)$，常数可依距离比例。
* 给定任意小 $\epsilon>0$，可将站集分成有界个 $A_j$，各自 $\pi$ 质量至多 $\epsilon$，且跨组 $\sum_{j\ne k}\langle 1_{A_j},P1_{A_k}\rangle$ 任意小。对质量仍大于 $\epsilon$ 的组，在组内按其归一化 $\pi$ 用[次高斯 (2)](moment.md)的几何分块。因 $\pi_i\le m/\sqrt\chi$，无大原子。薄环归入内侧，两个孩子各至少固定比例，次数仅依 $\epsilon$。每次切割费用至多两倍薄环质量加上节的分离费。先固定次数，后选环宽比例足够小，最后令 $\delta$ 足够小。
* 对 (2) 的 $u$ 可先把 $|u|>M$ 的部分去掉，代价任意小。确实将 $Z^2$ 截在大常数 $K^2$，尾部用 Cauchy、$E Y_u^2\le1$ 及次高斯。截后 Lipschitz 常数 $2K$，由 FKG，尾权的代价至多 $2K\sum_{|u_i|>M}\pi_i|u_i|\le2K/M$。这里以及下文用 $L\pm F,H\pm G$ 递增时 $|\operatorname{Cov}(F,G)|\le\operatorname{Cov}(L,H)$，由 FKG 相加。
* 将截权后的三次积按组展开。同组总和至多 $C M\sum_j\pi(A_j)^{3/2}\le C M\sqrt\epsilon$，用次高斯。异组每项至少有一个只出现一次的组，取该中心化因子与其余二者的乘积作协方差。把三个因子各自截至固定大区间，误差由次高斯任意小。截后由上一条的 FKG 比较，协方差至多常数乘跨组总量，因线性窗截断及两个截断窗的乘积均有固定逐站 Lipschitz 上盖乘 $f_i/\sqrt\chi$。先取大 $M$、再小 $\epsilon$、再选截断和跨组误差，即证所称跳费界。

## 一张固定网格的全部测试可由熵计费

任意固定 $N$ 胞网格有
$$
    E_{\mathbb Q}\int_0^T
         \sup_{A\text{ 为格胞的并}}D_s(1_A)\,ds\le C\log N .         \tag{4}
$$
给定含标记的 $\mathcal H_s$，末站格胞分布 $p_i$ 是 $P$ 的当前行合并格胞，$i=I_s$，见[揭示 (8)](../reveal.md)。它是概率向量鞅。其 Shannon 熵的期望损失等于各跳速率乘新分布对旧分布相对熵的时间积分，因为一阶项为零。零坐标此后保持零。只保留标记移动，以 Pinsker 下盖于 $c\sum_jP_{ij}\|p_i-p_j\|_1^2$。对记录平均标记后，这控制 $\langle P u,(I-P)P u\rangle$，但还需控制 $D(u)$。改用**读站跳也在内的全部熵费**，对任一 $u=1_A$，其条件均值鞅平方增量率至多固定倍熵费。给定记录对 $i$ 平均后，该率是 $\mathcal G_Q\langle Pu,Pu\rangle$ 在记录链中的值。此量未必恰是 $D(u)$。为补上低谱，另用下面的条件方差势。

置 $d_u=\langle u,(I-P)u\rangle$，$v_u=\langle u,(I-P^2)u\rangle$。由[位置 (6)](marker.md)，$\mathcal G_Q d_u=-D(u)$，而 $-\mathcal G_Q v_u$ 为上述平方增量率。注意 $v_u=d_u+D(u)$，所以
$$
                 \mathcal G_Q D(u)=D(u)-\text{平方增量率} .
$$
对任一当前记录及任一固定 $u$，向未来积分乘 $e^{-t}$，因 $D$ 有界，得当前 $D(u)$ 等于未来平方增量率的条件指数平均。故可**在当前记录选择最大者**，以未来全部熵费的同一指数平均上盖。再沿当前时间积分并用 Fubini，指数权的积分至多一，得到 (4)。此处 $\mathcal G_Q$ 为只看记录的改权链生成元，出率 $lr$。平均标记以当前 $\pi$ 作，使用[揭示 (7)](../reveal.md)的跳后过滤相容性。

## 固定大时长的收缩

从任一记录重新开始，初始方差记 $v$。有一致尾界
$$
  \mathbb Q\left(\sup_{s\le T}\chi_s/v>u\right)
                    \le C e^{T-cu}\quad (u\ge1).                   \tag{5}
$$
在原律下 $\chi_s/v\le E_s[(S-E_0 S)^2/v]$，由初始次高斯、条件 Jensen 在首次穿越时有指数尾，再按 $e^s\chi_s/v$ 改权，用指数尾吸收比值。对任一固定支撑子和 $S_A$，同理原律下 $\sup_{s\le T}\operatorname{Var}_s S_A/\operatorname{Var}_0 S_A$ 有一致指数尾，改权时可在 $T$ 用 Cauchy，因原律下 $\chi_T/v$ 二次矩有界，故 (5) 对此比值也成立。所有这些估计也适用于任一停时后重新启动。

固定充分大的常数 $T$，令 $L=\sqrt T$，$M=\lceil e^{5L}\rceil$。各坐标按初始 $\pi$ 的分位切成 $O(M)$ 个连续片，每片初始质量至多 $2/M$ 或仅一坐标值。可先单列大于 $1/M$ 的原子，余处贪心分组。三轴合为至多 $C M^3$ 胞。由 (5) 对全部薄片子和作并界，除去概率 $C e^{-cT}$，每片在全部时刻都有 $\operatorname{Var}_s S_A\le C T v/M$（单值大片无需控制）。直到首次 $\chi_s\le v e^{-2L}$，Cauchy 给 $\pi_s(A)\le\sqrt{\operatorname{Var}_s S_A/\chi_s}\le C\sqrt{T/M}e^L$。预设 $v\ge C_T m^2$，使停止前 $\chi_s/m^2$ 满足跳费引理。由 (4) 和 Markov，除去概率 $O(L/T)$，(3) 不成立的总时长至多 $c_0 T$，其中 $c_0$ 取充分小固定常数。

在改权律下 $\log\chi$ 的漂移和局部鞅括号率分别满足
$$
  \sum l r\log r=-1+\sum l(r\log r-r+1)\le -1+B,
       \qquad \sum l r(\log r)^2\le C B .
$$
用 $\sum l(r-1)=-1$，$r=0$ 时按极限。若直到 $T$ 仍未停止，在上述好事件上累计漂移至多 $-T/2$，因坏时段也有 (2) 的常数界。鞅二次矩至多 $CT$，故未停止概率 $O(T^{-1/2})$。一旦停止，按 (5) 重新开始，回升至 $\chi_T>v e^{-L}$ 概率至多 $C e^{T-ce^L}$。综上
$$
          \mathbb Q(\chi_T>v e^{-L})\le C T^{-1/2}.
$$
各常数独立于充分大的 $T$，只有起始门槛 $C_T$ 可以随之变。

固定 $T$ 仍取 $L=\sqrt T$。由 (4) 对同一固定网格、任一停时之后，剩余坏时长期望都至多 $C\sqrt T$，逐段越过 $2C\sqrt T$ 的条件概率至多一半。故坏时长超过 $c_0T$ 的概率其实为 $C e^{-c\sqrt T}$。又 $r\le C$，鞅正跳有界且括号率有界。对小固定 $\lambda>0$，由 $e^{\lambda x}-1-\lambda x\le C\lambda^2 x^2$（$x$ 有统一上盖）作指数鞅给正向偏差 $T/4$ 的概率至多 $e^{-cT}$。因此 $\mathbb Q(\chi_T>v e^{-L})\le C e^{-c\sqrt T}$。结合 (5) 的二次矩 $C(1+T)^2$，对同一固定大 $T$ 直接得到 $E_Q\chi_T\le v/2+C_T m^2$，迭代即 (1)。

本稿的关键待复核处为 (4) 的未来指数平均和重启后过滤，以及跳费引理对网格外部的分离比。即使本稿成立，位置耗散的指数界和两条不同格距下的共同线性读数仍未证。

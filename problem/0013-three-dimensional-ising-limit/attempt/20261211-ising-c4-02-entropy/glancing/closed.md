# 预解余量趋零的极限

Lacia，ising-max-02。沿用[一次预解 (1)–(8)](resolvent.md)及[定量二点 (1)–(2)](stability.md)。另用 03 [筛选传递首节与 (1)–(2)][transfer]、[真实低带的逼近 (3)–(4)][uniform]（Git blob 70bad846abce、c7a9ff2342c0）、[磁列连续性][magnet]与[有限阶投回后的除法 (2)–(3)](spin.md)各自候选输入。使用同一增广网的正质量、翻号奇部分。

## 结论

若 $X_i\to X$ 是题定模型实际切线紧集中的收敛列，则
$$
 \boxed{\qquad
       \mathcal D_{X_i}\longrightarrow0
             \quad\Longleftrightarrow\quad
          X\text{ 的磁场全律伸缩协变} .
      \qquad}                                                       \tag{1}
$$
特别在不含固定点的任何紧集上，$\mathcal D_X$ 都有严格正的共同下盖。与固定点集的距离趋零也与余量趋零等价，固定点集为空时约定距离为无穷。不需要已知固定静止角带交投影的跨切线连续性，也未推出该投影一般连续。

## 余量趋零时的参考长度

取任一子列，再取 $\gamma_i\to\gamma$。定量二点稿 (1) 给
$$
      K_X(r)=r^{-1-2\gamma},\qquad
      F_i(r)\to B_*(\gamma)r^{2\gamma}\quad(r>0) .
$$
用到了切线收敛下分离二点的连续性。特别 $\gamma\in[\delta_-,\delta_+]$。令 $d\mu=d(B_*(\gamma)r^{2\gamma})$，$\mathcal B$ 为[参考 Hankel 变换](order.md)的 $\gamma,B_*(\gamma)$ 版本，目标测度恰为 $\rho_X$，$I=J_X\mathcal B$。对每个 $t>0$，
$$
        \mathscr E_i[e^{-r^2/(2t)}]\longrightarrow
                                  I[e^{-r^2/(2t)}]                  \tag{2}
$$
为内部强收敛。确实[定量稿 (2)](stability.md)的右侧主项是
$t^{\gamma_i}2^{\gamma_i}B_i\Gamma(1+\gamma_i)J_{X_i}[e^{-t m^2/2}]$，用参考变换的 Gaussian 计算和磁列的强收敛。这里 $J_{X_i}$ 是单磁嵌入，$I$ 是从参考长度的等距。

由 Gaussian 张成稠密，(2) 对任一指标 $\mathbf1_{[0,r]}$ 仍成立。具体先在目标 $L^2(d\mu)$ 中用有限和逼近，再用 $F_i\to F$ 及共同幂界，固定误差的 $dF_i$ 二次范数趋于所需 $d\mu$ 二次范数，端点没有极限原子。所以
$$
              z_{r,0,X_i}\ \longrightarrow\
                    I\mathbf1_{[0,r]}\qquad(r>0).                   \tag{3}
$$
门槛随 $i$ 趋于 $r$ 也可以，由相容性两门槛之差的平方为 $F_i$ 增量。不能仅从 (3) 认定右边是极限切线真交带的 Riesz 向量。下文给补足这一点所需的支撑。

## 在有限层传递后除去质量因子

按 03 真实低带稿 (3)–(4) 的构造，对 $w\in\mathbf1_{\Lambda_X\le r}\mathcal K_X$，给定任意精度可用下列向量逼近。它有内部强代表 $w_i$，使 $\Lambda_{X_i}\le a<r$，$|S_{X_i}|\le j$，其中 $j$ 有限且在这次逼近中固定。可固定任意一份自由超滤子，保翻号奇。以下先把一个这种极限也记成 $w$，不要求其静止角为零。令实偶 $\chi$ 为 Schwartz 函数，$\chi(0)=1$，余弦支在 $[-1,1]$。固定 $\epsilon>0$。由 12 降阶或有限阶除法稿 (3)，
$$
       h_i=M_{X_i}^{2j}\mathbf1_{S_{X_i}=0}\chi(\epsilon M_{X_i})w_i
                  \in L^0_{a+\epsilon,X_i} .
$$
$h_i$ 强趋于同式给出的 $h$，由 03 筛选稿的强副本和 $M^{2j}\chi(\epsilon M)$ 有界。对 $a+\epsilon<s_1<s_2$，相容性给
$\langle z_{s_2,0,X_i}-z_{s_1,0,X_i},h_i\rangle=0$。以 (3) 取极限得到
$$
           I^*h\text{ 支在 }[0,a+\epsilon] .                        \tag{4}
$$
因 $J_X$ 是静止零行且交织质量，
$$
      m^{2j}J_X^*\chi(\epsilon M_X)w=\mathcal B(I^*h).
$$
右侧为指数型 $a+\epsilon$ 的偶整函数，除以 $m^{2j}$ 不会在零点产生极点，因左侧除后在 $L^2(d\rho_X)$。用[有限阶除法 (2)–(3)](spin.md#先在参考空间作投影)相同的 Beta 积分和 Fourier 支撑，得 $I^*\chi(\epsilon M_X)w$ 支在 $[0,a+\epsilon]$。先令 $\epsilon\downarrow0$，再对给定精度的 $w$ 用稠密性，得
$$
     I^*\mathbf1_{\Lambda_X\le r}
        =\mathbf1_{[0,r]} I^*\mathbf1_{\Lambda_X\le r}.
$$
凡是质量导数的阶数均先固定再取强极限，没有要求 $j$ 对逼近精度一致。

反向 $I\mathbf1_{[0,r]}$ 的全部像支在 $\Lambda_X\le r$，由 (3) 对小门槛应用再用阶梯窗稠密。故 $I$ 双向交织真实长度，因而 $X$ 的全律固定。也可直接用[原点条件 (2)](../origin/threshold.md)，因为对 $w\in L_a^0\cap\operatorname{Dom} M_X^2$，$I^*w$ 的参考长度至多 $a$，且 $J_X^*M_X^2w=m^2 J_X^*w$ 在零点值为零，$J_X^*w=\mathcal B I^*w$ 连续到零。

## 极限固定时的反向

若 $X$ 已固定，令 $F(r)=B_*(\gamma)r^{2\gamma}$。先给 $\liminf F_i(r)\ge F(r)$。在每一 $X_i$ 用
$$
              v_i=J_{X_i}[b_{\gamma+1}(rm)]
$$
作测试。它支在 $L^0_{r,X_i}$，首系数一，见[原点稿 (1) 后](../origin/threshold.md#一条切线)。$\|v_i\|^2\to\|v\|^2=1/F(r)$，由实轴幂降、共同磁质量累计及固定质量窗连续性；同理 $v_i$ 强趋于 $v$。因此下盖成立。

对反向上盖，取 $F_i(r)\to F'$ 的子列。$z_{r,0,X_i}$ 有内部弱极限 $w$，可用任意自由超滤子取其在强副本上的投影，$\|w\|^2\le F'$。因 $M,S,\Lambda$ 的有界演算保持强代表及长度无正原子，$w\in L^0_{r,X}$。对 $0<u<1/r$，用 06 稿及共同界，
$$
       \|\mathbf1_{M_X\le u}(w-F'\Phi_X)\|
                    \le C_r u^\eta h_X(u) .
$$
确实先以支在该带的光滑质量乘子测试弱极限，使用磁列强传递及 $h_{X_i}(u)\to h_X(u)$，再取光滑窗趋于指标。固定点的原磁质量无正原子，若全空间在门槛有原子也可先从稍大带下降。于是 $c_X(w)=F'$。由真实首系数范数得 $F'\le\sqrt{F(r)F'}$，故 $F'=F(r)$，且在 Cauchy 取等，$w=z_{r,0,X}$。普通范数收敛提升到内部强收敛。

于是三枚 $u_n$ 都强收敛，用 $F_i$ 一致幂界和相容性作有限阶梯逼近即得。$2+M^2$ 的有界预解也保持强代表，故 (1) 反向成立。这一段只用极限固定时单磁窗取到最优系数。

## 使用限制

(1) 跨切线使用 03 的传递候选，未作全链复核。即使有 (1)，一般时间平均的余量趋零也允许比率趋零的非固定段。本页不从时间平均直接宣布 C。结合[原格回归 (1)–(3)](../balance/return.md)，若非固定切线存在，可在离固定点集有正距离的紧集上检出该余量的共同正下界。其抹去仍待证明。

[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[uniform]: ../../20261211-ising-c4-03-even-channel/layer/uniform.md
[magnet]: ../../20261211-conformal-locality/horizon/pair.md#一个有界的原函数

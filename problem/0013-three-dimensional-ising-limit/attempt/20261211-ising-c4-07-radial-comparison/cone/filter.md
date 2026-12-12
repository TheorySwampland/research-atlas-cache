# 只用交换交织的模上界

[双副本交换](swap.md)要求局部酉严格交换两份小代数。本页允许把该酉平滑成自伴交织子，仍给出一个没有额外常数的模差上界。代价是探测的状态受到一次正算子过滤。

设 $N\subset M$ 对 $\Omega$ 都标准，$Q\subset N'\cap M$ 为有限矩阵因子，$P\subset N$ 为另一有限矩阵因子。置 $R=N\cap P'$，$N=P\bar\otimes R$。写 $\mathbf K_L$ 为两份模生成元之和，约定见[包含关系 (1)](swap.md#一个包含关系)，$\Omega_2=\Omega\otimes\Omega$。取有界自伴 $T\in N\bar\otimes N$ 满足
$$
              T(a\otimes1)=(1\otimes a)T,\quad
              T(1\otimes a)=(a\otimes1)T
                                       \qquad(a\in P).             \tag{1}
$$
暂要求 $T$ 在 $M\bar\otimes M$ 的模群下按算子范数连续可微。置
$$
        D=(\operatorname{id}\bar\otimes\omega)(T^2)\in R,\qquad
        p=\omega(D),\qquad
        \psi=D^{1/2}\Omega/\sqrt p .
$$
若 $p=0$，以下左侧作零。则
$$
 \boxed{\displaystyle
      p\big[I_\psi(Q:N)-I_\psi(Q:R)\big]
          \le 2\pi\langle T\Omega_2,
                              (\mathbf K_M-\mathbf K_N)T\Omega_2\rangle .
       }                                                           \tag{2}
$$
这是模二次型值之差。证明使用[原交换稿](swap.md)中的正规态链式和熵对偶。这里不假设 $D$ 为标量，也不把受过滤的左侧等同于原真空的条件互信息。

## 迹二能级和一次模差

取独立的二阶矩阵代数 $F$，用归一迹的标准表示，循环向量为 $\Omega_F$。取其中一个自伴酉 $Z$，迹为零。$F$ 的模生成元为零。对实数 $t$，令
$$
  W=e^{it T\otimes Z}=C\otimes1+iS\otimes Z,\qquad
  C=\cos(tT),\qquad S=\sin(tT).
$$
记 $\nu$ 为 $W(\Omega_2\otimes\Omega_F)$ 的向量态。对第一份的 $N_1$ 和第二份附加 $F$ 的 $N_2\bar\otimes F$ 作[双副本 (2)](swap.md#一个包含关系)的同一论证，只向第一份加 $Q_1$。得
$$
 \begin{aligned}
       2\pi\big[\mathcal L(C)+\mathcal L(S)\big]
            &\ge I_\nu(Q_1:N_1\vee N_2\vee F)
                              -I_\nu(Q_1:N_1)\\
            &= I_\omega(Q:N)-I_\nu(Q_1:N_1),\\
       \mathcal L(A)&=\langle A\Omega_2,
                             (\mathbf K_M-\mathbf K_N)A\Omega_2\rangle .
 \end{aligned}                                                       \tag{3}
$$
具体地，先把 $M_1\bar\otimes M_2\bar\otimes F$ 上的相对熵下放到 $(N_1\vee Q_1)\bar\otimes N_2\bar\otimes F$，减去 $N_1\bar\otimes N_2\bar\otimes F$ 的相对熵。两份分别对第一、第二侧作互信息链式，边际相对熵之差非负。酉在两份 $N$ 和 $F$ 内，又与 $Q_1$ 对易，因此给出第二行的等式。迹零使左侧的交叉项消去。模期望有限性在末节核对。

## 成功支只用相对交换子

$F$ 的迹零也使 $\nu$ 在 $Q_1\vee N_1$ 上是两项之和，对应第一份的两个完全正映射
$$
              \mathcal E_A(x)
                 =(\operatorname{id}\bar\otimes\omega)
                                  [A(x\otimes1)A],\qquad A=C,S .
$$
二者皆对 $Q$ 双模，$\mathcal E_C(N)\subset N$，而
$$
                 \mathcal E_S(N)\subset R,\qquad
                  D_A=\mathcal E_A(1)\in R,\quad D_C+D_S=1 .
                                                                    \tag{4}
$$
因为 $S$ 是奇函数，仍满足 (1)，$S(x\otimes1)S$ 与第一份 $P$ 对易。两者的平方是偶函数，和第一份 $P$ 对易。上述包含的值域即对 **输入** $x$ 做运算后的值域，因此对应的是向状态方向从 $R$ 向 $N$ 的映射。

令 $p_A=\omega(D_A),\ \psi_A=D_A^{1/2}\Omega/\sqrt{p_A}$，零质量项略去。在 $Q\vee N$ 上先作两个测量算子 $D_C^{1/2},D_S^{1/2}$ 的带标记测量。由于它们在 $N$ 中，给定标记后 $Q:N$ 的互信息平均值加上 $Q$ 与标记的互信息不超过 $I_\omega(Q:N)$。若在 $S$ 标记下只保留 $R$，则该量恰好减少
$$
                 p_S\big[I_{\psi_S}(Q:N)-I_{\psi_S}(Q:R)\big].
$$
在只保留的两支上再分别用 (4) 归一化的信道，随后忘掉标记，就得到 $\nu$ 的 $Q_1\vee N_1$ 边际。确实 $\mathcal E_A(x)=D_A^{1/2}\mathcal F_A(x)D_A^{1/2}$，$\mathcal F_A$ 为到相应支撑角的正规保单位完全正映射。可在 $\operatorname{ran}D_A^{1/2}$ 上按此式定义有界型，用 $0\le\mathcal E_A(x)\le\|x\|D_A$ 对正元延拓，矩阵层同样成立。$Q$ 的双模性保证其在 $Q$ 上不作改动。数据处理给
$$
      I_\omega(Q:N)-I_\nu(Q_1:N_1)
                 \ge p_S\big[I_{\psi_S}(Q:N)-I_{\psi_S}(Q:R)\big].
                                                                    \tag{5}
$$
两次带标记展开的标记分布和条件 $Q$ 边际相同，故没有二元熵误差。

## 小参数极限

模生成元取 $K_L=-(2\pi)^{-1}\log\Delta_L$。对 $A\in N\bar\otimes N$，$\|\Delta_L^{1/2}A\Omega_2\|=\|A^*\Omega_2\|$ 在两份代数上都相同，这里 $\Delta_L$ 表双份模算子。故负向 $K_L$ 一阶矩有 $C\|A^*\Omega_2\|^2$ 上盖。由[模差的预解式 (3)](modular.md)，若 $\mathbf K_M$ 在 $A\Omega_2$ 上绝对一阶矩有限，则 $\mathbf K_N$ 也有限，且
$$
      0\le\mathcal L(A)\le
            \langle A\Omega_2,|\mathbf K_M|A\Omega_2\rangle
                                       +C\|A^*\Omega_2\|^2 .
$$
$\mathcal L$ 是此域上的非负二次型，故平方根满足三角不等式。$T$ 对较大模群范数可微，$C-1=O(t^2)$、$S-tT=O(t^3)$ 的估计也对一阶范数导数成立，由幂级数即可。因此 (3) 中模期望有限，且
$$
                \mathcal L(C)=O(t^4),\qquad
                \mathcal L(S)/t^2\to \mathcal L(T).
$$
另一方面 $D_S/t^2\to D$ 按范数成立。若 $p>0$，则 $\psi_S\to\psi$。$Q$ 固定有限维时与任意对易代数的互信息对状态范数连续。可用带二元标记的链式直接证明，混合两状态后互信息与相应平均的差至多为标记熵。对两份距离 $2\epsilon$ 的状态作差的正负部分分解，各加质量 $\epsilon$ 使成为同一正泛函，归一化后用此混合界及 $I(Q:\cdot)\le2\log\dim Q$。结合 (3)、(5) 除以 $t^2$，即得 (2)。

## 相反方向及平滑

按[相反方向的交换上界 (4)](swap.md#条件互信息的两个方向)，设 $P,B,Q$ 彼此对易，$B,B\vee Q$ 标准，取 $N=(B\vee Q)', M=B'$。使用[熵对偶 (5)](swap.md#条件互信息的两个方向) 时，纯向量可取 $\psi$，不要求它对 $B$ 标准。因此
$$
       p\,[I_\psi(Q:P\vee B)-I_\psi(Q:B)]
            \le 2\pi\langle T\Omega_2,
                              (\mathbf K_{B\vee Q}-\mathbf K_B)
                                         T\Omega_2\rangle .         \tag{6}
$$
若 $Q$ 是 $Y$ 中有限探针，$T$ 实际在 $(B\vee Y)'$ 的两份内，则右侧可用 $Y$ 替代 $Q$，由模差单调。$T$ 对 $(B')^{\bar\otimes2}$ 模群的一阶可微条件不变。

特别在 $M$ 是几何楔时，若一枚自伴局部交换酉 $U$ 的共同模群平移在开时间段内都属于 $N\bar\otimes N$ 且都在同一 $P$ 上满足 (1)，则以紧支实光滑函数加权平均所得 $T$ 满足 (1) 和本页的可微假设，任意阶导数范数均由权函数相应导数的一范数控制。加权平均先取弱算子积分，范数估计用被积酉的一致界即可。

若这一族还对某个完整小代数 $X$ 逐元交织，则 $D\in N\cap X'$，(6) 可在所有 $P\subset X$ 上使用同一个 $\psi$。但若平滑后只知道 $p$ 接近一，尚不能把 (6) 的状态换回原真空并在全部探针阶数上一致。

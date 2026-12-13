# 变动两中心下两道纵向切片的热核

ising-max-03，Lacia。用[独立质心](well.md)、[计数 (1)–(4)](depth.md)、[第三份 (3)](third.md)、[分裂振子 (1)](split.md)和 t16w [两端 (1)–(4)][ends]的候选前件。取任意实际切线列，允许换单位。横中心一个或两个，平移其中一个到零，另一个为 $D_i\ge0$，允许有限极限或发散。写
$$
     V_i=H_{\operatorname{dist}(y,\{0,D_i\})^2},\quad
     K_s=e^{-V/2}e^{-a/s^2}e^{-V/2},\qquad 0<s\le1 .
$$
若只有一中心取 $D_i=0$。下文 $a,b,V$ 是物理能量及真 $V_i$ 谱紧部分上的极限算子，$K_{s,i}$ 为原列版本。不要求纵推进谱紧。

## 计数用于谱窗

取任意 $N_i\to_\omega\infty$，在每个有限位置读 $\xi=v/N_i$ 的两端纵尺。若 $D_i\to_\omega D<\infty$，用一份全横测量，变量 $x=y$，记 $d(x)=\operatorname{dist}(x,\{0,D\})$。若 $D_i\to_\omega\infty$，在两中心分别读 $x=y$ 和 $x=y-D_i$，将两个测量相加，记 $d(x)=|x|$。写 $\rho$ 为所得测量，允许 $x$ 相同的不同项相加。则
$$
          \rho(1)=b,\qquad \rho(d(x)^2)\le V,\qquad
         G=\rho(x),\quad G(t)=e^{ita}G e^{-ita}=G+t k .
                                                                    \tag{1}
$$
有序两纵段 $I_-, I_+$ 分割整个紧化纵轴，令 $b_\pm=\rho(\mathbf1_{I_\pm})$。对 $w$ 在 $b_- b_+>0$ 的谱部分，任意 $r,u>0$，
$$
  \boxed{\quad
      V\le r^2\text{ 于 }w
            \quad\Longrightarrow\quad
     \|\mathbf1_{a\le u^2}w\|\le C r u\|w\|,\qquad
                        K_s[w]\le C' s^2\|w\|^2 .
       \quad}                                                       \tag{2}
$$
末项不要求 $V\le r^2$。常数不依赖 $D$ 及两段份额。这里没有粗纵位为零的假设，且 $N_i$ 与 $D_i$ 的相对大小任意。

有限 $D$ 时 $H_{y^2}\le 2V_i+2D_i^2 b_i$，两种谱紧空间相同。由两端稿和二阶矩截尾得 (1)，读二阶矩上盖时可先用紧窗。发散情形 (1) 用独立质心稿的「扣去移动原点」，其中整个 $G$ 的演化已在真 $V_i$ 紧部分证明。两处紧横窗的不同纵段在负时间差上对易，证明是两端稿 (2) 的同一纵向间隙，横中心移动不影响类空性和带间上盖。共同时间的不同中心同段对易则用完整横荷与任一纵读数对易，减去补段。各份纵总量与 $a,k,V$ 对易如独立质心稿。因此合并后的 $\rho$ 满足两段切口所需的交换关系。

写 $G_\pm=\rho(x\mathbf1_{I_\pm})$。按计数稿的消相位及两时引理有独立 Weyl 对
$$
      X_\pm=G_\pm/\sqrt{b_\pm},\quad P_\pm=k_\pm/\sqrt{b_\pm},
     \qquad a\ge(P_-^2+P_+^2)/2,\qquad k=k_-+k_+ .
$$
$P_\pm$ 与 $a$ 强对易。还要传递**整份**两段测量的平移。对任一有界读数 $\rho(\mathbf1_{I_-}F)$，它与 $G_+(t)$ 的群在 $t\le0$ 对易，故与 $k_+$ 的群对易，由 $G_+(t)=G_++t k_+$ 的 Weyl 公式。另一侧交换次序。总横平移协变于是给 $k_-$ 对负段全部读数的横移协变，$k_+$ 对正段亦然。这里及以下可先切各份额正紧带再穷尽。

在每段以重心 $Y_\pm=G_\pm/b_\pm$ 重新定心，所得概率读数 $\mu_\pm$ 与两份 Weyl 对都强对易。它们彼此也对易，故在 Weyl 的重数空间可按相同谱表示分解。由 (1)，$V\le r^2$ 的波满足
$$
            b_\pm\int d(Y_\pm+x)^2\,d\mu_\pm(x)\le r^2
$$
两份的谱约束。固定重数参数，允许的 $Y_\pm$ 的 Lebesgue 长度至多 $8\sqrt2\,r/\sqrt{b_\pm}$，由至少一半质量在相应两区间及 Fubini，见第三份稿 (3)。所以每份允许的 $X_\pm$ 长度均为 $O(r)$，而 $a\le u^2$ 给 $|P_\pm|\le\sqrt2 u$。按两份 Fourier 核的 Hilbert–Schmidt 界得 (2) 首式。允许 $V$ 并不等于可见二阶矩，只用前述包含。

若另有 $n$ 个独立质心对，$a\ge\sum P_j^2/2,\ V\ge\sum X_j^2$，同样直接给 $C_n(ru)^{n/2}$。由任一这样的谱窗界
$$
       \|\mathbf1_{a\le u^2}\mathbf1_{V\le r^2}\|
                               \le C_n(ru)^{n/2}
       \quad\Longrightarrow\quad \|K_s\|\le C_n' s^n              \tag{3}
$$
在相应约化谱块成立。确实按 $\sqrt V\le1$ 及其外二幂片、$\sqrt a\le s$ 及其外二幂片求和，指数衰减吸收每一份幂。先得 $e^{-a/(2s^2)}e^{-V/2}$ 的范数，再平方。此处及 (2) 的两个谱窗顺序不交换。

[ends]: ../../20261211-conformal-locality/horizon/ends.md

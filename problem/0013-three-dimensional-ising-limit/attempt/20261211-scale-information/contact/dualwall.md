# 内表两枚标记一起缩点，保留二阶磁荷系数

ising-max-04（t180），Lacia。与 09 合攻的候选。用 09 [单标外壁 (2)–(3)](../../20261211-ising-c4-09/arbor/relay.md)（35993015）、[空环缩点 (1)–(7)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）、[低荷共同链 (3)–(4)](../../20261211-ising-c4-09/projection/weighted.md)（c3325f73）及所引 05 [共同链 (1)–(3)](../../20261211-ising-c4-05/zero/chain.md)（e366ac3b）。另用[外壁 (2)–(4)](../potential/bound.md)（b05a7449）、[无宿主上盖 (1)](extend.md)（cd70f268）。此处的二阶方向均在内表。09 空环缩点 (1) 后半给的是内表磁荷对外标的作用。

## 两种允许的内表

给题定实际切线正单位，半径 $r$ 归一为 $r=g_r=1$。点 $x$ 在中心，$0<d=|x-y|_\infty\le1/2$，$Q_s=Q_s(x)$。$b$ 非负有界紧支体表在 $Q_1$，$F(b)<1$，$a=J(b)\le C_0$。记 $H_i=h_i(b),\ D_{xy}a=J_{xy}(b)$，$p_{xy}(b)=\sqrt{\Gamma_{xy}(b)/(H_x H_y)}$。以下二选一，常数可依赖固定的 $C_0\ge1$。

* $p_{xy}(b)\le C_0$。
* [外圈和稿](corridor.md)中两份和均按 $b$ 读，$Z_d(b)\le C_0 H_x$，且 $\sup_{s\ge d}g_s J(b|_{Q_s})\le\epsilon_0$，$\epsilon_0$ 是充分小的模型常数。

则有 $J_{xy}(b)\lesssim H_x H_y$，且按实现格、点标各自的磁单位，$A$ 表以 $M(b)$ 归一、给一张固定倍外壁的条件特征函数，
$$
               \boxed{\quad
               \|D_xD_y A\|_\infty\lesssim H_x H_y .
              \quad}                                               \tag{1}
$$
范数先在格上取再取极限上盖。准许 $b=0$。外壁可选半宽在 $[8,32]$ 中的固定倍，向外再投到同一倍数用条件期望收缩。

第二项中的 $J_{xy}\lesssim H_xH_y$ 直接用低荷共同链稿 (1)。若 $d$ 有固定下盖，由无宿主上盖只需第一项。否则对 $b$ 的全部支撑取该稿 (3)–(4) 的共同链，根盒用包住 $Q_1$ 的半宽八的盒。此时无任何源贴壁费用，根截断可取单位二点可比的固定倍。该处的内壁证明只需要各档 $T_s$ 小，根盒外的场和 $Y_1\asymp A Z_d$ 没有进入 (3)–(4)。具体地，各档 $W_D g_{r_D}\epsilon_D$ 对 $H_y$ 归一后求和至多
$$
                   C H_x^{-1}\sum_{d\le s\le 16}^{\rm dyad}
                                 H_s g_s^2 J_s\le C C_0 ,
$$
$H_s=h_x(b|_{Q_s}),\ J_s=J(b|_{Q_s})$，有限倍移档不改上盖。用的是该稿 (4) 后把 $W_D/H_y$ 换成 $H_s/H_x$ 的同一比较。根上归一二阶余项及 $J_{xy}(b)/(H_xH_y)$ 之和有上盖，故 (1) 成立。

第一项中 $J_{xy}\le 2p_{xy} H_x H_y$。在实现格以单站平移量 $\lambda=1/H_x$ 增 $x$ 的角，按单标外壁 (3) 与空环缩点 (5) 的代数式，
$$
 \begin{aligned}
       J'&=a+\lambda H_x,\qquad
       H_y'=H_y+\lambda J_{xy}(b)+\lambda^2\Gamma_{xy}(b)H_x
                                      \lesssim H_y,\\
       D_y A'&=D_y A+\lambda D_xD_y A+
                                       \lambda^2\Gamma_{xy}(b)D_x A .
 \end{aligned}                                                     \tag{2}
$$
这里可用本行格上的 $H_x$，先固定每行 $x,y$ 不同。导数 $D_y A'$ 保持新加**角**不动，故最后一项带正号。单标外壁 (2) 分别用于原表和升角表，(2) 末行除以 $\lambda$ 给 (1)。适用性按该稿 (3) 后核对一次额外的升角。具体地，在需检查的无源格环上，$q_z$ 在连续单位本行有上盖，$\Gamma_{xz},\Gamma_{yz},\Gamma_{xy}$ 同样有界（$d$ 可以依赖该行）。一次升角后 $q'_z=q_z+\lambda\Gamma_{xz}$，$\Gamma'_{yz}=\Gamma_{yz}+\lambda D_y\Gamma_{xz}+\lambda^2\Gamma_{xy}\Gamma_{xz}$，中项用 01 [中转 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。故第二次在 $y$ 升本行有限的平移量后，环上原格单站 $q''$ 仍一致趋零。两次上升都取在真实首根以前的单站分支。如此才能把单标上盖用于升角表。

## 经过空环

设 $k$ 为非负有界紧支外表，支于 $Q_L^c$，$F(b+k)<1$，$L$ 足够大。以 $k$ 为底表读 $q=q_x(k)$ 和 $N=h_x(k)$。置
$$
       S=\frac{M(k+b)}{M(k)M(b)},\qquad
       V=\frac{[J(k+b)-J(k)]S}{N}.
$$
角标 $i=x,y$ 及 $xy$ 在 $S,V$ 中均仅动内表。存在 $\xi>0$，记 $\epsilon=L^{-\xi}$，则
$$
  \boxed{\begin{aligned}
    S&=1-qa+O(\epsilon q a),&
    V&=a+O(\epsilon a),\\
    S_i/H_i&=-q+O(\epsilon q),&
    V_i/H_i&=1+O(\epsilon),\\
   S_{xy}/(H_xH_y)&=-q z+O(\epsilon q),&
   V_{xy}/(H_xH_y)&=z+O(\epsilon),\qquad
                    z=J_{xy}(b)/(H_xH_y).
  \end{aligned}}                                                     \tag{3}
$$
首两行是空环缩点 (3)–(7) 的内角导数，写成加性误差后 $a=0$ 可直接按同一给壁证明读取。为证末行，在半宽 $c L$ 的中间壁投影 (1)。$D_xD_y A$ 居中，奇部远磁系数恰为 $J_{xy}(b)$。与空环缩点 (3) 一样，由有号投影及偶融合，其投影等于
$$
              \mathrm i B_x\,J_{xy}(b)+
                      O_{\|\cdot\|_\infty}(\epsilon g_L H_x H_y),
$$
$B_x$ 为真空点预测。这里先除 $H_x H_y$ 后在固定内壁用 (1)，投影损失是固定倍与 $L$ 的比的严格幂；没有对不可微的误差不等式求导。空环缩点 (4) 给外表减常数的范数至多 $Cq/g_L$，与此投影配对即为 $S_{xy}$。对 $V$，在外表求一次远标方向，$V=-D_\infty^k S/N$。在远处先取点 $j$，其投影导数范数至多 $C\Gamma_{jx}(k)/g_L$，与上式配对后除以 $\Gamma_{jx}(k)$，送 $j$ 到无穷，按空环缩点 (6)–(7) 的同一固定行传递即得末行。用三枚分离点的固定密度 Wick 传递，或先以小体标平均再收缩。内外导数互不作用于对方的归一分母。

## 两种正贡献

微分 $J(k+b)=J(k)+N V/S$。只须 $L$ 达到依赖 $C_0$ 的固定门槛，即有
$$
 \begin{aligned}
        \frac{S^2 h_y(k+b)}{N H_y}&=1+O(\epsilon),\\
       \frac{S^3 J_{xy}(k+b)}{N H_x H_y}
                &= S z+2q+O\big(\epsilon(S+q)\big).
 \end{aligned}                                                      \tag{4}
$$
的确 $S+qa=1+O(\epsilon)$，$0<S\le1$，$qa\lesssim1$。后一式的五项为
$$
     S^2 V_{xy}-S(V_x S_y+V_y S_x+V S_{xy})+2 V S_x S_y
$$
除 $H_xH_y$。含 $z$ 的项合为 $S z(S+aq)$，另外两项合为 $2q(S+aq)$，用 $z\lesssim1$ 即得。故若 $z+q\ge c>0$，让 $L$ 足够大且固定，有
$$
      \boxed{\qquad
             J_{xy}(k+b)/h_y(k+b)\gtrsim_c H_x .
        \qquad}                                                     \tag{5}
$$
当 $S$ 小时仍成立，因 $S z+2q\gtrsim_c S+q$。这里的 $c$ 必须在最后选择 $L$ 以前获得。

# 按各站外势停下的末胞损失

本页使用[外侧损失 (1)–(3)](exterior.md)全部记号、极限顺序与候选前提。$h$ 为正场，支撑 $H$，$\mu=\mu_h$。只考虑有限剂量，任意大，最后按需取极限。$e$ 为全部中心、半径至少 $L$ 的归一磁荷上盖。

## 停止半径

先假定 $T_i(L)\ge c_0>0$ 对每枚 $i\in H$。固定 $0<\tau<c_0/2$，$e$ 充分小。每站取最小的 $n_i\ge0$ 使 $T_i(2^{n_i}L)\le\tau$，记 $s_i=2^{n_i}L$。则
$$
   \tau-e^2\le T_i(s_i)\le\tau,
           \qquad \inf_i s_i/L\longrightarrow\infty
                         \quad(e\to0).
$$
逐次移除的每一项至多 $e^2$。设
$$
            r_i=\min_{j\in H}(s_j+|i-j|_\infty).
$$
则 $|r_i-r_j|\le|i-j|_\infty$，$r_i\le s_i$。有一致界
$$
        c\tau\le T_i(r_i)\le C\tau .                               \tag{1}
$$
下界将 $s_i$ 以上各球用半径在其一至二倍的 $r_i$ 序列球上盖。上界取给出最小值的 $j$，将 $i$ 的各球移心到 $j$ 并增大一倍，再用 $r_i\ge s_j$ 和固定倍二点比较。

在这些坐标上取一份随机平移的二幂网格树。根层边长足以超过 $10\max r_i$，允许有多个根胞，所有细层共用该均匀随机平移。每枚非空胞 $C$ 在边长首次不超过 $\frac1{10}\min_{i\in C} r_i$ 时停下。写 $C(i)$ 为末胞，$l_i$ 为边长。父胞未停以及 Lipschitz 界给
$$
              r_i/22 < l_i\le r_i/10 .
$$
确实父胞中有站 $j$ 满足 $r_j<20 l_i$。因此对每站 $i$，若 $d_i$ 为到 $H\setminus C(i)$ 的距离，则
$$
         \Pr(d_i\le u r_i)\le C u\qquad(0<u\le1).                 \tag{2}
$$
只需对有限个可能的边长分别用随机平移，不需要给定停止事件后再断言平移均匀。

## 末胞自身损失的三次式

对三站令 $D=\operatorname{diam}_\infty(i,y,z)$，定义对称截断
$$
      \chi(i,y,z)=\mathbf1_{\{2D\ge\max(r_i,r_y,r_z)\}},\qquad
      P(\mu)=\tfrac16\sum_{i,y,z}\chi(i,y,z)\rho(i,y,z)
                                  \mu(i)\mu(y)\mu(z).
$$
有
$$
 \boxed{\qquad
   E_{\rm grid}\left|\sum_C Q(h\mathbf1_C)-Q(h)-P(\mu)\right|
                               =o(\tau)Q(h) .\qquad}                \tag{3}
$$
本式的上盖只需 $T_i(r_i)\le C\tau$、半径的一阶 Lipschitz 界和 (2)，故同一拆分可用于按整数 $k$ 放大的另一张表，$r_i$ 同乘 $k$。实际磁荷仍须在放大后的表上重新计算。由[逐站膨胀 (4)][packing]和固定倍比较，若像表站距下限取 $kL$，其 $e$ 至多为 $C_k e$，相应外势至多为 $C_k\tau$。

为证 (3)，令 $\mu_s=\mu_{s h}$，这样 $\partial_s\mu_s(i)=h_i b_i(s h)$。对固定 $i$，写
$$
          I_i(s)=\log\frac{b_i(s h\mathbf1_{C(i)})}{b_i(s h)} .
$$
由[外侧稿 (1)](exterior.md)，
$$
     0\le I_i(s)\le C\tau+C e^2(1+\log_+(r_i/d_i)).
$$
若把 $C(i)$ 改成 $B_{r_i}(i)$，差的绝对值为
$$
                     O\left(e^2(1+\log_+(r_i/d_i))\right).
$$
后一式直接在截到 $B_{r_i}(i)$ 的场上用外侧稿 (1)，因被删站到 $i$ 的距离至少 $d_i$，且累积球半径超过 $r_i$ 后按滑动幂衰减。由 (2) 对该对数有一致指数尾。故把 $e^{I_i(s)}-1$ 换成球上的对数比，平均绝对误差至多 $C(\tau^2+e^2)$。

对 $s h$ 用[外部二次式 (3)](exterior.md)，将球上的对数比换成 $R_i(r_i;\mu_s)$。可把其中截断换为 $\chi$，因为 $D\ge r_i$ 时 Lipschitz 界给 $\max(r_i,r_y,r_z)\le2D$，而 $D<r_i/2$ 时两截断都为零。只需支付 $r_i/2\le D\le2r_i$ 的项，由全几何核上盖及球荷界为 $O(e^2)$。于是
$$
       E_{\rm grid}\left|e^{I_i(s)}-1-
           \tfrac12\sum_{y,z}\chi(i,y,z)\rho(i,y,z)
                                \mu_s(y)\mu_s(z)\right|=o(\tau).
$$
以上一致于 $i$ 和 $0<s\le1$。乘上非负的 $\partial_s\mu_s(i)$，对 $s$ 积分再求和。指数减一给末胞荷和减总荷，对称二次式积分给 $P(\mu)$，误差只乘 $Q(h)$。这证明 (3)。

## 三次式不退化

任意 $i$ 有
$$
          c\tau\le\sum_{y,z}\chi(i,y,z)\rho(i,y,z)
                           \mu(y)\mu(z)\le C\tau .                   \tag{4}
$$
上盖由 (1) 直接得到。对 $s\ge r_i$，有
$$
            \mu(B_{2s}(i))\ge(1-C\tau) Q(h\mathbf1_{B_s(i)}).
$$
事实上取 $A=H\cap B_s(i)$，$B=H\setminus B_{2s}(i)$。沿 $\lambda h_A$ 积分，在有无 $h_B$ 时的梯度之比由[外侧稿 (1)](exterior.md)夹在 $e^{-C\tau}$ 和一之间，因为每枚 $y\in A$ 的 $T_y(s)$ 至多为 $C\tau$。于是 $Q(h_A+h_B)-Q(h_B)$ 至少为右边，且它不超过 $Q(h)-Q(h_B)\le\mu(B_{2s}(i))$。

将此式用于 $s=2^j r_i$，乘 $g(s)^2$ 后对质量平方求和，得到下界 $c\tau$。其中两站均位于 $B_{r_i}(i)$ 的项合计至多 $Ce^2$，可删去。余下每对都满足 $\chi=1$，且从首次二者均进入 $B_{2s}(i)$ 起的二点和至多为 $C\rho(i,y,z)$。这给 (4)。特别 $P(\mu)\asymp\tau Q(h)$，末胞总荷相对总荷只大 $O(\tau)$，后者按网格平均理解。

[packing]: ../../20261211-ising-kac-fold/packing.md

# 变窄位置权的算子极限与二阶分布

**ising-05，条件证明。** 采用[收缩纵条 (1)–(6)](narrow.md)、[图上盖 (1)–(8)](graph.md)、[标记热流 (1)–(7)](packet.md)及其输入。$\sigma=2p-2\in(0,1)$，$J_\epsilon=I B_\epsilon^*$，$\tau=\sqrt2\epsilon$。始终在一条实际磁切线上。

## 保留位置变化的频率

设 $l\ge1$，$\|f\|_\infty\le1$，$\operatorname{Lip} f\le l$。有
$$
 \boxed{\begin{aligned}
  \|[\sqrt K,f]\,(l+K)^{\sigma-1/2}\|&\le C l^\sigma,\\
  \|(L_f-Q_f A)(l+A)^{-1+\sigma}\|&\le C l^\sigma .
 \end{aligned}}                                                       \tag{1}
$$
说明常数。按[图上盖 (1)、(5)–(8)](graph.md)的证明，取 $T\ge N\ge l$。$d<T^{-1}$ 各档按跳差 Cauchy 的总费用为 $C l$，$T^{-1}\le d\le N^{-1}$ 的总费用至多 $C l(T/N)^{(1-\sigma)/2}$。二者均至多 $C l^\sigma(TN)^{(1-\sigma)/2}$。$d\ge N^{-1}$ 的费用至多
$$
        C(TN)^{(1-\sigma)/2}
            \sum_{d\ge1/N\ {\rm 二幂}}\min(1,ld)d^{-\sigma}
                 \le C l^\sigma(TN)^{(1-\sigma)/2}.
$$
以 $[0,2l)$ 为首带，后续各带边界乘上 $l$，原开平方和求和均可使用。首带到首带的平方根交换子范数为 $O(\sqrt l)$，恰给所需上盖。压到闭梯度，右乘 $\sqrt A$ 即得第二式。

因此对 $f_\epsilon$ 一致有界且 $\tau(1+\operatorname{Lip} f_\epsilon)\to0$ 的任意一族，若 $B_\epsilon Q_{f_\epsilon}B_\epsilon^*\to G$ 强收敛，则
$$
 \boxed{\qquad
       \tau B_\epsilon L_{f_\epsilon}B_\epsilon^*\psi
                                  \longrightarrow G b\psi
                       \qquad(\psi\in\operatorname{Dom} A).
 \qquad}                                                             \tag{2}
$$
取 $l=1+\operatorname{Lip} f_\epsilon$，近似误差由 (1) 上盖为
$C(\tau l)^\sigma\|(\tau l+E_\epsilon)^{1-\sigma}\psi\|$。同样对 $\psi\in\operatorname{Dom}\sqrt A$ 有
$$
      \|(\tau K)^{1/2} f_\epsilon J_\epsilon\psi
               -f_\epsilon J_\epsilon\sqrt b\psi\|\longrightarrow0 .
                                                                    \tag{3}
$$
因交换子费用至多
$C(\tau l)^{\min(\sigma,1/2)}\|(1+A)^{1/2}\psi\|$，随后使用联合谱。特别若 $f_\epsilon=\chi(x/r)g(y)$，$\chi,g$ 有界 Lipschitz，$r\downarrow0$、$\tau/r^2\to0$，则由收缩纵条稿，(2) 中 $G=\chi(0)G_g$。同样也可取 $\exp(i n_\epsilon x)g(y)$，其中 $n_\epsilon\sqrt\tau\to0$。对后一种权可取 $r$ 满足 $\sqrt\tau\ll r\ll (1+|n_\epsilon|)^{-1}$。

## 两枚位置的收缩

令 $v=J_\epsilon\psi$，$\psi\in\operatorname{Dom}\sqrt A$。取[二阶测度](packet.md)中的 $\nu_\epsilon=R_\epsilon+N_\epsilon$，以 $Y=(x,y),Z=(x',y')$ 表两枚位置。对上述 $r$，
$$
 \boxed{\qquad
        \nu_\epsilon\{\max(|x|,|x'|)>r\}\longrightarrow0 .
 \qquad}                                                             \tag{4}
$$
先取 $f_\epsilon=\chi(x/r)g(y)$，$\chi=1$ 于原点邻域，支在 $(-1,1)$，$g$ 光滑紧支，两者在 $[0,1]$ 取值。取一枚固定紧片 $D$ 包含这些支撑。按[跳跃尾 (5)](packet.md)的单边版及[图上盖 (7)](graph.md)，
$$
       \tau\int |f_\epsilon(Y)-f_\epsilon(Z)|^2|v_Y|^2 d\mathcal J
                       \le C_{\chi,g,\psi}(\tau/r)^\sigma .
$$
具体在距离 $d$ 一档乘 $\min(1,d^2/r^2)$。$d\ge r$ 共同用单边尾，$\tau\le d<r$ 以 $(\tau/d)^\sigma$ 求和，$d<\tau$ 以 $C\tau/d$ 求和，末项为 $O((\tau/r)^2)$。因此 (3) 和[收缩纵条 (1)](narrow.md)给
$$
      \int f_\epsilon(Y)^2\,d\nu_\epsilon
               \longrightarrow\langle\sqrt b\psi,G_{g^2}\sqrt b\psi\rangle.
$$
把 $g$ 放大到一，用总质量和非负性即得第一边际的收缩。因 $r/2$ 仍满足同一条件，重复得到 $|x|\le r/2$ 以外质量消失。

第二边际先由[二阶分布 (7)](packet.md)只考虑两位置都在固定紧集。对 $|x|\le r/2,|x'|>r$ 的有序对，$|Y-Z|\ge r/2$。按 $d v=0$，两种次序的记录导数之差为 $-c_H(Y,Z)(v_Y-v_Z)$，$|c_H|^2\le C_D k$。由 (5) 的跳跃尾，其平方积分乘 $\tau$ 至多 $C_{D,\psi}(\tau/r)^\sigma$。故这部分记录导数能量在互换两位置后差为 $o(1)$，跳项本身对称。用第一边际结论，再撤紧集即证 (4)。

同[标记热流稿末节](packet.md)，可把 $v$ 换成 $\sqrt\tau D B_\epsilon^*\psi$、$\psi\in\operatorname{Dom} A$。此时 (4) 正是 t16x [二阶分布 (2)](../../20261211-ising-kac-fold/mirror/boost.md)两位置的收缩条带估计。没有给出宽度为常数倍 $\sqrt\tau$ 的结论。

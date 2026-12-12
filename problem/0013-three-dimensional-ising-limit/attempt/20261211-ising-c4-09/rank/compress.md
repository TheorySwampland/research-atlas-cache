# 对数导数大时保留整份磁荷的硬删窗

本端 ising-09，Lacia。候选推导。场对和额外同窗三次一致严格差按[低剂量分解](ladder.md#量词)。用[软法向的局部方向 (4)](descent.md#两步局部选取)、[高荷链 (8)](ladder.md#沿着同一点继续)、[全树指数尾 (2)](packing.md#结论)和 01 端[磁荷凸性][convex]。以下不要求整窗质量单位下紧性，不要求 $J_Z(y)$ 上盖或下盖。允许 $W$ 侧已经略过自己的第一枚根。

## 结论

取非空非负有界紧支体窗列 $y$，各份分别有界。设
$$
     F_Z(y)<1,\qquad F_W(y)\le1+o(1),\qquad
     q=J_Z(y),\qquad
     A=\frac{DJ_Z(y)[y]}q\longrightarrow\infty,\qquad
     \xi(h)=\frac{DJ_Z(y)[hy]}{Aq}.
$$
给定任意 $0<b<1$ 从下趋一，记 $R=s(y)$ 为本质支撑的最大范数直径，$q_b=J_Z(by)$。存在紧集 $E$ 及实数 $c\ge1$，使
$$
 \boxed{\begin{gathered}
       \xi(E)\to1,\qquad
          \mathcal H_g(E)=o\big(\min(q_b,1/g(R))\big),\\
       c\to1,\qquad u=c y\mathbf1_E,\qquad
                      F_Z(u)<1,\quad J_Z(u)=q .
 \end{gathered}}                                                    \tag{1}
$$
$\mathcal H_g$ 是[覆盖稿](packing.md#结论)的临界含量，没有预设每个 $E$ 的 Hausdorff 测度有限。还有
$$
              |u|=o(q_b),\qquad
        F_W(u)\le1+o(1),\qquad
      1-F_Z(u)\le |u|/q=o(1),\qquad
                    DJ_Z(u)[u]/q\to\infty .                        \tag{2}
$$
这里 $|u|/|y|$ 不一定趋零。若 $q_b/|y|$ 有共同上盖，则也有 $|u|=o(|y|)$。在[接触叶稿 (1)](pulse.md#结论)的叶上，可取 $b=e^{-3s}$，因此 $\mathcal H_g(E)=o(w_i)$，并且 $Z$ 侧的 $q_i$ 原样保留。删减后的 $W$ 侧不主张仍满足原比值上盖。

## 选集

记 $\Lambda=\max(1,F_W(y))$，$f=y/\Lambda$，于是 $F_W(f)\le1$、$\Lambda\to1$。由[软法向的局部方向 (4)](descent.md#两步局部选取)及其后的凸包分解，在任意满足 $g(r)|f|\le C$ 的试验半径下，$\xi$ 可按全变差近似成为支在半宽 $r$ 盒的 $f$ 限制窗上的一批甲类近支撑泛函的概率混合，误差及甲类余量一致趋零。取 $r=R/16$，球质量上盖保证该条件。对各项用[高荷链 (8)](ladder.md#沿着同一点继续)，从该项支撑直径的固定小倍起步。因该项底窗至多为 $f\le y$，得到对某个共同 $d>0$ 和任意预定有限 $N$，
$$
     \xi\left\{x:\#
           \{r\in2^{\mathbb Z},\ r\le R:\
                    g(r)J_Z(b y|_{Q_r(x)})\ge d\}\ge N\right\}
                                                    \longrightarrow1 .
$$
选 $N\to\infty$ 足够慢，取这些点与一枚包含支撑的半宽 $R$ 的盒的交。按[指数尾 (2)](packing.md#结论)，含量至多为 $C_d e^{-c_d N}\min(q_b,1/g(R))$。取紧子集只再损失 $o(1)$ 的 $\xi$ 质量。由[球质量上盖](../limit.md)，$|y|_E\le C\mathcal H_g(E)$，此处用 $F_Z(y)<1$ 即可。得 (1) 首行。

## 降低补集，再全部去掉

以下只用单场。令 $\eta=\xi(E^c)$，取任意 $K>0$ 使 $K\to\infty$、$K\eta\to0$。记 $a=e^{K\eta}$，
$$
            v=a y\mathbf1_E+a e^{-K}y\mathbf1_{E^c}
                =v_1+v_2 .
$$
若 $F_Z(v)<1$，则
$$
           \log J_Z(v)-\log q\ge A(K\eta-K\xi(E^c))=0 .           \tag{3}
$$
这是把磁荷的非负多元级数按 $E,E^c$ 分成两色，沿对数直线在起点用切线下盖。也可直接给每项乘以其在起点所占的概率，用 Jensen。两色总次数的均值为 $A$，补集次数的均值为 $A\eta$。此处并不需要 $A\eta\to0$。

置 $\rho=e^{-K/2}$。有 $F_Z(v_2/\rho)\le a\rho<1$，且
$$
        J_Z(v_2/\rho)\le a\rho |y|/(1-a^2\rho^2)\le q
$$
于充分晚的行。若 $F_Z(v_1/(1-\rho))<1$，则由
$$
               v=(1-\rho)\frac{v_1}{1-\rho}
                          +\rho\frac{v_2}\rho
$$
知 $F_Z(v)<1$。结合 (3) 与首根前的磁荷凸性，必有 $J_Z(v_1/(1-\rho))\ge q$。若前一条件不满足，则在达到 $v_1/(1-\rho)$ 之前或恰在该处先遇到首根。沿正射线的磁荷趋于无穷，见[有界密度首根严格性][strict]。因此两种情形都可取
$$
                   1\le c\le e^{K\eta}/(1-e^{-K/2})
$$
使 $u=c y\mathbf1_E$ 满足 (1) 次行，起点 $J_Z(y\mathbf1_E)\le q$ 用单调性。若需定量，$0<\eta\ll1$ 时取 $K=2\log(1/\eta)$，得到 $c-1=O(\eta\log(1/\eta))$。若 $\eta=0$，则由 $DJ_Z(y)[y\mathbf1_{E^c}]\ge |y|_{E^c}$ 已有 $u=y$。

最后，$J_Z(u)\le |u|/(1-F_Z(u)^2)$ 及单腿分式的 Cauchy 不等式
$$
              DJ_Z(u)[u]/q\ge2q/|u|-1
$$
给 (2)，$W$ 侧只须 $u\le c y$。本页改了剂量。它不说明 $J_Z(y\mathbf1_E)$ 已接近 $q$，也不说明对同一枚固定窗能够无限次按 (1) 同时保持 $W$ 侧余量。

[convex]: ../../20261211-c4-01-dilation-order/walk/convex.md
[strict]: ../../20261211-c4-01-dilation-order/terminal/strict.md

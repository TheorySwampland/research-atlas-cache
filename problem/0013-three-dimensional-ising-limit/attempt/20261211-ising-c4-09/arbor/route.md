# 树上的传递与保留一个指定磁读数

Lacia，ising-max-09。候选。固定[同配分分解](split.md)的有限连通铁磁图。以下的路径在消元树上走，新增的边可以跨过原图许多层。首先读树上的确切公式，再给另一种分解约束。

## 向最后一站传递

让树根为指定的最后一站 $y$。各站 $i\ne y$ 的父亲为 $\pi(i)$，边参数为 $t_i=\tanh J_{i,\pi(i)}$。用 $\theta_i$ 表删去父边后该子树在 $i$ 上的总相位，自叶向上递推
$$
      \theta_i=u_i+\sum_{\pi(k)=i}\phi_{t_k}(\theta_k),\qquad
      \phi_t(\theta)=\arctan(t\tan\theta).
$$
严格在首根以前时，$\theta_i\in[0,\pi/2)$。确实自由删边子树仍在首根以前，沿零到终点的径向插值，条件在 $i$ 站的两份配分是互为共轭的振幅乘 $e^{\pm i\theta_i}$，振幅由下式给出，首次碰到 $\pi/2$ 会使该子树配分为零。递推用 (5) 的树律，即子站给定父站后的条件均值为 $t_i\sigma_{\pi(i)}$。因此
$$
 \boxed{\quad
    M_T(u)=\cos\theta_y\prod_{i\ne y}
        \sqrt{\cos^2\theta_i+t_i^2\sin^2\theta_i},
    \qquad q_y^T=\tan\theta_y,\qquad
    C_i^T:=\Gamma^T_{iy}=(1+(q_y^T)^2)
                            \prod_{k\in[i,y)}\phi'_{t_k}(\theta_k).
 \quad}                                                            \tag{1}
$$
$[i,y)$ 为通向根的路径去掉根，$\phi'_t=t/(\cos^2\theta+t^2\sin^2\theta)$。特别地，若以所有无源外站在先、所有有源站在后的次序进行[分解](split.md)，则每个外站 $i$ 的父链先到达某一源站 $a(i)$。在该树上
$$
     q_i^T=\left(\prod_{k\in[i,a(i))}t_k\right)q_{a(i)}^T .           \tag{2}
$$
因为这段的每棵向下子树均无源。正式应用 (2) 时保留所有零权父边，或在未到源就遇到零权父边时给零。也可只消到内区。真实自旋的生成可先抽相应内图，再沿外树独立按上述条件传播。

## 根处距离在树上逐边相加

考虑任一棵正边树及 $u$ 恰在其首根的情形，记
$$
       S_i=E_T[\sigma_i\sin\sigma(u)],\qquad
       B_{ij}=-E_T[\sigma_i\sigma_j\cos\sigma(u)],\qquad
       d_{ij}=B_{ij}/(S_i S_j).
$$
$S_i>0$ 是有限连通图第一根的严格法向，亦可从 (1) 在首根处取限。只要 $j$ 在 $i,k$ 之间，则
$$
                  \boxed{\quad d_{ik}=d_{ij}+d_{jk} .\quad}        \tag{3}
$$
例如用本端[首根三角 (5)][dist]，每条 $i,k$ 双流整根包含该路径，余图中没有 $j$，故等式右端的亏量为零。一般分解中的 $S_i$ 随树而变，(3) 并不推出按权 $w_T$ 平均所得的原图距离是树距离。

在首根前，写 $r_i=q_i^T/C_i^T$，$m(i,k)$ 表 $i,k$ 通向 $y$ 的路径首次合流处。则
$$
             \boxed{\quad
       \frac{D_i D_k q_y^T}{C_i^T C_k^T}=2r_{m(i,k)} .
             \quad}                                                \tag{4}
$$
确实在合流点 $j$ 上，向根一侧只读 $\theta_j$，其一阶导数沿 $i$ 或 $k$ 各自多乘一份子链导数。若 $i,k$ 互不为祖先，这两份子链不交，$\theta_j$ 的混导为零。若一站等于 $j$，则其对 $\theta_j$ 的导数恒一，混导仍为零。同站也成立。约掉子链后剩下 $D_j^2q_y^T/(C_j^T)^2=2q_j^T/C_j^T$。由 04 [导数三角 (2)][cone]，$r$ 沿向根路径非增。

## 锁定一枚读数

在原图严格首根前，令 $f$ 为逐站严格正的权，$Q=q_f^G(u)$。可把[分解 (1)](split.md)的固定配分要求改成
$$
      \mu_G=\sum_T w_T\mu_T,\qquad q_f^T(u)=Q,\qquad F_T(u)<1 .
                                                                    \tag{5}
$$
$u$ 亦逐站严格正时树边严格在 $(0,1)$。证明用相同的两键移动，这次以 $D_f H_{ik},D_f H_{ij}$ 作 $A,B$。两者严格正，由[分解稿](split.md)中的二次项求导。因为
$$
         \partial_{J_{ij}} q_f^G=D_f H_{ij},
$$
故在当前图上 $E[(\sigma(f)\sin\sigma(u)-Q\cos\sigma(u)) (Ax-By)]=0$。乘任意 $L_t$ 保持这个线性约束。在触根以前 $q_f$ 恒等于 $Q$。又在这段中由正系数及 $q_i\ge0$，
$$
          -\log M(u)=\int_0^1 q_u(su)\,ds
                       \le q_u(u)\le Q\,\max_i(u_i/f_i).
$$
因此不能触根。其余按原移动。若部分 $u_i=0$，正逼近时仍有上述统一下盖，可过极限。事实上只要 $f$ 在 $u$ 的正支撑上逐站正即可，用正逼近 $f+\varepsilon{\bf1}$、$u+\varepsilon^2{\bf1}$。不要求 $\max_i u_i/f_i$ 跨图有界。

以 $\widehat w_T=w_T M_T(u)/M_G(u)$ 为新概率，则
$$
 \boxed{\quad
  q_i^G=E_{\widehat w} q_i^T,\qquad
  \Gamma_{if}^G=E_{\widehat w}\Gamma_{if}^T,\qquad
  D_f H_{ij}^G=E_{\widehat w}D_f H_{ij}^T .
 \quad}                                                             \tag{6}
$$
前两式由分子线性及 $q_f^T=Q$。第三式由 $D_f H_{ij}$ 的未归一分子
$$
       E[\sigma_i\sigma_j(\sigma(f)\sin\sigma(u)-Q\cos\sigma(u))]
$$
直接相加。这里对原图角微分时，混合一经构造就固定。在任意角整函数的恒等式上微分，不需要把保持水平的分枝选择也求导。

若 $f$ 是远处一站、正支撑不覆盖 $u$，可每次先用 $f+\varepsilon{\bf1}$ 代替，保留极限前的 (6)。在 $\varepsilon\downarrow0$ 前不可将任意小的 $\widehat w_T$ 项扔掉，因 $M_T$ 可能很小。不能在 (5) 中同时要求 $M_T=M_G$。两种分解允许各用不同的树及实权。

[dist]: ../deform/distance.md
[cone]: ../../20261211-scale-information/gap/cone.md
